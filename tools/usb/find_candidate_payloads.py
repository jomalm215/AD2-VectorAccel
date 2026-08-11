"""Find large offline host-to-device regions and reconstruct candidate payloads.

Candidates are observations only. This tool never labels a region as firmware
or FPGA configuration and never communicates with a USB device.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

from usb_capture import (
    Capture,
    Packet,
    payload_packets,
    require_one_node,
    reverse_bits_each_byte,
    write_json,
    xilinx_heuristics,
)


def _group_large_packets(
    packets: tuple[Packet, ...], minimum_transfer: int, maximum_gap: float
) -> list[list[Packet]]:
    selected = [
        packet
        for packet in packets
        if packet.direction == "OUT"
        and packet.transfer_type == "bulk"
        and len(packet.application_payload) >= minimum_transfer
    ]
    groups: list[list[Packet]] = []
    for packet in selected:
        if (
            not groups
            or packet.endpoint != groups[-1][-1].endpoint
            or packet.time_relative - groups[-1][-1].time_relative > maximum_gap
        ):
            groups.append([packet])
        else:
            groups[-1].append(packet)
    return groups


def _decode_length_framed_0x19(packets: list[Packet]) -> tuple[bytes, list[dict[str, object]]] | None:
    decoded = bytearray()
    segments = []
    for packet in packets:
        payload = packet.application_payload
        if len(payload) < 3 or payload[0] != 0x19:
            return None
        declared = int.from_bytes(payload[1:3], "little") + 1
        if len(payload) < 3 + declared:
            return None
        data = payload[3 : 3 + declared]
        trailer = payload[3 + declared :]
        decoded.extend(data)
        segments.append(
            {
                "frame": packet.frame,
                "transfer_payload_bytes": len(payload),
                "declared_data_bytes": declared,
                "trailer_hex": trailer.hex(),
            }
        )
    return bytes(decoded), segments


def _all_out_payload(capture: Capture) -> bytes:
    node = require_one_node(capture)
    return b"".join(
        packet.application_payload
        for packet in payload_packets(capture, node)
        if packet.direction == "OUT"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", required=True, type=Path)
    parser.add_argument("--open", dest="opens", required=True, action="append", type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--minimum-transfer", type=int, default=4096)
    parser.add_argument("--minimum-sequence", type=int, default=65536)
    parser.add_argument("--maximum-gap-ms", type=float, default=50.0)
    parser.add_argument("--tshark", type=Path)
    args = parser.parse_args()
    if len(args.opens) < 2:
        parser.error("provide at least two --open captures for repeat analysis")

    baseline = Capture.load(args.baseline, tshark=args.tshark)
    open_captures = [Capture.load(path, tshark=args.tshark) for path in args.opens]
    baseline_out = _all_out_payload(baseline)
    open_out = [_all_out_payload(capture) for capture in open_captures]
    candidates: list[dict[str, object]] = []
    args.output_dir.mkdir(parents=True, exist_ok=True)

    for source_index, capture in enumerate(open_captures):
        node = require_one_node(capture)
        groups = _group_large_packets(
            payload_packets(capture, node),
            args.minimum_transfer,
            args.maximum_gap_ms / 1000,
        )
        for group in groups:
            raw = b"".join(packet.application_payload for packet in group)
            if len(raw) < args.minimum_sequence:
                continue
            name = f"candidate_{len(candidates) + 1:03d}"
            raw_name = f"{name}.bin"
            (args.output_dir / raw_name).write_bytes(raw)
            repeated = []
            for comparison_index, (comparison, complete_out) in enumerate(
                zip(open_captures, open_out, strict=True)
            ):
                offset = complete_out.find(raw)
                repeated.append(
                    {
                        "capture": comparison.path.name,
                        "same_source_capture": comparison_index == source_index,
                        "identical_stream_found": offset >= 0,
                        "concatenated_out_offset": offset if offset >= 0 else None,
                    }
                )
            metadata: dict[str, object] = {
                "candidate": name,
                "classification": "OBSERVED large decoded FTDI host-to-device transfer sequence",
                "source_capture": capture.path.name,
                "endpoint": group[0].endpoint_hex,
                "direction": "OUT",
                "start_frame": group[0].frame,
                "end_frame": group[-1].frame,
                "start_time_relative": group[0].time_relative,
                "end_time_relative": group[-1].time_relative,
                "duration_seconds": group[-1].time_relative - group[0].time_relative,
                "transfer_count": len(group),
                "transfer_sizes": [len(packet.application_payload) for packet in group],
                "transfer_size_distribution": dict(
                    sorted(Counter(len(packet.application_payload) for packet in group).items())
                ),
                "raw_sequence_file": raw_name,
                "raw_sequence_bytes": len(raw),
                "raw_sequence_sha256": hashlib.sha256(raw).hexdigest(),
                "raw_first_64_hex": raw[:64].hex(),
                "raw_last_64_hex": raw[-64:].hex(),
                "present_in_enumeration_only": baseline_out.find(raw) >= 0,
                "repeat_capture_search": repeated,
                "packet_boundaries_differ_in_repeat": None,
                "interpretation": {
                    "observation": "A large OUT sequence was reconstructed from decoded FTDI payloads.",
                    "hypothesis": "The sequence could contain device configuration data.",
                    "confidence": "Undetermined without repeat evidence and format validation.",
                },
            }
            decoded = _decode_length_framed_0x19(group)
            if decoded is not None:
                clock_data, segments = decoded
                decoded_name = f"{name}_clock_data.bin"
                (args.output_dir / decoded_name).write_bytes(clock_data)
                bit_reversed = reverse_bits_each_byte(clock_data)
                bit_reversed_name = f"{name}_clock_data_bit_reversed.bin"
                (args.output_dir / bit_reversed_name).write_bytes(bit_reversed)
                metadata["length_framed_0x19"] = {
                    "observation": "Every selected transfer begins 0x19 and contains a little-endian length-minus-one field consistent with its following data segment.",
                    "clock_data_file": decoded_name,
                    "clock_data_bytes": len(clock_data),
                    "clock_data_sha256": hashlib.sha256(clock_data).hexdigest(),
                    "clock_data_first_64_hex": clock_data[:64].hex(),
                    "clock_data_last_64_hex": clock_data[-64:].hex(),
                    "bit_reversed_clock_data_file": bit_reversed_name,
                    "bit_reversed_clock_data_sha256": hashlib.sha256(bit_reversed).hexdigest(),
                    "segments": segments,
                    "heuristics": xilinx_heuristics(clock_data),
                }
            write_json(args.output_dir / f"{name}.json", metadata)
            candidates.append(metadata)

    write_json(args.output_dir / "index.json", candidates)
    print(
        json.dumps(
            {
                "candidate_count": len(candidates),
                "candidates": [
                    {
                        "candidate": item["candidate"],
                        "source_capture": item["source_capture"],
                        "bytes": item["raw_sequence_bytes"],
                        "sha256": item["raw_sequence_sha256"],
                    }
                    for item in candidates
                ],
            },
            indent=2,
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

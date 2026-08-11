"""Measure explicitly bounded hypothesis phases in an offline USB capture."""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

from usb_capture import Capture, require_one_node, shannon_entropy, write_json


def parse_phase(value: str) -> tuple[str, float, float]:
    try:
        name, start, end = value.split(":", 2)
        result = name, float(start), float(end)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("phase must be NAME:START_SECONDS:END_SECONDS") from exc
    if not name or result[1] < 0 or result[2] < result[1]:
        raise argparse.ArgumentTypeError("phase name/range is invalid")
    return result


def analyze_phase(capture: Capture, name: str, start: float, end: float) -> dict[str, object]:
    node = require_one_node(capture)
    packets = [
        packet for packet in capture.node_packets(node) if start <= packet.time_relative <= end
    ]
    payload_packets = [packet for packet in packets if packet.application_payload]
    payload = b"".join(packet.application_payload for packet in payload_packets)
    endpoints = Counter(
        (packet.endpoint_hex, packet.direction, packet.transfer_type) for packet in packets
    )
    sizes = Counter(len(packet.application_payload) for packet in payload_packets)
    patterns = Counter(
        (
            packet.endpoint_hex,
            packet.direction,
            len(packet.application_payload),
            packet.application_payload[:16].hex(),
        )
        for packet in payload_packets
    )
    control_patterns = Counter(
        (
            packet.direction,
            packet.request_type,
            packet.request,
            packet.ftdi_request,
            packet.value,
            packet.index,
            packet.requested_length,
        )
        for packet in packets
        if packet.transfer_type == "control"
        and (packet.request is not None or packet.ftdi_request is not None)
    )
    return {
        "name": name,
        "classification": "HYPOTHESIS phase bounded from observed timing/traffic transitions",
        "start_time_relative": start,
        "end_time_relative": end,
        "packet_count": len(packets),
        "usb_payload_bytes": sum(packet.data_len for packet in packets),
        "decoded_payload_operation_count": len(payload_packets),
        "decoded_payload_bytes": len(payload),
        "decoded_payload_sha256": hashlib.sha256(payload).hexdigest(),
        "decoded_payload_entropy_bits_per_byte": shannon_entropy(payload),
        "endpoints": [
            {"endpoint": key[0], "direction": key[1], "type": key[2], "packets": count}
            for key, count in sorted(endpoints.items())
        ],
        "decoded_transfer_size_distribution": dict(sorted(sizes.items())),
        "repeated_payload_patterns": [
            {
                "endpoint": key[0],
                "direction": key[1],
                "payload_bytes": key[2],
                "first_16_hex": key[3],
                "count": count,
            }
            for key, count in patterns.most_common(12)
        ],
        "control_request_patterns": [
            {
                "direction": key[0],
                "bm_request_type": key[1],
                "usb_request": key[2],
                "ftdi_request": key[3],
                "value": key[4],
                "index": key[5],
                "requested_length": key[6],
                "count": count,
            }
            for key, count in control_patterns.most_common()
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--phase", required=True, action="append", type=parse_phase)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--tshark", type=Path)
    args = parser.parse_args()
    capture = Capture.load(args.capture, tshark=args.tshark)
    result = {
        "capture": capture.path.name,
        "capture_sha256": capture.sha256,
        "phases": [analyze_phase(capture, *phase) for phase in args.phase],
    }
    write_json(args.output, result)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


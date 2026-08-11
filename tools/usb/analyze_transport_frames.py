"""Document Candidate 001's FTDI MPSSE transfer encapsulation offline."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path
import statistics

from usb_capture import Capture, Packet, payload_packets, require_one_node


CAPTURE_NAMES = {
    "original": "02_waveforms_device_open.pcapng",
    "cold_a": "04_cold_open_A.pcapng",
    "cold_b": "06_cold_open_B.pcapng",
}


def _candidate_packets(capture: Capture) -> list[Packet]:
    node = require_one_node(capture)
    return [
        packet for packet in payload_packets(capture, node)
        if packet.direction == "OUT" and packet.transfer_type == "bulk"
        and len(packet.application_payload) >= 4096
    ]


def _ledger_entry(
    capture: Capture, packet: Packet, transfer_index: int, raw_offset: int,
    byte_offset: int, value: int, role: str, reason: str,
) -> dict[str, object]:
    return {
        "capture_file": capture.path.name,
        "usb_frame_number": packet.frame,
        "candidate_transfer_index": transfer_index,
        "raw_candidate_offset": raw_offset + byte_offset,
        "byte_offset_in_transfer": byte_offset,
        "byte_value_hex": f"0x{value:02x}",
        "role": role,
        "evidence_classification": "OBSERVED",
        "reason": reason,
    }


def analyze_capture(capture: Capture) -> dict[str, object]:
    packets = _candidate_packets(capture)
    if len(packets) != 57:
        raise ValueError(f"{capture.path.name}: expected 57 candidate transfers, got {len(packets)}")
    frames: list[dict[str, object]] = []
    ledger: list[dict[str, object]] = []
    normalized_parts: list[bytes] = []
    raw_cursor = 0
    config_cursor = 0
    for transfer_index, packet in enumerate(packets, 1):
        payload = packet.application_payload
        if len(payload) < 5 or payload[0] != 0x19:
            raise ValueError(f"transfer {transfer_index}: expected MPSSE 0x19 byte-output command")
        declared = payload[1] | (payload[2] << 8)
        config_length = declared + 1
        config_end = 3 + config_length
        if config_end > len(payload):
            raise ValueError(f"transfer {transfer_index}: declared byte payload is truncated")
        suffix = payload[config_end:]
        expected_suffix = b"\x1b\x06\x00\x81\x87" if transfer_index == 57 else b"\x81\x87"
        if suffix != expected_suffix:
            raise ValueError(
                f"transfer {transfer_index}: suffix {suffix.hex()} != {expected_suffix.hex()}"
            )
        data = payload[3:config_end]
        normalized_parts.append(data)
        reasons = (
            (0, "MPSSE_COMMAND", "0x19: clock data bytes out, negative edge, LSB first, no read"),
            (1, "BYTE_LENGTH_LOW", "low byte of MPSSE length-minus-one field"),
            (2, "BYTE_LENGTH_HIGH", "high byte of MPSSE length-minus-one field"),
        )
        for byte_offset, role, reason in reasons:
            ledger.append(_ledger_entry(capture, packet, transfer_index, raw_cursor, byte_offset, payload[byte_offset], role, reason))
        if transfer_index == 57:
            tail_roles = (
                (config_end, "MPSSE_COMMAND", "0x1b: clock data bits out, negative edge, LSB first, no read"),
                (config_end + 1, "BIT_LENGTH", "0x06: MPSSE bit length minus one, therefore seven bits"),
                (config_end + 2, "BIT_DATA", "0x00: seven zero bits supplied to the 0x1b command"),
                (config_end + 3, "MPSSE_COMMAND", "0x81: read low GPIO byte"),
                (config_end + 4, "MPSSE_COMMAND", "0x87: send immediate / flush receive buffer"),
            )
        else:
            tail_roles = (
                (config_end, "MPSSE_COMMAND", "0x81: read low GPIO byte"),
                (config_end + 1, "MPSSE_COMMAND", "0x87: send immediate / flush receive buffer"),
            )
        for byte_offset, role, reason in tail_roles:
            ledger.append(_ledger_entry(capture, packet, transfer_index, raw_cursor, byte_offset, payload[byte_offset], role, reason))
        frames.append({
            "candidate_transfer_index": transfer_index,
            "usb_frame_number": packet.frame,
            "endpoint": packet.endpoint_hex,
            "timestamp_relative_seconds": f"{packet.time_relative:.9f}",
            "timestamp_utc": "<CAPTURE_TIMESTAMP_REDACTED>",
            "payload_length": len(payload),
            "raw_candidate_start_offset": raw_cursor,
            "raw_candidate_end_offset_exclusive": raw_cursor + len(payload),
            "prefix_hex": payload[:3].hex(" "),
            "suffix_hex": suffix.hex(" "),
            "removed_prefix_bytes": 3,
            "removed_suffix_bytes": len(suffix),
            "removed_total_bytes": 3 + len(suffix),
            "configuration_bytes": len(data),
            "configuration_start_offset": config_cursor,
            "configuration_end_offset_exclusive": config_cursor + len(data),
        })
        raw_cursor += len(payload)
        config_cursor += len(data)
    raw = b"".join(packet.application_payload for packet in packets)
    normalized = b"".join(normalized_parts)
    return {
        "capture": capture.path.name,
        "capture_sha256": capture.sha256,
        "raw_candidate_sha256": hashlib.sha256(raw).hexdigest(),
        "normalized_sha256": hashlib.sha256(normalized).hexdigest(),
        "raw_bytes": len(raw),
        "normalized_bytes": len(normalized),
        "removed_bytes": len(ledger),
        "frames": frames,
        "ledger": ledger,
        "raw": raw,
        "normalized": normalized,
        "packets": packets,
    }


def _timing(analysis: dict[str, object]) -> dict[str, object]:
    packets = analysis["packets"]
    gaps = [b.time_relative - a.time_relative for a, b in zip(packets, packets[1:])]
    duration = packets[-1].time_relative - packets[0].time_relative
    return {
        "duration_seconds": duration,
        "raw_bytes_per_second": analysis["raw_bytes"] / duration,
        "configuration_bytes_per_second": analysis["normalized_bytes"] / duration,
        "inter_transfer_gap_count": len(gaps),
        "gap_min_seconds": min(gaps),
        "gap_max_seconds": max(gaps),
        "gap_mean_seconds": statistics.mean(gaps),
        "gap_median_seconds": statistics.median(gaps),
        "gap_population_stdev_seconds": statistics.pstdev(gaps),
        "gaps": gaps,
    }


def _raw_offset(frames: list[dict[str, object]], normalized_offset: int) -> int:
    for frame in frames:
        start = frame["configuration_start_offset"]
        end = frame["configuration_end_offset_exclusive"]
        if start <= normalized_offset < end:
            return frame["raw_candidate_start_offset"] + 3 + normalized_offset - start
    raise ValueError(f"normalized offset {normalized_offset} is outside configuration data")


def build_report(project_root: Path, *, tshark: Path | None = None) -> dict[str, object]:
    base = project_root / "usb-captures" / "baseline"
    analyses = {
        name: analyze_capture(Capture.load(base / filename, tshark=tshark))
        for name, filename in CAPTURE_NAMES.items()
    }
    original = analyses["original"]
    cold_a_timing = _timing(analyses["cold_a"])
    cold_b_timing = _timing(analyses["cold_b"])
    boundaries = {
        "raw_candidate": [0, original["raw_bytes"]],
        "normalized_configuration": [0, original["normalized_bytes"]],
        "sync_normalized": [16, 20],
        "sync_raw": [_raw_offset(original["frames"], 16), _raw_offset(original["frames"], 19) + 1],
        "packet_stream_normalized": [20, 463084],
        "packet_stream_raw_start": _raw_offset(original["frames"], 20),
        "final_desync_packet_normalized_offset": 463054,
        "final_desync_packet_raw_offset": _raw_offset(original["frames"], 463054),
        "final_desync_data_normalized_offset": 463056,
        "final_desync_data_raw_offset": _raw_offset(original["frames"], 463056),
        "trailing_partial_nop_normalized_offset": 463084,
        "trailing_partial_nop_raw_offset": _raw_offset(original["frames"], 463084),
        "final_mpsse_suffix_raw": [463368, 463373],
    }
    serializable_analyses = {}
    for name, analysis in analyses.items():
        serializable_analyses[name] = {
            key: value for key, value in analysis.items()
            if key not in {"raw", "normalized", "packets", "ledger", "frames"}
        }
    return {
        "classification": "OBSERVED",
        "source": {
            "FTDI AN_108": "https://ftdichip.com/Support/Documents/AppNotes/AN_108_Command_Processor_for_MPSSE_and_MCU_Host_Bus_Emulation_Modes.pdf"
        },
        "analyses": serializable_analyses,
        "all_normalized_streams_identical": len({a["normalized"] for a in analyses.values()}) == 1,
        "frame_rows": original["frames"],
        "removal_ledger": original["ledger"],
        "ledger_role_counts": {
            role: sum(row["role"] == role for row in original["ledger"])
            for role in sorted({row["role"] for row in original["ledger"]})
        },
        "boundaries": boundaries,
        "timing": {"cold_a": cold_a_timing, "cold_b": cold_b_timing},
        "timing_assessment": {
            "payload_byte_deterministic": analyses["cold_a"]["raw"] == analyses["cold_b"]["raw"],
            "gap_sequence_exactly_deterministic": cold_a_timing["gaps"] == cold_b_timing["gaps"],
            "duration_difference_seconds": abs(cold_a_timing["duration_seconds"] - cold_b_timing["duration_seconds"]),
            "assessment": "Payload bytes are deterministic across the two cold captures; host/USB timing is similar but not byte-for-byte or timestamp-for-timestamp deterministic.",
        },
    }


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def render_markdown(report: dict[str, object]) -> str:
    b = report["boundaries"]
    lines = [
        "# Candidate 001 transport frames",
        "",
        "> **Safety:** Offline capture analysis only. No replay or device communication is implemented.",
        "",
        "## Frame grammar",
        "",
        "The 57 application-payload records are syntactically complete FTDI MPSSE command groups documented by [FTDI AN_108](https://ftdichip.com/Support/Documents/AppNotes/AN_108_Command_Processor_for_MPSSE_and_MCU_Host_Bus_Emulation_Modes.pdf).",
        "",
        "- Transfers 1-56: `19 ff 1f` + 8,192 configuration bytes + `81 87`.",
        "- Transfer 57: `19 ec 10` + 4,333 configuration bytes + `1b 06 00 81 87`.",
        "- `0x19` clocks bytes out LSB-first; its 16-bit length is encoded as N-1.",
        "- `1b 06 00` clocks seven final zero bits; `0x81` reads low GPIO; `0x87` requests immediate return of buffered input.",
        "- Exact accounting: 463,373 raw bytes - 288 MPSSE command/argument bytes = 463,085 normalized bytes.",
        "",
        "The syntax is understood. Higher-level WaveForms/AD2 state, response interpretation, and safe replay semantics are **UNKNOWN**.",
        "",
        "## Boundary diagram",
        "",
        "```text",
        "raw Candidate 001 [0, 463373)",
        "  transfer 1 raw [0,8197): 19 ff 1f | config[0,8192) | 81 87",
        "                            config sync normalized[16,20) = raw[19,23)",
        "  ...",
        "  transfer 57 raw [459032,463373):",
        "      19 ec 10 | config[458752,463085) | 1b 06 00 81 87",
        "                  DESYNC packet normal 463054 / raw 463337",
        "                  trailing partial NOP normal 463084 / raw 463367",
        "                                                suffix raw[463368,463373)",
        "```",
        "",
        f"Programmatic boundary record: `{json.dumps(b, sort_keys=True)}`",
        "",
        "## Removal ledger",
        "",
        f"All {len(report['removal_ledger'])} removed bytes are individually recorded in `transport_removal_ledger.csv`. Role counts: `{json.dumps(report['ledger_role_counts'], sort_keys=True)}`.",
        "",
        "## Cold timing comparison",
        "",
        "| Metric | Cold A | Cold B |",
        "|---|---:|---:|",
    ]
    for key in ("duration_seconds", "raw_bytes_per_second", "configuration_bytes_per_second", "gap_min_seconds", "gap_max_seconds", "gap_mean_seconds", "gap_median_seconds", "gap_population_stdev_seconds"):
        lines.append(f"| {key} | {report['timing']['cold_a'][key]:.9f} | {report['timing']['cold_b'][key]:.9f} |")
    lines.extend([
        "",
        f"**INFERRED:** {report['timing_assessment']['assessment']}",
        "",
        "## Per-transfer records",
        "",
        "| # | USB frame | t (s) | bytes | prefix | suffix | config bytes | config offsets |",
        "|---:|---:|---:|---:|---|---|---:|---|",
    ])
    for row in report["frame_rows"]:
        lines.append(
            f"| {row['candidate_transfer_index']} | {row['usb_frame_number']} | {row['timestamp_relative_seconds']} | "
            f"{row['payload_length']} | `{row['prefix_hex']}` | `{row['suffix_hex']}` | "
            f"{row['configuration_bytes']} | [{row['configuration_start_offset']}, {row['configuration_end_offset_exclusive']}) |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--tshark", type=Path)
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args()
    root = args.project_root.resolve()
    output = args.output_dir or root / "reports" / "usb"
    report = build_report(root, tshark=args.tshark)
    output.mkdir(parents=True, exist_ok=True)
    write_csv(output / "transport_frames.csv", report["frame_rows"])
    write_csv(output / "transport_removal_ledger.csv", report["removal_ledger"])
    (output / "transport_frames.md").write_text(render_markdown(report), encoding="utf-8")
    serializable = dict(report)
    (output / "transport_analysis.json").write_text(json.dumps(serializable, indent=2) + "\n", encoding="utf-8")
    print(f"transport frames: {len(report['frame_rows'])}; removal ledger: {len(report['removal_ledger'])}; normalized streams identical: {report['all_normalized_streams_identical']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

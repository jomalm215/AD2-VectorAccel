"""Reproduce the M4 cold/warm/cold USB evidence entirely offline."""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

from parse_spartan6_config import (
    parse_spartan6_config,
    remove_ad2_transport,
    render_markdown as render_event_markdown,
)
from usb_capture import Capture, Packet, capture_summary, payload_packets, require_one_node, write_json

KNOWN_CANDIDATE_SHA256 = "dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426"
CAPTURE_NAMES = {
    "original_candidate_001": "02_waveforms_device_open.pcapng",
    "cold_a": "04_cold_open_A.pcapng",
    "warm": "05_warm_reopen.pcapng",
    "cold_b": "06_cold_open_B.pcapng",
}


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _large_out_packets(capture: Capture) -> tuple[Packet, ...]:
    node = require_one_node(capture)
    return tuple(
        packet
        for packet in payload_packets(capture, node)
        if packet.direction == "OUT"
        and packet.transfer_type == "bulk"
        and len(packet.application_payload) >= 4096
    )


def _all_out(capture: Capture) -> bytes:
    node = require_one_node(capture)
    return b"".join(
        packet.application_payload
        for packet in payload_packets(capture, node)
        if packet.direction == "OUT"
    )


def _candidate_observation(capture: Capture) -> tuple[dict[str, object], bytes, list[bytes]]:
    node = require_one_node(capture)
    packets = _large_out_packets(capture)
    transfers = [packet.application_payload for packet in packets]
    raw = b"".join(transfers)
    sizes = Counter(len(transfer) for transfer in transfers)
    summary = capture_summary(capture, node)
    observation: dict[str, object] = {
        "classification": "OBSERVED",
        "capture": capture.path.name,
        "capture_file_sha256": capture.sha256,
        "candidate_present": bool(packets),
        "candidate_transfer_count": len(packets),
        "candidate_transfer_size_distribution": {
            str(size): count for size, count in sorted(sizes.items())
        },
        "candidate_bytes": len(raw),
        "candidate_sha256": _sha256(raw) if raw else None,
        "candidate_endpoint": packets[0].endpoint_hex if packets else None,
        "candidate_direction": packets[0].direction if packets else None,
        "candidate_transfer_type": packets[0].transfer_type if packets else None,
        "candidate_start_frame": packets[0].frame if packets else None,
        "candidate_end_frame": packets[-1].frame if packets else None,
        "candidate_start_time_relative_seconds": packets[0].time_relative if packets else None,
        "candidate_end_time_relative_seconds": packets[-1].time_relative if packets else None,
        "candidate_duration_seconds": (
            packets[-1].time_relative - packets[0].time_relative if packets else None
        ),
        "candidate_max_inter_transfer_gap_seconds": (
            max(
                right.time_relative - left.time_relative
                for left, right in zip(packets, packets[1:])
            )
            if len(packets) > 1
            else None
        ),
        "candidate_start_timestamp_utc": "<CAPTURE_TIMESTAMP_REDACTED>" if packets else None,
        "candidate_end_timestamp_utc": "<CAPTURE_TIMESTAMP_REDACTED>" if packets else None,
        "candidate_delay_after_first_ad2_packet_seconds": (
            packets[0].time_relative - float(summary["first_candidate_time_relative"])
            if packets
            else None
        ),
        "ad2_node": {
            "bus": node.bus,
            "device_address": node.device,
            "vid": "0x0403",
            "pid": "0x6014",
        },
        "captured_endpoint_record_counts": summary["endpoints"],
        "measurement_note": (
            "Candidate counts are decoded FTDI application-payload records. Endpoint counts "
            "are captured USBPcap records and include submission/completion records."
        ),
    }
    return observation, raw, transfers


def build_report(project_root: Path, *, tshark: Path | None = None) -> tuple[dict[str, object], dict[str, object]]:
    capture_dir = project_root / "usb-captures" / "baseline"
    captures = {
        label: Capture.load(capture_dir / name, tshark=tshark)
        for label, name in CAPTURE_NAMES.items()
    }
    observations: dict[str, dict[str, object]] = {}
    raw_candidates: dict[str, bytes] = {}
    normalized: dict[str, bytes] = {}
    transport: dict[str, dict[str, object]] = {}

    for label, capture in captures.items():
        observation, raw, transfers = _candidate_observation(capture)
        observations[label] = observation
        raw_candidates[label] = raw
        if transfers:
            clock_data, framing = remove_ad2_transport(transfers)
            normalized[label] = clock_data
            transport[label] = framing

    known = raw_candidates["original_candidate_001"]
    warm_all_out = _all_out(captures["warm"])
    raw_equal = (
        raw_candidates["cold_a"]
        == raw_candidates["original_candidate_001"]
        == raw_candidates["cold_b"]
    )
    normalized_equal = (
        normalized["cold_a"]
        == normalized["original_candidate_001"]
        == normalized["cold_b"]
    )
    parsed = parse_spartan6_config(
        normalized["original_candidate_001"], reverse_bits=True
    )
    parsed["transport_extraction"] = transport["original_candidate_001"]

    comparison = {
        "classification": "OBSERVED",
        "known_raw_sha256": KNOWN_CANDIDATE_SHA256,
        "cold_a_equals_original_candidate_001": raw_candidates["cold_a"] == known,
        "cold_b_equals_original_candidate_001": raw_candidates["cold_b"] == known,
        "cold_a_equals_cold_b": raw_candidates["cold_a"] == raw_candidates["cold_b"],
        "all_three_raw_candidates_byte_identical": raw_equal,
        "all_three_raw_sha256_equal_known": all(
            _sha256(raw_candidates[label]) == KNOWN_CANDIDATE_SHA256
            for label in ("original_candidate_001", "cold_a", "cold_b")
        ),
        "all_three_transport_normalized_streams_byte_identical": normalized_equal,
        "normalized_clock_data_bytes": len(normalized["original_candidate_001"]),
        "normalized_clock_data_sha256_before_bit_reversal": _sha256(
            normalized["original_candidate_001"]
        ),
        "normalized_decoded_sha256_after_bit_reversal": parsed["transform"]["decoded_sha256"],
        "known_candidate_found_in_warm_all_out_stream": known in warm_all_out,
        "warm_large_out_transfer_count": observations["warm"]["candidate_transfer_count"],
        "warm_8197_byte_out_transfer_count": sum(
            1
            for packet in payload_packets(captures["warm"], require_one_node(captures["warm"]))
            if packet.direction == "OUT" and len(packet.application_payload) == 8197
        ),
    }
    checks = {
        "cold_a_candidate_hash_matches_known": observations["cold_a"]["candidate_sha256"]
        == KNOWN_CANDIDATE_SHA256,
        "cold_b_candidate_hash_matches_known": observations["cold_b"]["candidate_sha256"]
        == KNOWN_CANDIDATE_SHA256,
        "warm_contains_no_candidate": (
            not observations["warm"]["candidate_present"] and known not in warm_all_out
        ),
        "raw_candidates_equal": raw_equal,
        "normalized_streams_equal": normalized_equal,
        "sync_found": parsed["summary"]["sync_offset"] is not None,
        "idcode_matches_xc6slx16": parsed["summary"]["idcode_matches_xc6slx16"],
        "wcfg_found": parsed["summary"]["wcfg_found"],
        "start_found": parsed["summary"]["start_found"],
        "desync_found": parsed["summary"]["desync_found"],
        "parser_structurally_complete": parsed["summary"]["structural_complete"],
        "parser_has_no_unexplained_bytes": parsed["summary"]["unexplained_unparsed_bytes"] == 0,
    }
    report = {
        "report": "AD2 M4 cold/warm/cold offline analysis",
        "reproducibility": "Content is derived from source capture bytes; no wall-clock field is emitted.",
        "safety": {
            "classification": "OBSERVED",
            "method": "Offline reads of supplied PCAPNG and reconstructed local bytes only",
            "device_communication_performed": False,
            "usb_replay_performed": False,
            "fpga_programming_performed": False,
        },
        "tooling": {
            "tshark_version": captures["cold_a"].tshark_version,
            "parser_definition_source": parsed["source_definition"],
        },
        "capture_observations": observations,
        "candidate_comparison": comparison,
        "transport_extraction": {
            label: {
                key: value
                for key, value in framing.items()
                if key != "removed_byte_ledger" and key != "segments"
            }
            for label, framing in transport.items()
        },
        "spartan6_parse_summary": parsed["summary"],
        "regression_checks": checks,
        "conclusions": {
            "candidate_001_is_spartan6_configuration_traffic": {
                "answer": "YES",
                "confidence": "HIGH",
                "classification": "INFERRED",
                "basis": (
                    "Three cold candidates are byte-identical; the stream parses through the "
                    "UG380 grammar with XC6SLX16 IDCODE, WCFG/FDRI, START, and DESYNC evidence."
                ),
            },
            "current_extraction_proven_replay_ready": {
                "answer": "NO",
                "classification": "UNKNOWN",
                "basis": (
                    "Offline syntax and repeatability do not establish transport semantics, "
                    "electrical timing, state prerequisites, completeness for replay, or safety."
                ),
            },
            "safe_to_continue_offline_reverse_engineering": {
                "answer": "YES",
                "classification": "INFERRED",
                "basis": "The pipeline reads immutable capture files and cannot communicate with hardware.",
            },
            "safe_to_program_custom_fpga_image": {
                "answer": "NO",
                "classification": "UNKNOWN",
                "basis": "Programming remains outside the approved safety boundary.",
            },
        },
    }
    if not all(checks.values()):
        failed = [name for name, passed in checks.items() if not passed]
        raise RuntimeError(f"M4 regression checks failed: {', '.join(failed)}")
    return report, parsed


def render_markdown(report: dict[str, object]) -> str:
    observations = report["capture_observations"]
    comparison = report["candidate_comparison"]
    parsed = report["spartan6_parse_summary"]
    lines = [
        "# Cold/warm/cold configuration-traffic analysis",
        "",
        "> **Safety boundary:** This is offline analysis of recorded PCAPNG files. No USB",
        "> traffic was sent, no device was opened, and no FPGA was programmed. Candidate",
        "> bytes and decoded streams must not be replayed.",
        "",
        "Evidence labels used below: **OBSERVED** is directly measured, **INFERRED** is",
        "the best explanation of those measurements, and **UNKNOWN** is not established.",
        "",
        "## Capture evidence",
        "",
        "| Capture | State | Large OUT transfers | Size distribution | Bytes | Endpoint | Start–end (s) | Duration (s) | Raw SHA-256 |",
        "|---|---|---:|---|---:|---|---|---:|---|",
    ]
    states = {
        "original_candidate_001": "original cold-like capture",
        "cold_a": "cold A",
        "warm": "warm reopen",
        "cold_b": "cold B",
    }
    for label in ("original_candidate_001", "cold_a", "warm", "cold_b"):
        item = observations[label]
        distribution = ", ".join(
            f"{count}×{size}" for size, count in item["candidate_transfer_size_distribution"].items()
        ) or "none"
        timing = (
            f"{item['candidate_start_time_relative_seconds']:.6f}–"
            f"{item['candidate_end_time_relative_seconds']:.6f}"
            if item["candidate_present"]
            else "—"
        )
        duration = (
            f"{item['candidate_duration_seconds']:.6f}" if item["candidate_present"] else "—"
        )
        lines.append(
            f"| `{item['capture']}` | {states[label]} | {item['candidate_transfer_count']} | "
            f"{distribution} | {item['candidate_bytes']} | {item['candidate_endpoint'] or '—'} | "
            f"{timing} | {duration} | `{item['candidate_sha256'] or '—'}` |"
        )
    lines.extend(
        [
            "",
            "**OBSERVED:** Cold A, original Candidate 001, and cold B are exactly",
            "byte-identical at both the raw-candidate and normalized-clock-data levels.",
            f"Their raw SHA-256 is `{comparison['known_raw_sha256']}`. The warm capture",
            "contains no transfer of 8197 bytes, no large-OUT candidate, and no exact",
            "occurrence of Candidate 001 in its concatenated OUT application payload.",
            "",
            "The three cold sequences use bulk OUT endpoint `0x02`, with 56 transfers of",
            "8197 bytes and one final transfer of 4341 bytes (463373 bytes total). Their",
            "configuration-region durations are approximately 0.399–0.402 seconds. Full",
            "captured endpoint record counts and exact UTC/relative timestamps are retained",
            "in the companion JSON report.",
            "",
            "**INFERRED:** The cold/warm difference is state-dependent initialization",
            "behavior. It does not by itself prove which component owns that state.",
            "",
            "## Transport normalization",
            "",
            "**OBSERVED:** Each cold transfer is a syntactically complete documented FTDI",
            "MPSSE command group. `0x19` and its little-endian length-minus-one field",
            "exactly bound the retained byte-clock data; every record ends in `81 87`,",
            "and the final record also has `1b 06 00` for seven zero bits. Accounting",
            "for those commands and arguments removes exactly 288 bytes and produces",
            f"{comparison['normalized_clock_data_bytes']} bytes with SHA-256",
            f"`{comparison['normalized_clock_data_sha256_before_bit_reversal']}`. Reversing",
            f"bits within every byte produces SHA-256",
            f"`{comparison['normalized_decoded_sha256_after_bit_reversal']}`.",
            "",
            "The command meanings come from [FTDI AN_108](https://ftdichip.com/Support/Documents/AppNotes/AN_108_Command_Processor_for_MPSSE_and_MCU_Host_Bus_Emulation_Modes.pdf).",
            "Every removed byte and reason is retained in `transport_removal_ledger.csv`.",
            "**UNKNOWN:** Complete AD2 session semantics and replay safety are not established.",
            "",
            "## UG380 packet validation",
            "",
            "The decoder is based only on [AMD/Xilinx UG380 v2.11](https://docs.amd.com/v/u/en-US/ug380): Type-1/Type-2 packet",
            "tables 5-23 through 5-29, register table 5-30, command table 5-33,",
            "IDCODE table 5-13, and bitstream structure table 5-50.",
            "",
            f"- **OBSERVED:** Sync `AA99 5566` at normalized offset {parsed['sync_offset']}.",
            f"- **OBSERVED:** {parsed['valid_type1_packets']} valid Type-1 packets and "
            f"{parsed['valid_type2_packets']} valid Type-2 packets.",
            f"- **OBSERVED:** {parsed['total_fdri_words']} FDRI words ({parsed['total_fdri_bytes']} bytes).",
            f"- **OBSERVED:** IDCODE `{parsed['idcode']}` matches UG380's XC6SLX16 pattern `0xX4002093` under mask `0x0fffffff`.",
            f"- **OBSERVED:** FLR is {parsed['flr']} (`0x{parsed['flr']:04x}`).",
            f"- **OBSERVED:** WCFG, START, and final DESYNC are present; DESYNC packet/data offsets are {parsed['final_desync_packet_offset']} / {parsed['final_desync_data_offset']}.",
            f"- **OBSERVED:** {parsed['auto_crc_values']} 32-bit values occur immediately after FDRI Type-2 payloads.",
            f"- **INFERRED:** Those values are AUTO CRC words. This interpretation follows UG380's AUTO CRC bitstream element and is the alignment rule that preserves valid packets through DESYNC.",
            f"- **OBSERVED:** {parsed['total_parsed_bytes_including_sync']} bytes parse as sync/packets/AUTO CRC; {parsed['total_unparsed_bytes']} do not form packets ({parsed['pre_sync_bytes']} pre-sync `ff` bytes and one trailing `20` byte).",
            f"- **INFERRED:** The final `20` is the high byte of a trailing NOP header `0x2000`; unexplained byte count is {parsed['unexplained_unparsed_bytes']} and structural failure count is {parsed['structural_failure_count']}.",
            "",
            "The complete ordered event list—offsets, header/count words, packet type,",
            "operation, register, data hashes/previews, and decoded meaning—is in",
            "`reports/usb/spartan6_config_events.md` and `.json`.",
            "",
            "## Conclusions",
            "",
            "**IS CANDIDATE 001 SPARTAN-6 CONFIGURATION TRAFFIC? YES**",
            "",
            "**CONFIDENCE: HIGH**",
            "",
            "This is an INFERRED identification supported by three byte-identical cold",
            "observations and a complete UG380-consistent packet sequence carrying the exact",
            "XC6SLX16 device ID, configuration writes, startup, and desynchronization.",
            "",
            "**IS THE CURRENT EXTRACTION PROVEN REPLAY-READY? NO**",
            "",
            "Transport ownership, state prerequisites, low-level timing, and replay safety remain",
            "UNKNOWN. Syntax validity and repeatability do not establish replay correctness.",
            "",
            "**SAFE TO CONTINUE OFFLINE REVERSE ENGINEERING? YES**",
            "",
            "**SAFE TO PROGRAM CUSTOM FPGA IMAGE? NO**",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--output-json", type=Path, required=True)
    parser.add_argument("--output-markdown", type=Path, required=True)
    parser.add_argument("--events-json", type=Path, required=True)
    parser.add_argument("--events-markdown", type=Path, required=True)
    parser.add_argument("--tshark", type=Path)
    args = parser.parse_args()
    root = args.project_root.resolve()
    report, parsed = build_report(root, tshark=args.tshark)
    write_json(args.output_json, report)
    args.output_markdown.parent.mkdir(parents=True, exist_ok=True)
    args.output_markdown.write_text(render_markdown(report), encoding="utf-8")
    write_json(args.events_json, parsed)
    args.events_markdown.parent.mkdir(parents=True, exist_ok=True)
    args.events_markdown.write_text(
        render_event_markdown(parsed, parsed["transport_extraction"]), encoding="utf-8"
    )
    print(json.dumps({"regression_checks": report["regression_checks"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

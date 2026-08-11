"""Cross-validate Candidate 001 with two independent UG380 decoders.

This is an offline file-analysis command. It does not open a USB device and
contains no replay or programming path.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from parse_spartan6_config import validate_known_candidate
from spartan6_decoder_reference import decode_reference


FIELDS = (
    ("sync offset", "sync_offset", "sync_offset"),
    ("valid Type-1 packets", "valid_type1_packets", "type1_packets"),
    ("valid Type-2 packets", "valid_type2_packets", "type2_packets"),
    ("AUTO CRC values", "auto_crc_values", "auto_crc_values"),
    ("IDCODE", "idcode", "idcode"),
    ("XC6SLX16 masked match", "idcode_matches_xc6slx16", "idcode_matches_xc6slx16"),
    ("FLR", "flr", "flr"),
    ("FAR write packets", "far_write_packets", "far_write_packets"),
    ("total FDRI words", "total_fdri_words", "fdri_words"),
    ("command sequence", "command_sequence", "command_sequence"),
    ("final DESYNC packet offset", "final_desync_packet_offset", "final_desync_packet_offset"),
    ("parsed-through offset", "parsed_through_offset", "parsed_through_offset"),
)


def cross_validate(data: bytes) -> dict[str, object]:
    primary_report = validate_known_candidate(data)
    primary = primary_report["summary"]
    reference = decode_reference(data)
    comparisons: list[dict[str, object]] = []
    for label, primary_key, reference_key in FIELDS:
        left = primary[primary_key]
        right = reference[reference_key]
        comparisons.append(
            {
                "field": label,
                "primary": left,
                "reference": right,
                "agreement": left == right,
            }
        )
    passed = all(item["agreement"] for item in comparisons)
    return {
        "classification": "OBSERVED",
        "status": "PASS" if passed else "FAIL",
        "input_bytes": len(data),
        "decoder_independence": {
            "primary": "tools/usb/parse_spartan6_config.py",
            "reference": "tools/usb/spartan6_decoder_reference.py",
            "reference_imports_primary": False,
            "packet_definition_source": "AMD/Xilinx UG380 v2.11",
        },
        "comparisons": comparisons,
        "disagreements": [item for item in comparisons if not item["agreement"]],
    }


def render_markdown(result: dict[str, object]) -> str:
    lines = [
        "# Spartan-6 parser cross-validation",
        "",
        "> **Safety:** Offline decoding only. This result is not replay authorization.",
        "",
        f"**Result: {result['status']}**",
        "",
        "Both implementations use packet definitions from [AMD/Xilinx UG380 v2.11](https://docs.amd.com/v/u/en-US/ug380). "
        "The reference decoder has separate constants and cursor/control logic and does not import the primary parser.",
        "",
        "| Field | Primary parser | Reference decoder | Agreement |",
        "|---|---|---|---|",
    ]
    for row in result["comparisons"]:
        left = json.dumps(row["primary"], separators=(",", ":"))
        right = json.dumps(row["reference"], separators=(",", ":"))
        lines.append(
            f"| {row['field']} | `{left}` | `{right}` | "
            f"{'PASS' if row['agreement'] else 'FAIL'} |"
        )
    lines.extend(
        [
            "",
            "## Evidence classification",
            "",
            "- **OBSERVED:** The two programs independently produced the values above from the same normalized, bit-reversed bytes.",
            "- **INFERRED:** Agreement substantially reduces implementation-specific parsing risk; it does not prove transport replay semantics.",
            "- **UNKNOWN:** The captured image's proprietary design intent and all undocumented session state remain unknown.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output-markdown", required=True, type=Path)
    parser.add_argument("--output-json", type=Path)
    args = parser.parse_args()
    result = cross_validate(args.input.read_bytes())
    args.output_markdown.parent.mkdir(parents=True, exist_ok=True)
    args.output_markdown.write_text(render_markdown(result), encoding="utf-8")
    if args.output_json:
        args.output_json.parent.mkdir(parents=True, exist_ok=True)
        args.output_json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"parser cross-validation: {result['status']}")
    return 0 if result["status"] == "PASS" else 2


if __name__ == "__main__":
    raise SystemExit(main())

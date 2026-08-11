"""Align two offline captures by endpoint/direction/transfer-size operations."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from usb_capture import Capture, compare_payload_operations, require_one_node, write_json


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture_a", type=Path)
    parser.add_argument("capture_b", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--tshark", type=Path)
    args = parser.parse_args()

    first = Capture.load(args.capture_a, tshark=args.tshark)
    second = Capture.load(args.capture_b, tshark=args.tshark)
    result = compare_payload_operations(
        first, require_one_node(first), second, require_one_node(second)
    )
    write_json(args.output, result)
    summary = {key: value for key, value in result.items() if key not in {"aligned_operations", "alignment_opcodes"}}
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


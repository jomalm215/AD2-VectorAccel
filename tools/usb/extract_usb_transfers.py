"""Extract capture-local AD2-candidate USB operations to deterministic JSONL."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from usb_capture import Capture, packet_to_json, payload_packets, require_one_node


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--payload-only", action="store_true")
    parser.add_argument("--tshark", type=Path)
    args = parser.parse_args()

    capture = Capture.load(args.capture, tshark=args.tshark)
    node = require_one_node(capture)
    packets = payload_packets(capture, node) if args.payload_only else capture.node_packets(node)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="\n") as handle:
        for packet in packets:
            handle.write(json.dumps(packet_to_json(packet), sort_keys=True, separators=(",", ":")) + "\n")
    print(f"Wrote {len(packets)} operations to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


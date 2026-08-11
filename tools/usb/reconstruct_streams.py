"""Reconstruct time-contiguous decoded payload streams from an offline capture."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from usb_capture import Capture, reconstruct_streams, require_one_node, write_json


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--direction", choices=("IN", "OUT"))
    parser.add_argument("--max-gap-ms", type=float, default=50.0)
    parser.add_argument("--minimum-bytes", type=int, default=1)
    parser.add_argument("--write-binaries", action="store_true")
    parser.add_argument("--tshark", type=Path)
    args = parser.parse_args()
    if args.max_gap_ms < 0 or args.minimum_bytes < 0:
        parser.error("gap and minimum size must be non-negative")

    capture = Capture.load(args.capture, tshark=args.tshark)
    streams = [
        stream
        for stream in reconstruct_streams(
            capture,
            require_one_node(capture),
            max_gap_seconds=args.max_gap_ms / 1000,
            direction=args.direction,
        )
        if len(stream.payload) >= args.minimum_bytes
    ]
    args.output_dir.mkdir(parents=True, exist_ok=True)
    metadata = []
    for stream in streams:
        item = stream.metadata()
        if args.write_binaries:
            filename = f"stream_{stream.sequence:04d}_{stream.direction.lower()}_{stream.endpoint:02x}.bin"
            (args.output_dir / filename).write_bytes(stream.payload)
            item["binary"] = filename
        metadata.append(item)
    write_json(args.output_dir / "streams.json", metadata)
    print(json.dumps({"capture": capture.path.name, "streams": len(streams)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


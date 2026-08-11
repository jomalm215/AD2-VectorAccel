"""Run non-probative Xilinx framing heuristics on offline candidate binaries."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from usb_capture import write_json, xilinx_heuristics


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binaries", nargs="+", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    results = []
    for path in args.binaries:
        if not path.is_file():
            parser.error(f"candidate does not exist: {path}")
        result = xilinx_heuristics(path.read_bytes())
        result["candidate"] = path.name
        results.append(result)
    if args.output:
        write_json(args.output, results)
    print(json.dumps(results, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


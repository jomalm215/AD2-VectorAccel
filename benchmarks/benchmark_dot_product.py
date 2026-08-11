"""Deterministic scalar baseline for future accelerator comparisons."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import random
import time


def build_corpus(seed: int, corpus_size: int) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    rng = random.Random(seed)
    return [
        (
            tuple(rng.randint(-128, 127) for _ in range(16)),
            tuple(rng.randint(-128, 127) for _ in range(16)),
        )
        for _ in range(corpus_size)
    ]


def dot_product(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    return sum(left * right for left, right in zip(a, b, strict=True))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--iterations", type=int, default=100_000)
    parser.add_argument("--corpus-size", type=int, default=1024)
    parser.add_argument("--seed", type=lambda value: int(value, 0), default=0xA2D20001)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.iterations <= 0 or args.corpus_size <= 0:
        parser.error("iterations and corpus-size must be positive")

    corpus = build_corpus(args.seed, args.corpus_size)
    corpus_json = json.dumps(corpus, separators=(",", ":"), sort_keys=True).encode()
    expected = [dot_product(a, b) for a, b in corpus]

    checksum = 0
    started = time.perf_counter_ns()
    for index in range(args.iterations):
        a, b = corpus[index % len(corpus)]
        result = dot_product(a, b)
        if result != expected[index % len(expected)]:
            raise RuntimeError("baseline self-check failed")
        checksum = (checksum + result) & 0xFFFFFFFFFFFFFFFF
    elapsed_ns = time.perf_counter_ns() - started

    report = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "benchmark": "python_scalar_signed_int8_dot16",
        "classification": "CPU baseline; not an AD2 result",
        "seed": args.seed,
        "corpus_size": args.corpus_size,
        "corpus_sha256": hashlib.sha256(corpus_json).hexdigest(),
        "iterations": args.iterations,
        "elapsed_ns": elapsed_ns,
        "dot_products_per_second": args.iterations / (elapsed_ns / 1_000_000_000),
        "checksum_u64": checksum,
        "python": platform.python_version(),
        "platform": platform.platform(),
    }
    rendered = json.dumps(report, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
        print(f"Wrote {args.output}")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


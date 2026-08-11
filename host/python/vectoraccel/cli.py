"""CLI for safe discovery and open/close smoke tests."""

from __future__ import annotations

import argparse
from collections.abc import Sequence
import sys

from .device import AD2Device
from .dwf_loader import load_dwf
from .logging_utils import configure_logging, log_event


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="vectoraccel")
    parser.add_argument("--log-file", help="JSONL log path (default: logs/vectoraccel.jsonl)")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("list", help="enumerate devices without opening them")
    subparsers.add_parser(
        "device-info",
        help="enumerate, safely open, and immediately close the first Analog Discovery 2",
    )
    return parser


def _print_device(index: int, model: str, serial: str, user_name: str, opened: bool) -> None:
    print(f"Device {index}: {model}")
    print(f"  Serial: {serial}")
    print(f"  User name: {user_name or '(not set)'}")
    print(f"  Already open: {opened}")


def main(argv: Sequence[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    logger = configure_logging(args.log_file)
    try:
        sdk = load_dwf()
        version = sdk.version()
        print(f"WaveForms SDK version: {version}")

        if args.command == "list":
            devices = AD2Device.enumerate(sdk, logger=logger)
            print(f"Compatible devices: {len(devices)}")
            for info in devices:
                _print_device(
                    info.index, info.model, info.serial, info.user_name, info.is_opened
                )
            print("RESULT: PASS")
            return 0

        with AD2Device.open_first(sdk, logger=logger) as device:
            print(f"Model: {device.model}")
            print(f"Serial: {device.serial}")
            print("Device opened safely; no output functions were called.")
        print("Device closed safely.")
        print("RESULT: PASS")
        log_event(
            logger,
            operation="device-info",
            status="PASS",
            sdk_version=version,
            model=device.model,
            serial=device.serial,
        )
        return 0
    except Exception as exc:
        log_event(logger, operation=args.command, status="FAIL", exception=exc)
        print(f"ERROR: {exc}", file=sys.stderr)
        print("RESULT: FAIL", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())


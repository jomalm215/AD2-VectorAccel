"""Compatibility wrapper for the safe open/close smoke test."""

from vectoraccel.cli import main


if __name__ == "__main__":
    raise SystemExit(main(["device-info"]))


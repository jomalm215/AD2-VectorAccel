"""Compatibility wrapper for safe device enumeration."""

from vectoraccel.cli import main


if __name__ == "__main__":
    raise SystemExit(main(["list"]))


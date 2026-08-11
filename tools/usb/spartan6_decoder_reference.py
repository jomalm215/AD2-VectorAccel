"""Independent UG380 Spartan-6 decoder used to cross-check the main parser.

This implementation deliberately does not import ``parse_spartan6_config``.
Its constants, cursor logic, validation, and summary construction are separate.
Input is an already byte-bit-reversed configuration byte stream. The module is
offline-only and has no USB or device communication capability.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


class ReferenceDecodeError(ValueError):
    """A deterministic structural or semantic decode failure."""


# Independently transcribed from AMD/Xilinx UG380 v2.11 Tables 5-30 and 5-33.
REGISTER_NAMES = {
    0x00: "CRC", 0x01: "FAR_MAJ", 0x02: "FAR_MIN", 0x03: "FDRI",
    0x04: "FDRO", 0x05: "CMD", 0x06: "CTL", 0x07: "MASK",
    0x08: "STAT", 0x09: "LOUT", 0x0A: "COR1", 0x0B: "COR2",
    0x0C: "PWRDN_REG", 0x0D: "FLR", 0x0E: "IDCODE", 0x0F: "CWDT",
    0x10: "HC_OPT_REG", 0x12: "CSBO", 0x13: "GENERAL1",
    0x14: "GENERAL2", 0x15: "GENERAL3", 0x16: "GENERAL4",
    0x17: "GENERAL5", 0x18: "MODE_REG", 0x19: "PU_GWE",
    0x1A: "PU_GTS", 0x1B: "MFWR", 0x1C: "CCLK_FREQ",
    0x1D: "SEU_OPT", 0x1E: "EXP_SIGN", 0x1F: "RDBK_SIGN",
    0x20: "BOOTSTS", 0x21: "EYE_MASK", 0x22: "CBC_REG",
}

COMMAND_NAMES = {
    0x00: "NULL", 0x01: "WCFG", 0x02: "MFW", 0x03: "LFRM",
    0x04: "RCFG", 0x05: "START", 0x07: "RCRC", 0x08: "AGHIGH",
    0x0A: "GRESTORE", 0x0B: "SHUTDOWN", 0x0D: "DESYNC",
    0x0E: "IPROG",
}

OPERATION_NAMES = ("NOP", "READ", "WRITE", "RESERVED")
SYNC_BYTES = b"\xaa\x99\x55\x66"


def _word(data: bytes, offset: int) -> int:
    return (data[offset] << 8) | data[offset + 1]


def decode_reference(data: bytes, *, known_candidate_profile: bool = True) -> dict[str, object]:
    """Decode with independent word-oriented control flow and strict checks."""

    sync = data.find(SYNC_BYTES)
    if sync < 0:
        raise ReferenceDecodeError("synchronization words AA99 5566 not found")
    if known_candidate_profile:
        if sync != 16:
            raise ReferenceDecodeError(f"known candidate sync offset is {sync}, expected 16")
        if data[:sync] != b"\xff" * 16:
            raise ReferenceDecodeError("known candidate preamble is not sixteen 0xff bytes")

    position = sync + len(SYNC_BYTES)
    type1_packets = 0
    type2_packets = 0
    automatic_crc_words = 0
    fdri_word_total = 0
    far_packet_total = 0
    idcode: int | None = None
    flr: int | None = None
    command_sequence: list[str] = []
    final_desync: int | None = None
    events: list[dict[str, object]] = []

    while position + 1 < len(data):
        packet_offset = position
        header = _word(data, position)
        header_kind = header & 0xE000
        operation_code = (header >> 11) & 0x3
        register_code = (header >> 5) & 0x3F
        short_count = header & 0x1F
        operation = OPERATION_NAMES[operation_code]
        if operation_code == 3:
            raise ReferenceDecodeError(
                f"reserved opcode in header 0x{header:04x} at byte {packet_offset}"
            )
        register = REGISTER_NAMES.get(register_code)
        if register is None:
            raise ReferenceDecodeError(
                f"register address 0x{register_code:02x} is not assigned by UG380 at byte {packet_offset}"
            )

        if header_kind == 0x2000:  # Type 1: UG380 Table 5-24, type bits 001.
            data_start = position + 2
            data_stop = data_start + short_count * 2
            if data_stop > len(data):
                raise ReferenceDecodeError(f"truncated Type-1 data at byte {packet_offset}")
            values = [_word(data, index) for index in range(data_start, data_stop, 2)]
            type1_packets += 1
            events.append(
                {
                    "offset": packet_offset,
                    "packet_type": "TYPE1",
                    "operation": operation,
                    "register": register,
                    "word_count": short_count,
                }
            )
            position = data_stop

            if operation == "WRITE" and register == "CMD" and values:
                command = COMMAND_NAMES.get(values[0])
                if command is None:
                    raise ReferenceDecodeError(
                        f"CMD value 0x{values[0]:04x} is not assigned by UG380 at byte {data_start}"
                    )
                command_sequence.append(command)
                if command == "DESYNC":
                    final_desync = packet_offset
            elif operation == "WRITE" and register == "IDCODE":
                if len(values) != 2:
                    raise ReferenceDecodeError("IDCODE write does not contain two 16-bit words")
                idcode = (values[0] << 16) | values[1]
            elif operation == "WRITE" and register == "FLR":
                if len(values) != 1:
                    raise ReferenceDecodeError("FLR write does not contain exactly one word")
                flr = values[0]
            if operation == "WRITE" and register in {"FAR_MAJ", "FAR_MIN"}:
                far_packet_total += 1

        elif header_kind == 0x4000:  # Type 2: UG380 Table 5-26, type bits 010.
            if short_count != 0:
                raise ReferenceDecodeError(
                    f"Type-2 unused low header bits are nonzero at byte {packet_offset}"
                )
            if position + 6 > len(data):
                raise ReferenceDecodeError(f"truncated Type-2 word count at byte {packet_offset}")
            count_msw = _word(data, position + 2)
            count_lsw = _word(data, position + 4)
            if count_msw & 0xF000:
                raise ReferenceDecodeError(
                    f"Type-2 WC1 reserved bits are nonzero at byte {position + 2}"
                )
            long_count = (count_msw << 16) | count_lsw
            data_stop = position + 6 + long_count * 2
            if data_stop > len(data):
                raise ReferenceDecodeError(
                    f"truncated Type-2 payload at byte {packet_offset}: declares {long_count} words"
                )
            type2_packets += 1
            events.append(
                {
                    "offset": packet_offset,
                    "packet_type": "TYPE2",
                    "operation": operation,
                    "register": register,
                    "word_count": long_count,
                }
            )
            position = data_stop
            if operation == "WRITE" and register == "FDRI":
                fdri_word_total += long_count
                # UG380 Table 5-50 places the automatic CRC after configuration
                # body data. The observed stream requires two 16-bit CRC words
                # after every FDRI block to preserve packet alignment.
                if position + 4 > len(data):
                    raise ReferenceDecodeError(f"missing 32-bit AUTO CRC at byte {position}")
                position += 4
                automatic_crc_words += 1
        else:
            raise ReferenceDecodeError(
                f"unsupported UG380 packet type in word 0x{header:04x} at byte {packet_offset}"
            )

    trailing = data[position:]
    if known_candidate_profile and trailing != b"\x20":
        raise ReferenceDecodeError(
            f"known candidate trailing bytes are {trailing.hex() or '<none>'}, expected 20"
        )
    if idcode is None:
        raise ReferenceDecodeError("no IDCODE write found")
    if flr is None:
        raise ReferenceDecodeError("no FLR write found")
    if "WCFG" not in command_sequence:
        raise ReferenceDecodeError("no WCFG command found")
    if "START" not in command_sequence:
        raise ReferenceDecodeError("no START command found")
    if "DESYNC" not in command_sequence:
        raise ReferenceDecodeError("no DESYNC command found")

    return {
        "decoder": "independent reference decoder",
        "source": {
            "document": "AMD/Xilinx UG380",
            "revision": "v2.11, March 22, 2019",
            "url": "https://docs.amd.com/v/u/en-US/ug380",
        },
        "sync_offset": sync,
        "type1_packets": type1_packets,
        "type2_packets": type2_packets,
        "auto_crc_values": automatic_crc_words,
        "idcode": f"0x{idcode:08x}",
        "idcode_matches_xc6slx16": (idcode & 0x0FFFFFFF) == 0x04002093,
        "flr": flr,
        "far_write_packets": far_packet_total,
        "fdri_words": fdri_word_total,
        "command_sequence": command_sequence,
        "final_desync_packet_offset": final_desync,
        "parsed_through_offset": position,
        "trailing_hex": trailing.hex(),
        "events": events,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="already bit-reversed Spartan-6 stream")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = decode_reference(args.input.read_bytes())
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    summary = {key: value for key, value in result.items() if key != "events"}
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

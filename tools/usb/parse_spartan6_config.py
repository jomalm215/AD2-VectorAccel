"""Offline Spartan-6 configuration packet parser for AD2 USB candidates.

The packet, register, command, synchronization, IDCODE, and CRC definitions in
this module come only from AMD/Xilinx UG380 v2.11 (March 22, 2019), principally
Tables 5-13, 5-23 through 5-30, 5-33, and 5-50.  This tool reads files only.  It
has no USB, device-open, replay, or programming capability.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Sequence

from usb_capture import reverse_bits_each_byte, write_json

UG380 = {
    "document": "AMD/Xilinx UG380, Spartan-6 FPGA Configuration User Guide",
    "revision": "v2.11, March 22, 2019",
    "url": "https://docs.amd.com/v/u/en-US/ug380",
    "packet_tables": ["5-23", "5-24", "5-25", "5-26", "5-27", "5-28", "5-29"],
    "register_table": "5-30",
    "command_table": "5-33",
    "idcode_table": "5-13",
    "bitstream_structure_table": "5-50",
}

SYNC = bytes.fromhex("aa995566")
XC6SLX16_IDCODE_MASK = 0x0FFFFFFF
XC6SLX16_IDCODE_VALUE = 0x04002093

# UG380 Table 5-30. Address 0x11 is not assigned in the table.
REGISTERS = {
    0x00: "CRC",
    0x01: "FAR_MAJ",
    0x02: "FAR_MIN",
    0x03: "FDRI",
    0x04: "FDRO",
    0x05: "CMD",
    0x06: "CTL",
    0x07: "MASK",
    0x08: "STAT",
    0x09: "LOUT",
    0x0A: "COR1",
    0x0B: "COR2",
    0x0C: "PWRDN_REG",
    0x0D: "FLR",
    0x0E: "IDCODE",
    0x0F: "CWDT",
    0x10: "HC_OPT_REG",
    0x12: "CSBO",
    0x13: "GENERAL1",
    0x14: "GENERAL2",
    0x15: "GENERAL3",
    0x16: "GENERAL4",
    0x17: "GENERAL5",
    0x18: "MODE_REG",
    0x19: "PU_GWE",
    0x1A: "PU_GTS",
    0x1B: "MFWR",
    0x1C: "CCLK_FREQ",
    0x1D: "SEU_OPT",
    0x1E: "EXP_SIGN",
    0x1F: "RDBK_SIGN",
    0x20: "BOOTSTS",
    0x21: "EYE_MASK",
    0x22: "CBC_REG",
}

# UG380 Table 5-23.
OPCODES = {0: "NOP", 1: "READ", 2: "WRITE", 3: "RESERVED"}

# UG380 Table 5-33. Values 0x06, 0x09, 0x0C, and 0x0F+ are not assigned there.
COMMANDS = {
    0x00: "NULL",
    0x01: "WCFG",
    0x02: "MFW",
    0x03: "LFRM",
    0x04: "RCFG",
    0x05: "START",
    0x07: "RCRC",
    0x08: "AGHIGH",
    0x0A: "GRESTORE",
    0x0B: "SHUTDOWN",
    0x0D: "DESYNC",
    0x0E: "IPROG",
}


class Spartan6ParseError(ValueError):
    """Raised when candidate framing or packet structure is not reproducible."""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _hex_words(data: bytes) -> list[str]:
    return [f"0x{int.from_bytes(data[i:i + 2], 'big'):04x}" for i in range(0, len(data), 2)]


def split_candidate(raw: bytes, transfer_sizes: Sequence[int]) -> list[bytes]:
    """Split a raw candidate using capture-retained application-transfer sizes."""

    if any(size <= 0 for size in transfer_sizes):
        raise Spartan6ParseError("all transfer sizes must be positive")
    if sum(transfer_sizes) != len(raw):
        raise Spartan6ParseError(
            f"transfer sizes sum to {sum(transfer_sizes)}, candidate has {len(raw)} bytes"
        )
    transfers: list[bytes] = []
    cursor = 0
    for size in transfer_sizes:
        transfers.append(raw[cursor : cursor + size])
        cursor += size
    return transfers


def remove_ad2_transport(transfers: Sequence[bytes]) -> tuple[bytes, dict[str, object]]:
    """Remove the observed 0x19/length/trailer envelope from each transfer.

    This is an evidence-based extraction rule, not a claimed public AD2 protocol
    specification. Every removed byte is represented by an exact-offset ledger entry.
    """

    normalized = bytearray()
    ledger: list[dict[str, object]] = []
    segments: list[dict[str, object]] = []
    raw_offset = 0
    for index, transfer in enumerate(transfers, 1):
        if len(transfer) < 3:
            raise Spartan6ParseError(f"transfer {index} is shorter than its three-byte prefix")
        if transfer[0] != 0x19:
            raise Spartan6ParseError(
                f"transfer {index} has prefix 0x{transfer[0]:02x}, expected observed 0x19"
            )
        declared = int.from_bytes(transfer[1:3], "little") + 1
        data_end = 3 + declared
        if data_end > len(transfer):
            raise Spartan6ParseError(
                f"transfer {index} declares {declared} data bytes but has only {len(transfer) - 3}"
            )
        retained = transfer[3:data_end]
        trailer = transfer[data_end:]
        ledger.extend(
            (
                {
                    "transfer": index,
                    "raw_offset": raw_offset,
                    "length": 1,
                    "hex": transfer[:1].hex(),
                    "classification": "OBSERVED",
                    "reason": "constant 0x19 transfer prefix outside the declared clock-data extent",
                },
                {
                    "transfer": index,
                    "raw_offset": raw_offset + 1,
                    "length": 2,
                    "hex": transfer[1:3].hex(),
                    "classification": "OBSERVED",
                    "reason": (
                        "little-endian length-minus-one field; decoded value "
                        f"{declared} exactly bounds the retained bytes"
                    ),
                },
            )
        )
        if trailer:
            ledger.append(
                {
                    "transfer": index,
                    "raw_offset": raw_offset + data_end,
                    "length": len(trailer),
                    "hex": trailer.hex(),
                    "classification": "INFERRED",
                    "reason": "transport trailer because it follows the validated declared clock-data extent",
                }
            )
        normalized_start = len(normalized)
        normalized.extend(retained)
        segments.append(
            {
                "transfer": index,
                "raw_offset": raw_offset,
                "raw_bytes": len(transfer),
                "declared_clock_data_bytes": declared,
                "normalized_offset": normalized_start,
                "trailer_bytes": len(trailer),
                "trailer_hex": trailer.hex(),
            }
        )
        raw_offset += len(transfer)

    raw = b"".join(transfers)
    removed = sum(int(entry["length"]) for entry in ledger)
    if len(raw) - len(normalized) != removed:
        raise AssertionError("removal ledger does not cover every removed byte")
    return bytes(normalized), {
        "classification": "INFERRED AD2 transport extraction validated by internal length invariants",
        "raw_bytes": len(raw),
        "raw_sha256": sha256(raw),
        "transfer_count": len(transfers),
        "normalized_bytes": len(normalized),
        "normalized_sha256_before_bit_reversal": sha256(bytes(normalized)),
        "removed_bytes": removed,
        "removed_byte_ledger": ledger,
        "segments": segments,
    }


def _register_name(address: int) -> str:
    return REGISTERS.get(address, f"UNKNOWN_0x{address:02x}")


def _data_summary(data: bytes, *, full: bool) -> dict[str, object]:
    words = _hex_words(data)
    if full:
        return {"words": words, "sha256": sha256(data)}
    return {
        "sha256": sha256(data),
        "first_words": words[:8],
        "last_words": words[-8:] if len(words) > 8 else words,
        "omitted_middle_words": max(0, len(words) - 16),
    }


def _decode_type1_meaning(register: str, opcode: str, values: list[int]) -> str:
    if opcode == "NOP":
        return "No operation (UG380 Table 5-23)"
    if opcode != "WRITE":
        return f"{opcode} {register}"
    if register == "CMD" and values:
        return f"CMD {COMMANDS.get(values[0], f'UNKNOWN_0x{values[0]:04x}')}"
    if register == "IDCODE" and len(values) == 2:
        value = (values[0] << 16) | values[1]
        match = (value & XC6SLX16_IDCODE_MASK) == XC6SLX16_IDCODE_VALUE
        return f"IDCODE 0x{value:08x}; XC6SLX16 masked match={str(match).lower()}"
    if register == "FLR" and values:
        return f"FLR frame length {values[0]} 16-bit words"
    if register == "FAR_MAJ" and len(values) == 2:
        return f"FAR_MAJ=0x{values[0]:04x}, FAR_MIN=0x{values[1]:04x}"
    if register in {"FAR_MAJ", "FAR_MIN"} and values:
        return f"{register}=0x{values[0]:04x}"
    if register == "CRC" and len(values) == 2:
        return f"explicit 32-bit CRC check value 0x{(values[0] << 16) | values[1]:08x}"
    return f"WRITE {len(values)} word(s) to {register}"


def parse_spartan6_config(clock_data: bytes, *, reverse_bits: bool = False) -> dict[str, object]:
    """Parse a normalized AD2 clock-data stream using UG380's 16-bit grammar."""

    decoded = reverse_bits_each_byte(clock_data) if reverse_bits else clock_data
    sync_offset = decoded.find(SYNC)
    if sync_offset < 0:
        raise Spartan6ParseError("UG380 synchronization sequence AA99 5566 was not found")

    events: list[dict[str, object]] = []
    if sync_offset:
        prefix = decoded[:sync_offset]
        events.append(
            {
                "sequence": len(events),
                "offset": 0,
                "end_offset_exclusive": sync_offset,
                "raw_hex": prefix.hex(),
                "packet_type": "PRE_SYNC",
                "operation": None,
                "register": None,
                "data": {"bytes": len(prefix)},
                "decoded_meaning": "bytes before synchronization; all 0xff" if set(prefix) <= {0xFF} else "bytes before synchronization",
            }
        )
    events.append(
        {
            "sequence": len(events),
            "offset": sync_offset,
            "end_offset_exclusive": sync_offset + 4,
            "raw_words": ["0xaa99", "0x5566"],
            "packet_type": "SYNC",
            "operation": None,
            "register": None,
            "data": {},
            "decoded_meaning": "Spartan-6 synchronization words (UG380 Table 5-50)",
        }
    )

    cursor = sync_offset + 4
    type1_count = 0
    type2_count = 0
    auto_crc_count = 0
    fdri_words = 0
    commands: list[dict[str, object]] = []
    idcodes: list[dict[str, object]] = []
    flr_writes: list[dict[str, object]] = []
    far_writes: list[dict[str, object]] = []
    structural_failures: list[dict[str, object]] = []
    packet_bytes = 0
    final_desync_packet_offset: int | None = None
    final_desync_data_offset: int | None = None

    while cursor < len(decoded):
        remaining = len(decoded) - cursor
        if remaining < 2:
            break
        start = cursor
        header = int.from_bytes(decoded[cursor : cursor + 2], "big")
        packet_type = (header >> 13) & 0x7
        opcode_value = (header >> 11) & 0x3
        register_address = (header >> 5) & 0x3F
        short_count = header & 0x1F
        opcode = OPCODES[opcode_value]
        register = _register_name(register_address)

        if packet_type == 1:
            end = cursor + 2 + 2 * short_count
            if end > len(decoded):
                structural_failures.append({"offset": start, "reason": "truncated Type-1 data"})
                break
            data = decoded[cursor + 2 : end]
            values = [int.from_bytes(data[i : i + 2], "big") for i in range(0, len(data), 2)]
            event = {
                "sequence": len(events),
                "offset": start,
                "end_offset_exclusive": end,
                "raw_words": [f"0x{header:04x}"],
                "packet_type": "TYPE1",
                "operation": opcode,
                "opcode": opcode_value,
                "register": register,
                "register_address": register_address,
                "word_count": short_count,
                "data": _data_summary(data, full=True),
                "decoded_meaning": _decode_type1_meaning(register, opcode, values),
            }
            events.append(event)
            type1_count += 1
            packet_bytes += end - start
            cursor = end

            if opcode == "WRITE" and register == "CMD" and values:
                name = COMMANDS.get(values[0], f"UNKNOWN_0x{values[0]:04x}")
                command = {
                    "packet_offset": start,
                    "data_offset": start + 2,
                    "value": values[0],
                    "value_hex": f"0x{values[0]:04x}",
                    "command": name,
                }
                commands.append(command)
                if name == "DESYNC":
                    final_desync_packet_offset = start
                    final_desync_data_offset = start + 2
            elif opcode == "WRITE" and register == "IDCODE" and len(values) == 2:
                value = (values[0] << 16) | values[1]
                idcodes.append(
                    {
                        "packet_offset": start,
                        "value": value,
                        "value_hex": f"0x{value:08x}",
                        "xc6slx16_mask": f"0x{XC6SLX16_IDCODE_MASK:08x}",
                        "xc6slx16_expected": "0xX4002093",
                        "matches_xc6slx16": (value & XC6SLX16_IDCODE_MASK)
                        == XC6SLX16_IDCODE_VALUE,
                    }
                )
            elif opcode == "WRITE" and register == "FLR" and values:
                flr_writes.append({"packet_offset": start, "value": values[0]})
            elif opcode == "WRITE" and register in {"FAR_MAJ", "FAR_MIN"}:
                far_writes.append(
                    {
                        "packet_offset": start,
                        "register": register,
                        "values": [f"0x{value:04x}" for value in values],
                    }
                )

        elif packet_type == 2:
            if short_count != 0:
                structural_failures.append(
                    {"offset": start, "reason": "Type-2 low five header bits are not zero"}
                )
                break
            if cursor + 6 > len(decoded):
                structural_failures.append({"offset": start, "reason": "truncated Type-2 count"})
                break
            count_high = int.from_bytes(decoded[cursor + 2 : cursor + 4], "big")
            count_low = int.from_bytes(decoded[cursor + 4 : cursor + 6], "big")
            if count_high & 0xF000:
                structural_failures.append(
                    {"offset": start + 2, "reason": "Type-2 WC1 reserved high bits are nonzero"}
                )
                break
            count = (count_high << 16) | count_low
            end = cursor + 6 + 2 * count
            if end > len(decoded):
                structural_failures.append(
                    {"offset": start, "reason": f"truncated Type-2 data, declares {count} words"}
                )
                break
            data = decoded[cursor + 6 : end]
            meaning = f"{opcode} {count} word(s) to {register}"
            if opcode == "WRITE" and register == "FDRI":
                meaning = f"FDRI configuration-data write, {count} 16-bit words"
                fdri_words += count
            events.append(
                {
                    "sequence": len(events),
                    "offset": start,
                    "end_offset_exclusive": end,
                    "raw_words": [
                        f"0x{header:04x}",
                        f"0x{count_high:04x}",
                        f"0x{count_low:04x}",
                    ],
                    "packet_type": "TYPE2",
                    "operation": opcode,
                    "opcode": opcode_value,
                    "register": register,
                    "register_address": register_address,
                    "word_count": count,
                    "data": _data_summary(data, full=False),
                    "decoded_meaning": meaning,
                }
            )
            type2_count += 1
            packet_bytes += end - start
            cursor = end

            # UG380 Table 5-50 places an AUTO CRC word after configuration data;
            # the CRC register is 32-bit. In this stream, consuming the next two
            # 16-bit words after every Type-2 FDRI write is the unique rule that
            # preserves valid packet alignment through the final DESYNC.
            if opcode == "WRITE" and register == "FDRI":
                if cursor + 4 > len(decoded):
                    structural_failures.append(
                        {"offset": cursor, "reason": "missing 32-bit AUTO CRC after FDRI"}
                    )
                    break
                crc_data = decoded[cursor : cursor + 4]
                crc_value = int.from_bytes(crc_data, "big")
                events.append(
                    {
                        "sequence": len(events),
                        "offset": cursor,
                        "end_offset_exclusive": cursor + 4,
                        "raw_words": _hex_words(crc_data),
                        "packet_type": "AUTO_CRC",
                        "operation": "CHECK",
                        "register": "CRC",
                        "word_count": 2,
                        "data": {"value": crc_value, "value_hex": f"0x{crc_value:08x}"},
                        "classification": "INFERRED",
                        "decoded_meaning": "32-bit automatic CRC value following FDRI data",
                    }
                )
                auto_crc_count += 1
                packet_bytes += 4
                cursor += 4
        else:
            structural_failures.append(
                {
                    "offset": start,
                    "reason": f"word 0x{header:04x} has unsupported UG380 packet type {packet_type}",
                }
            )
            break

    trailing = decoded[cursor:]
    unexplained_trailing = len(trailing)
    trailing_reason = None
    if trailing:
        if trailing == b"\x20":
            trailing_reason = "single high byte of the UG380 NOP header 0x2000; no full word remains"
            unexplained_trailing = 0
        else:
            trailing_reason = "incomplete trailing 16-bit word"
        events.append(
            {
                "sequence": len(events),
                "offset": cursor,
                "end_offset_exclusive": len(decoded),
                "raw_hex": trailing.hex(),
                "packet_type": "TRAILING_PARTIAL_WORD",
                "operation": None,
                "register": None,
                "data": {"bytes": len(trailing)},
                "classification": "INFERRED" if unexplained_trailing == 0 else "UNKNOWN",
                "decoded_meaning": trailing_reason,
            }
        )

    pre_sync_bytes = sync_offset
    total_parsed_bytes = 4 + packet_bytes
    total_unparsed_bytes = pre_sync_bytes + len(trailing)
    normalized_sha = sha256(decoded)
    command_names = [str(command["command"]) for command in commands]
    structural_complete = not structural_failures and unexplained_trailing == 0
    return {
        "source_definition": UG380,
        "transform": {
            "reverse_bits_within_each_byte": reverse_bits,
            "input_bytes": len(clock_data),
            "input_sha256": sha256(clock_data),
            "decoded_bytes": len(decoded),
            "decoded_sha256": normalized_sha,
        },
        "summary": {
            "total_normalized_bytes": len(decoded),
            "total_parsed_bytes_including_sync": total_parsed_bytes,
            "total_unparsed_bytes": total_unparsed_bytes,
            "pre_sync_bytes": pre_sync_bytes,
            "trailing_partial_bytes": len(trailing),
            "unexplained_unparsed_bytes": unexplained_trailing,
            "sync_offset": sync_offset,
            "valid_type1_packets": type1_count,
            "valid_type2_packets": type2_count,
            "auto_crc_values": auto_crc_count,
            "total_fdri_words": fdri_words,
            "total_fdri_bytes": fdri_words * 2,
            "far_write_packets": len(far_writes),
            "idcode": idcodes[-1]["value_hex"] if idcodes else None,
            "idcode_matches_xc6slx16": bool(idcodes and idcodes[-1]["matches_xc6slx16"]),
            "flr": flr_writes[-1]["value"] if flr_writes else None,
            "command_sequence": command_names,
            "wcfg_found": "WCFG" in command_names,
            "start_found": "START" in command_names,
            "desync_found": "DESYNC" in command_names,
            "final_desync_packet_offset": final_desync_packet_offset,
            "final_desync_data_offset": final_desync_data_offset,
            "structural_failure_count": len(structural_failures),
            "structural_complete": structural_complete,
            "parsed_through_offset": cursor,
        },
        "idcode_writes": idcodes,
        "flr_writes": flr_writes,
        "far_writes": far_writes,
        "commands": commands,
        "structural_failures": structural_failures,
        "unparsed_regions": [
            {
                "offset": 0,
                "length": pre_sync_bytes,
                "hex": decoded[:sync_offset].hex(),
                "classification": "OBSERVED pre-sync fill",
            },
            {
                "offset": cursor,
                "length": len(trailing),
                "hex": trailing.hex(),
                "classification": "INFERRED accounted partial NOP" if unexplained_trailing == 0 else "UNKNOWN",
                "reason": trailing_reason,
            },
        ],
        "events": events,
    }


def validate_known_candidate(clock_data: bytes, *, reverse_bits: bool = False) -> dict[str, object]:
    """Strictly validate the established Candidate 001 semantic profile.

    This intentionally checks more than the generic UG380 grammar so offline
    mutation tests fail on missing semantic landmarks instead of merely
    producing a different but structurally parseable packet stream.
    """

    report = parse_spartan6_config(clock_data, reverse_bits=reverse_bits)
    summary = report["summary"]
    errors: list[str] = []
    if summary["sync_offset"] != 16:
        errors.append(f"sync offset {summary['sync_offset']} != expected 16")
    prefix = report["unparsed_regions"][0]
    if prefix["length"] != 16 or prefix["hex"] != "ff" * 16:
        errors.append("preamble is not exactly sixteen 0xff bytes")
    if not summary["structural_complete"]:
        errors.extend(item["reason"] for item in report["structural_failures"])
        if summary["unexplained_unparsed_bytes"]:
            errors.append(
                f"{summary['unexplained_unparsed_bytes']} unexplained trailing byte(s)"
            )
    unknown_registers = [
        event
        for event in report["events"]
        if str(event.get("register", "")).startswith("UNKNOWN_")
    ]
    if unknown_registers:
        errors.append(f"UG380-unassigned register at byte {unknown_registers[0]['offset']}")
    unknown_commands = [
        item for item in report["commands"] if str(item["command"]).startswith("UNKNOWN_")
    ]
    if unknown_commands:
        errors.append(f"UG380-unassigned CMD value at byte {unknown_commands[0]['data_offset']}")
    if not summary["idcode_matches_xc6slx16"]:
        errors.append("XC6SLX16 IDCODE write is absent or does not match")
    if summary["flr"] is None:
        errors.append("FLR write is absent")
    for required in ("WCFG", "START", "DESYNC"):
        if required not in summary["command_sequence"]:
            errors.append(f"required {required} command is absent")
    trailing = report["unparsed_regions"][1]
    if trailing["length"] != 1 or trailing["hex"] != "20":
        errors.append("trailing bytes are not the established single 0x20 partial NOP")
    if errors:
        raise Spartan6ParseError("known Candidate 001 validation failed: " + "; ".join(errors))
    return report


def render_markdown(report: dict[str, object], framing: dict[str, object] | None = None) -> str:
    summary = report["summary"]
    assert isinstance(summary, dict)
    lines = [
        "# Spartan-6 configuration event report",
        "",
        "> **Safety:** Offline file analysis only. This report is not replay authorization.",
        "",
        "## Source and method",
        "",
        "Packet definitions are from [AMD/Xilinx UG380 v2.11](https://docs.amd.com/v/u/en-US/ug380) only: Tables 5-13,",
        "5-23 through 5-30, 5-33, and 5-50. `AUTO_CRC` placement is marked",
        "INFERRED because UG380 specifies the bitstream element and 32-bit CRC width,",
        "while the repeated placement is established by this stream's packet alignment.",
        "",
        "## Summary",
        "",
        f"- Normalized bytes: {summary['total_normalized_bytes']}",
        f"- Packet-parsed bytes including sync: {summary['total_parsed_bytes_including_sync']}",
        f"- Non-packet bytes: {summary['total_unparsed_bytes']} "
        f"({summary['pre_sync_bytes']} pre-sync, {summary['trailing_partial_bytes']} trailing)",
        f"- Unexplained bytes: {summary['unexplained_unparsed_bytes']}",
        f"- Sync offset: {summary['sync_offset']}",
        f"- Valid Type-1 / Type-2 packets: {summary['valid_type1_packets']} / {summary['valid_type2_packets']}",
        f"- AUTO CRC values: {summary['auto_crc_values']}",
        f"- Total FDRI words: {summary['total_fdri_words']} ({summary['total_fdri_bytes']} bytes)",
        f"- IDCODE: `{summary['idcode']}`; XC6SLX16 masked match: {summary['idcode_matches_xc6slx16']}",
        f"- FLR: {summary['flr']}",
        f"- Final DESYNC packet/data offsets: {summary['final_desync_packet_offset']} / {summary['final_desync_data_offset']}",
        f"- Structurally complete: {summary['structural_complete']}",
        "",
    ]
    if framing is not None:
        lines.extend(
            [
                "## AD2 transport removal ledger",
                "",
                f"Every one of {framing['removed_bytes']} removed bytes is covered by the JSON ledger.",
                "The Markdown view groups contiguous command, length, and trailer fields.",
                "",
                "| Transfer | Raw offset | Bytes | Hex | Class | Reason |",
                "|---:|---:|---:|---|---|---|",
            ]
        )
        for item in framing["removed_byte_ledger"]:
            lines.append(
                f"| {item['transfer']} | {item['raw_offset']} | {item['length']} | "
                f"`{item['hex']}` | {item['classification']} | {item['reason']} |"
            )
        lines.append("")
    lines.extend(
        [
            "## Ordered events",
            "",
            "Type-2 payloads are represented completely by offset, word count, SHA-256,",
            "and first/last words; the large payload is not duplicated in this report.",
            "",
            "| Seq | Offset | Raw header/count words | Type | Op | Register | Words | Data | Meaning |",
            "|---:|---:|---|---|---|---|---:|---|---|",
        ]
    )
    for event in report["events"]:
        raw = " ".join(event.get("raw_words", [])) or event.get("raw_hex", "")
        data = event.get("data", {})
        if "words" in data:
            rendered_data = " ".join(data["words"])
        elif "value_hex" in data:
            rendered_data = str(data["value_hex"])
        elif "sha256" in data:
            rendered_data = f"sha256={data['sha256']}; first={' '.join(data['first_words'])}; last={' '.join(data['last_words'])}"
        else:
            rendered_data = json.dumps(data, sort_keys=True)
        lines.append(
            f"| {event['sequence']} | {event['offset']} | `{raw}` | {event['packet_type']} | "
            f"{event.get('operation') or ''} | {event.get('register') or ''} | "
            f"{event.get('word_count', '')} | `{rendered_data}` | {event['decoded_meaning']} |"
        )
    lines.append("")
    return "\n".join(lines)


def _load_transfer_sizes(metadata_path: Path) -> list[int]:
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    sizes = metadata.get("transfer_sizes")
    if not isinstance(sizes, list) or not all(isinstance(value, int) for value in sizes):
        raise Spartan6ParseError(f"{metadata_path} has no integer transfer_sizes list")
    return sizes


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="raw candidate or already-normalized clock data")
    parser.add_argument("--metadata", type=Path, help="candidate JSON containing transfer_sizes")
    parser.add_argument("--already-normalized", action="store_true")
    parser.add_argument("--reverse-bits-each-byte", action="store_true")
    parser.add_argument("--output-json", required=True, type=Path)
    parser.add_argument("--output-markdown", type=Path)
    args = parser.parse_args()
    if args.already_normalized == (args.metadata is not None):
        parser.error("choose exactly one of --metadata or --already-normalized")

    source = args.input.read_bytes()
    framing = None
    if args.metadata is not None:
        transfers = split_candidate(source, _load_transfer_sizes(args.metadata))
        clock_data, framing = remove_ad2_transport(transfers)
    else:
        clock_data = source
    report = parse_spartan6_config(clock_data, reverse_bits=args.reverse_bits_each_byte)
    if framing is not None:
        report["transport_extraction"] = framing
    write_json(args.output_json, report)
    if args.output_markdown:
        args.output_markdown.parent.mkdir(parents=True, exist_ok=True)
        args.output_markdown.write_text(render_markdown(report, framing), encoding="utf-8")
    print(json.dumps(report["summary"], indent=2, sort_keys=True))
    return 0 if report["summary"]["structural_complete"] else 2


if __name__ == "__main__":
    raise SystemExit(main())

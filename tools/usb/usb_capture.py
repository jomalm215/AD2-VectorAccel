"""Shared deterministic extraction and analysis for USBPcap captures.

This module invokes tshark only on capture files. It contains no live-capture,
USB-write, replay, or physical-device functionality.
"""

from __future__ import annotations

from collections import Counter, defaultdict
import csv
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from difflib import SequenceMatcher
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import statistics
import subprocess
from typing import Iterable, Sequence

DEFAULT_VID = 0x0403
DEFAULT_PID = 0x6014
TRANSFER_TYPES = {0: "isochronous", 1: "interrupt", 2: "control", 3: "bulk"}
TSHARK_FIELDS = (
    "frame.number",
    "frame.time_relative",
    "frame.time_epoch",
    "frame.interface_name",
    "usb.bus_id",
    "usb.device_address",
    "usb.endpoint_address",
    "usb.endpoint_address.direction",
    "usb.transfer_type",
    "usb.data_len",
    "usb.irp_info.direction",
    "usb.irp_id",
    "usb.function",
    "usb.control_stage",
    "usb.bmRequestType",
    "usb.setup.bRequest",
    "usb.setup.wValue",
    "usb.setup.wIndex",
    "usb.setup.wLength",
    "usb.idVendor",
    "usb.idProduct",
    "usb.bDescriptorType",
    "usb.bString",
    "ftdi-ft.bRequest",
    "ftdi-ft.lValue",
    "ftdi-ft.hValue",
    "ftdi-ft.lIndex",
    "ftdi-ft.hIndex",
    "ftdi-ft.wLength",
    "ftdi-ft.if_a_tx_payload",
    "ftdi-ft.if_a_rx_payload",
    "usb.control.Response",
    "usb.getDescriptor.Response",
    "usb.capdata",
)


class CaptureError(RuntimeError):
    """Raised for deterministic capture/tooling failures."""


def discover_tshark(explicit: str | os.PathLike[str] | None = None) -> Path:
    candidates: list[str] = []
    if explicit:
        candidates.append(str(explicit))
    if os.environ.get("TSHARK_PATH"):
        candidates.append(os.environ["TSHARK_PATH"])
    discovered = shutil.which("tshark") or shutil.which("tshark.exe")
    if discovered:
        candidates.append(discovered)
    if os.name == "nt":
        candidates.extend(
            (
                r"C:\Program Files\Wireshark\tshark.exe",
                r"C:\Program Files (x86)\Wireshark\tshark.exe",
            )
        )
    seen: set[str] = set()
    for candidate in candidates:
        normalized = os.path.normcase(os.path.abspath(candidate))
        if normalized in seen:
            continue
        seen.add(normalized)
        path = Path(candidate)
        if path.is_file():
            return path.resolve()
    attempted = ", ".join(candidates) or "PATH and standard installation locations"
    raise CaptureError(f"tshark was not found; checked {attempted}")


def tshark_version(tshark: Path) -> str:
    completed = subprocess.run(
        [str(tshark), "--version"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if completed.returncode != 0:
        raise CaptureError(f"tshark --version failed: {completed.stderr.strip()}")
    return completed.stdout.splitlines()[0].strip()


def _parse_int(value: str) -> int | None:
    value = value.strip()
    if not value:
        return None
    try:
        return int(value, 0)
    except ValueError as exc:
        raise CaptureError(f"unexpected integer field {value!r}") from exc


def _parse_bytes(value: str) -> bytes:
    compact = value.replace(":", "").replace(" ", "").strip()
    if not compact:
        return b""
    try:
        return bytes.fromhex(compact)
    except ValueError as exc:
        raise CaptureError(f"unexpected byte field {value[:80]!r}") from exc


@dataclass(frozen=True, slots=True)
class Packet:
    frame: int
    time_relative: float
    time_epoch: float
    interface_name: str
    bus: int
    device: int
    endpoint: int
    direction: str
    transfer_type: str
    data_len: int
    irp_direction: int | None
    irp_id: str
    function: int | None
    control_stage: int | None
    request_type: int | None
    request: int | None
    value: int | None
    index: int | None
    requested_length: int | None
    vid: int | None
    pid: int | None
    descriptor_type: int | None
    descriptor_string: str
    ftdi_request: int | None
    ftdi_value_low: int | None
    ftdi_value_high: int | None
    ftdi_index_low: int | None
    ftdi_index_high: int | None
    ftdi_length: int | None
    tx_payload: bytes
    rx_payload: bytes
    control_payload: bytes
    descriptor_payload: bytes
    leftover_payload: bytes

    @property
    def application_payload(self) -> bytes:
        """Decoded payload with FTDI per-packet IN status bytes removed."""

        if self.direction == "OUT" and self.tx_payload:
            return self.tx_payload
        if self.direction == "IN" and self.rx_payload:
            return self.rx_payload
        if self.control_payload:
            return self.control_payload
        if self.descriptor_payload:
            return self.descriptor_payload
        return self.leftover_payload

    @property
    def endpoint_hex(self) -> str:
        return f"0x{self.endpoint:02x}"

    @property
    def utc_timestamp(self) -> str:
        return datetime.fromtimestamp(self.time_epoch, timezone.utc).isoformat()

    def logical_signature(self, include_payload: bool = True) -> tuple[object, ...]:
        base: tuple[object, ...] = (
            self.endpoint,
            self.direction,
            self.transfer_type,
            len(self.application_payload),
        )
        if include_payload:
            return base + (hashlib.sha256(self.application_payload).hexdigest(),)
        return base


@dataclass(frozen=True, slots=True)
class Node:
    bus: int
    device: int
    vid: int
    pid: int

    @property
    def key(self) -> tuple[int, int]:
        return self.bus, self.device


@dataclass(frozen=True, slots=True)
class Stream:
    sequence: int
    bus: int
    device: int
    endpoint: int
    direction: str
    transfer_type: str
    first_frame: int
    last_frame: int
    start_time: float
    end_time: float
    payload: bytes
    transfer_sizes: tuple[int, ...]

    @property
    def sha256(self) -> str:
        return hashlib.sha256(self.payload).hexdigest()

    def metadata(self) -> dict[str, object]:
        return {
            "sequence": self.sequence,
            "bus": self.bus,
            "device": self.device,
            "endpoint": f"0x{self.endpoint:02x}",
            "direction": self.direction,
            "transfer_type": self.transfer_type,
            "first_frame": self.first_frame,
            "last_frame": self.last_frame,
            "start_time_relative": self.start_time,
            "end_time_relative": self.end_time,
            "duration_seconds": self.end_time - self.start_time,
            "transfer_count": len(self.transfer_sizes),
            "total_payload_bytes": len(self.payload),
            "transfer_size_distribution": dict(sorted(Counter(self.transfer_sizes).items())),
            "transfer_sizes": list(self.transfer_sizes),
            "first_64_hex": self.payload[:64].hex(),
            "last_64_hex": self.payload[-64:].hex(),
            "sha256": self.sha256,
        }


@dataclass(frozen=True, slots=True)
class Capture:
    path: Path
    sha256: str
    packets: tuple[Packet, ...]
    tshark: Path
    tshark_version: str

    @classmethod
    def load(
        cls,
        path: str | os.PathLike[str],
        *,
        tshark: str | os.PathLike[str] | None = None,
    ) -> "Capture":
        capture_path = Path(path).resolve()
        if not capture_path.is_file():
            raise CaptureError(f"capture does not exist: {capture_path}")
        tshark_path = discover_tshark(tshark)
        command = [str(tshark_path), "-n", "-r", str(capture_path), "-Y", "usb", "-T", "fields"]
        for field in TSHARK_FIELDS:
            command.extend(("-e", field))
        command.extend(("-E", "header=y", "-E", "separator=,", "-E", "quote=d", "-E", "occurrence=f"))
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        if completed.returncode != 0:
            raise CaptureError(
                f"tshark extraction failed for {capture_path.name}: {completed.stderr.strip()}"
            )
        rows = csv.DictReader(completed.stdout.splitlines())
        packets: list[Packet] = []
        for row in rows:
            bus = _parse_int(row["usb.bus_id"])
            device = _parse_int(row["usb.device_address"])
            endpoint = _parse_int(row["usb.endpoint_address"])
            transfer_type = _parse_int(row["usb.transfer_type"])
            direction_value = _parse_int(row["usb.endpoint_address.direction"])
            if bus is None or device is None or endpoint is None or transfer_type is None:
                continue
            packets.append(
                Packet(
                    frame=int(row["frame.number"]),
                    time_relative=float(row["frame.time_relative"]),
                    time_epoch=float(row["frame.time_epoch"]),
                    interface_name=row["frame.interface_name"],
                    bus=bus,
                    device=device,
                    endpoint=endpoint,
                    direction="IN" if direction_value else "OUT",
                    transfer_type=TRANSFER_TYPES.get(transfer_type, f"unknown-{transfer_type}"),
                    data_len=_parse_int(row["usb.data_len"]) or 0,
                    irp_direction=_parse_int(row["usb.irp_info.direction"]),
                    irp_id=row["usb.irp_id"],
                    function=_parse_int(row["usb.function"]),
                    control_stage=_parse_int(row["usb.control_stage"]),
                    request_type=_parse_int(row["usb.bmRequestType"]),
                    request=_parse_int(row["usb.setup.bRequest"]),
                    value=_parse_int(row["usb.setup.wValue"]),
                    index=_parse_int(row["usb.setup.wIndex"]),
                    requested_length=_parse_int(row["usb.setup.wLength"]),
                    vid=_parse_int(row["usb.idVendor"]),
                    pid=_parse_int(row["usb.idProduct"]),
                    descriptor_type=_parse_int(row["usb.bDescriptorType"]),
                    descriptor_string=row["usb.bString"],
                    ftdi_request=_parse_int(row["ftdi-ft.bRequest"]),
                    ftdi_value_low=_parse_int(row["ftdi-ft.lValue"]),
                    ftdi_value_high=_parse_int(row["ftdi-ft.hValue"]),
                    ftdi_index_low=_parse_int(row["ftdi-ft.lIndex"]),
                    ftdi_index_high=_parse_int(row["ftdi-ft.hIndex"]),
                    ftdi_length=_parse_int(row["ftdi-ft.wLength"]),
                    tx_payload=_parse_bytes(row["ftdi-ft.if_a_tx_payload"]),
                    rx_payload=_parse_bytes(row["ftdi-ft.if_a_rx_payload"]),
                    control_payload=_parse_bytes(row["usb.control.Response"]),
                    descriptor_payload=_parse_bytes(row["usb.getDescriptor.Response"]),
                    leftover_payload=_parse_bytes(row["usb.capdata"]),
                )
            )
        digest = hashlib.sha256(capture_path.read_bytes()).hexdigest()
        return cls(capture_path, digest, tuple(packets), tshark_path, tshark_version(tshark_path))

    def matching_nodes(self, vid: int = DEFAULT_VID, pid: int = DEFAULT_PID) -> tuple[Node, ...]:
        nodes = {
            Node(packet.bus, packet.device, vid, pid)
            for packet in self.packets
            if packet.vid == vid and packet.pid == pid
        }
        return tuple(sorted(nodes, key=lambda item: item.key))

    def node_packets(self, node: Node) -> tuple[Packet, ...]:
        return tuple(packet for packet in self.packets if (packet.bus, packet.device) == node.key)


def require_one_node(capture: Capture, vid: int = DEFAULT_VID, pid: int = DEFAULT_PID) -> Node:
    nodes = capture.matching_nodes(vid, pid)
    if len(nodes) != 1:
        rendered = ", ".join(f"{item.bus}.{item.device}" for item in nodes) or "none"
        raise CaptureError(
            f"expected one {vid:04x}:{pid:04x} node in {capture.path.name}, found {rendered}"
        )
    return nodes[0]


def capture_summary(capture: Capture, node: Node) -> dict[str, object]:
    packets = capture.node_packets(node)
    if not packets:
        raise CaptureError(f"no packets for node {node.bus}.{node.device}")
    directions = Counter(packet.direction for packet in packets)
    payload_bytes = Counter()
    transfer_types = Counter(packet.transfer_type for packet in packets)
    submitted_transfer_types = Counter(
        packet.transfer_type for packet in packets if packet.irp_direction == 0
    )
    endpoints = Counter()
    for packet in packets:
        payload_bytes[packet.direction] += packet.data_len
        endpoints[(packet.endpoint_hex, packet.direction, packet.transfer_type)] += 1
    all_packets = capture.packets
    vendor_blob = paired_ftdi_control_response(capture, node, 0x90)
    return {
        "capture": capture.path.name,
        "file_size_bytes": capture.path.stat().st_size,
        "file_sha256": capture.sha256,
        "packet_count_total": len(all_packets),
        "packet_count_ad2_candidate": len(packets),
        "capture_duration_seconds": all_packets[-1].time_relative - all_packets[0].time_relative,
        "interfaces": sorted({packet.interface_name for packet in all_packets}),
        "buses": sorted({packet.bus for packet in all_packets}),
        "device_addresses": sorted({packet.device for packet in all_packets}),
        "candidate_bus": node.bus,
        "candidate_device_address": node.device,
        "candidate_vid": f"0x{node.vid:04x}",
        "candidate_pid": f"0x{node.pid:04x}",
        "ftdi_0x90_response_bytes": len(vendor_blob),
        "ftdi_0x90_response_sha256": hashlib.sha256(vendor_blob).hexdigest(),
        "observed_ascii_strings": printable_ascii_strings(vendor_blob),
        "observed_utf16le_strings": printable_utf16le_strings(vendor_blob),
        "endpoints": [
            {"endpoint": key[0], "direction": key[1], "transfer_type": key[2], "packets": count}
            for key, count in sorted(endpoints.items())
        ],
        "in_packet_count": directions["IN"],
        "out_packet_count": directions["OUT"],
        "in_usb_payload_bytes": payload_bytes["IN"],
        "out_usb_payload_bytes": payload_bytes["OUT"],
        "transfer_type_packet_counts": dict(sorted(transfer_types.items())),
        "submitted_transfer_counts": {
            name: submitted_transfer_types[name]
            for name in ("control", "bulk", "interrupt", "isochronous")
        },
        "largest_individual_usb_payload": max(packet.data_len for packet in packets),
        "first_candidate_frame": packets[0].frame,
        "last_candidate_frame": packets[-1].frame,
        "first_candidate_time_relative": packets[0].time_relative,
        "last_candidate_time_relative": packets[-1].time_relative,
        "first_candidate_timestamp_utc": packets[0].utc_timestamp,
        "last_candidate_timestamp_utc": packets[-1].utc_timestamp,
        "tshark_version": capture.tshark_version,
    }


def paired_ftdi_control_response(capture: Capture, node: Node, request: int) -> bytes:
    """Concatenate responses paired by IRP ID with a decoded FTDI request."""

    pending: set[str] = set()
    responses: list[bytes] = []
    for packet in capture.node_packets(node):
        if packet.ftdi_request == request and packet.irp_id:
            pending.add(packet.irp_id)
        elif packet.irp_id in pending and packet.control_payload:
            responses.append(packet.control_payload)
            pending.remove(packet.irp_id)
    return b"".join(responses)


def printable_ascii_strings(payload: bytes, minimum: int = 4) -> list[str]:
    pattern = rb"[ -~]{" + str(minimum).encode() + rb",}"
    return [match.decode("ascii") for match in re.findall(pattern, payload)]


def printable_utf16le_strings(payload: bytes, minimum: int = 4) -> list[str]:
    decoded = payload.decode("utf-16le", errors="ignore")
    pattern = rf"[ -~]{{{minimum},}}"
    return re.findall(pattern, decoded)


def payload_packets(capture: Capture, node: Node) -> tuple[Packet, ...]:
    return tuple(packet for packet in capture.node_packets(node) if packet.application_payload)


def reconstruct_streams(
    capture: Capture,
    node: Node,
    *,
    max_gap_seconds: float = 0.050,
    direction: str | None = None,
) -> tuple[Stream, ...]:
    selected = [
        packet
        for packet in payload_packets(capture, node)
        if direction is None or packet.direction == direction.upper()
    ]
    groups: list[list[Packet]] = []
    for packet in selected:
        if not groups:
            groups.append([packet])
            continue
        previous = groups[-1][-1]
        same_channel = (
            packet.endpoint == previous.endpoint
            and packet.direction == previous.direction
            and packet.transfer_type == previous.transfer_type
        )
        if same_channel and packet.time_relative - previous.time_relative <= max_gap_seconds:
            groups[-1].append(packet)
        else:
            groups.append([packet])
    streams: list[Stream] = []
    for sequence, group in enumerate(groups, 1):
        payloads = tuple(packet.application_payload for packet in group)
        streams.append(
            Stream(
                sequence=sequence,
                bus=node.bus,
                device=node.device,
                endpoint=group[0].endpoint,
                direction=group[0].direction,
                transfer_type=group[0].transfer_type,
                first_frame=group[0].frame,
                last_frame=group[-1].frame,
                start_time=group[0].time_relative,
                end_time=group[-1].time_relative,
                payload=b"".join(payloads),
                transfer_sizes=tuple(len(payload) for payload in payloads),
            )
        )
    return tuple(streams)


def compare_payload_operations(capture_a: Capture, node_a: Node, capture_b: Capture, node_b: Node) -> dict[str, object]:
    operations_a = payload_packets(capture_a, node_a)
    operations_b = payload_packets(capture_b, node_b)
    structural_a = [packet.logical_signature(include_payload=False) for packet in operations_a]
    structural_b = [packet.logical_signature(include_payload=False) for packet in operations_b]
    matcher = SequenceMatcher(None, structural_a, structural_b, autojunk=False)
    aligned = []
    exact_count = 0
    exact_bytes = 0
    changed_count = 0
    changed_bytes = 0
    timing_deltas: list[float] = []
    for block in matcher.get_matching_blocks():
        for offset in range(block.size):
            left = operations_a[block.a + offset]
            right = operations_b[block.b + offset]
            payload_left = left.application_payload
            payload_right = right.application_payload
            byte_differences = sum(a != b for a, b in zip(payload_left, payload_right, strict=True))
            exact = byte_differences == 0
            if exact:
                exact_count += 1
                exact_bytes += len(payload_left)
            else:
                changed_count += 1
                changed_bytes += byte_differences
            timing_deltas.append(right.time_relative - left.time_relative)
            aligned.append(
                {
                    "frame_a": left.frame,
                    "frame_b": right.frame,
                    "endpoint": left.endpoint_hex,
                    "direction": left.direction,
                    "payload_length": len(payload_left),
                    "exact_payload": exact,
                    "differing_bytes": byte_differences,
                    "sha256_a": hashlib.sha256(payload_left).hexdigest(),
                    "sha256_b": hashlib.sha256(payload_right).hexdigest(),
                    "relative_time_a": left.time_relative,
                    "relative_time_b": right.time_relative,
                }
            )
    opcodes = [
        {"tag": tag, "a_start": a1, "a_end": a2, "b_start": b1, "b_end": b2}
        for tag, a1, a2, b1, b2 in matcher.get_opcodes()
    ]
    return {
        "capture_a": capture_a.path.name,
        "capture_b": capture_b.path.name,
        "capture_sha256_a": capture_a.sha256,
        "capture_sha256_b": capture_b.sha256,
        "operation_count_a": len(operations_a),
        "operation_count_b": len(operations_b),
        "structural_sequence_similarity": matcher.ratio(),
        "aligned_operation_count": len(aligned),
        "exact_payload_operation_count": exact_count,
        "exact_payload_bytes": exact_bytes,
        "changed_payload_operation_count": changed_count,
        "changed_payload_bytes": changed_bytes,
        "timing_delta_seconds": {
            "minimum": min(timing_deltas) if timing_deltas else None,
            "median": statistics.median(timing_deltas) if timing_deltas else None,
            "maximum": max(timing_deltas) if timing_deltas else None,
        },
        "alignment_opcodes": opcodes,
        "aligned_operations": aligned,
    }


def shannon_entropy(payload: bytes) -> float:
    if not payload:
        return 0.0
    counts = Counter(payload)
    length = len(payload)
    return -sum((count / length) * math.log2(count / length) for count in counts.values())


def reverse_bits_each_byte(payload: bytes) -> bytes:
    return bytes(int(f"{value:08b}"[::-1], 2) for value in payload)


def xilinx_heuristics(payload: bytes) -> dict[str, object]:
    sync = bytes.fromhex("aa995566")
    transforms = {
        "raw": payload,
        "byte_reversed_stream": payload[::-1],
        "bit_reversed_each_byte": reverse_bits_each_byte(payload),
    }
    sync_hits = {
        name: [index for index in range(len(data)) if data.startswith(sync, index)]
        for name, data in transforms.items()
    }
    sync_context = {}
    for name, data in transforms.items():
        if sync_hits[name]:
            offset = sync_hits[name][0]
            sync_context[name] = data[offset : offset + 68].hex()
    ascii_xilinx = payload.lower().find(b"xilinx")
    return {
        "length_bytes": len(payload),
        "sha256": hashlib.sha256(payload).hexdigest(),
        "shannon_entropy_bits_per_byte": shannon_entropy(payload),
        "unique_byte_values": len(set(payload)),
        "longest_ff_run": _longest_run(payload, 0xFF),
        "longest_00_run": _longest_run(payload, 0x00),
        "aa995566_offsets_by_transform": sync_hits,
        "first_sync_and_following_64_hex_by_transform": sync_context,
        "sha256_by_transform": {
            name: hashlib.sha256(data).hexdigest() for name, data in transforms.items()
        },
        "ascii_xilinx_offset": ascii_xilinx if ascii_xilinx >= 0 else None,
        "classification": {
            "observation": "Heuristics inspect framing markers, entropy, and simple byte transforms.",
            "hypothesis": "A long deterministic OUT stream could carry configuration-like data.",
            "evidence_limit": "No marker, size, or entropy result alone proves FPGA configuration.",
        },
    }


def _longest_run(payload: bytes, value: int) -> int:
    longest = current = 0
    for byte in payload:
        if byte == value:
            current += 1
            longest = max(longest, current)
        else:
            current = 0
    return longest


def write_json(path: str | os.PathLike[str], value: object) -> None:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def packet_to_json(packet: Packet) -> dict[str, object]:
    result = asdict(packet)
    for key in ("tx_payload", "rx_payload", "control_payload", "descriptor_payload", "leftover_payload"):
        result[key] = result[key].hex()
    result["application_payload"] = packet.application_payload.hex()
    result["application_payload_sha256"] = hashlib.sha256(packet.application_payload).hexdigest()
    return result

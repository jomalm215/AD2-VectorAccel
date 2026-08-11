from __future__ import annotations

import hashlib
from pathlib import Path
import sys
import unittest

USB_TOOL_DIR = Path(__file__).resolve().parents[1]
PROJECT_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(USB_TOOL_DIR))

from usb_capture import (  # noqa: E402
    Capture,
    capture_summary,
    compare_payload_operations,
    paired_ftdi_control_response,
    payload_packets,
    reconstruct_streams,
    require_one_node,
)


class RecordedCaptureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        baseline = PROJECT_ROOT / "usb-captures" / "baseline"
        cls.enumeration = Capture.load(baseline / "01_enumeration_only.pcapng")
        cls.open_first = Capture.load(baseline / "02_waveforms_device_open.pcapng")
        cls.open_repeat = Capture.load(baseline / "03_waveforms_device_open_repeat.pcapng")
        cls.node_enumeration = require_one_node(cls.enumeration)
        cls.node_first = require_one_node(cls.open_first)
        cls.node_repeat = require_one_node(cls.open_repeat)

    def test_capture_files_open_and_hash_stably(self):
        self.assertEqual(
            self.enumeration.sha256,
            "01d64ceadf19d8c5b4f210d476c2cba6e59144137330d9662ebbd1ccce68fcbf",
        )
        self.assertEqual(
            self.open_first.sha256,
            "9b749bbf13d578270529687ebf3d83bade8ed11fed29e5622cc50ef9a8987cf4",
        )
        self.assertEqual(
            self.open_repeat.sha256,
            "1832749d2a65e6c68b970faf9e750003cdf39aa50b5e4b44778847f649f46da5",
        )

    def test_expected_metadata_is_extracted(self):
        expected = (
            (self.enumeration, self.node_enumeration, 280, 262),
            (self.open_first, self.node_first, 12276, 12258),
            (self.open_repeat, self.node_repeat, 9552, 9534),
        )
        for capture, node, total, candidate in expected:
            with self.subTest(capture=capture.path.name):
                summary = capture_summary(capture, node)
                self.assertEqual(summary["packet_count_total"], total)
                self.assertEqual(summary["packet_count_ad2_candidate"], candidate)
                self.assertEqual((node.vid, node.pid), (0x0403, 0x6014))

    def test_embedded_identity_evidence_is_present(self):
        blob = paired_ftdi_control_response(self.enumeration, self.node_enumeration, 0x90)
        self.assertIn(b"Analog Discovery 2", blob)
        self.assertIn("Digilent", blob.decode("utf-16le", errors="ignore"))

    def test_endpoint_direction_grouping(self):
        summary = capture_summary(self.open_first, self.node_first)
        endpoint_keys = {
            (item["endpoint"], item["direction"], item["transfer_type"])
            for item in summary["endpoints"]
        }
        self.assertIn(("0x02", "OUT", "bulk"), endpoint_keys)
        self.assertIn(("0x81", "IN", "bulk"), endpoint_keys)
        self.assertIn(("0x80", "IN", "control"), endpoint_keys)

    def test_transfer_reconstruction_is_deterministic(self):
        first = reconstruct_streams(
            self.open_first, self.node_first, direction="OUT", max_gap_seconds=0.050
        )
        second = reconstruct_streams(
            self.open_first, self.node_first, direction="OUT", max_gap_seconds=0.050
        )
        self.assertEqual(first, second)
        self.assertEqual(first[1].sha256, "5cdb76d00a92d8a99fe43756f83305b4da82a1082ea039555eb0eb84ae082f44")

    def test_open_capture_comparison_is_reproducible(self):
        first = compare_payload_operations(
            self.open_first, self.node_first, self.open_repeat, self.node_repeat
        )
        second = compare_payload_operations(
            self.open_first, self.node_first, self.open_repeat, self.node_repeat
        )
        self.assertEqual(first, second)
        self.assertEqual(first["exact_payload_operation_count"], 463)
        self.assertEqual(first["changed_payload_operation_count"], 12)

    def test_large_candidate_hash_is_stable_and_not_repeated(self):
        large = [
            packet.application_payload
            for packet in payload_packets(self.open_first, self.node_first)
            if packet.direction == "OUT" and len(packet.application_payload) >= 4096
        ]
        candidate = b"".join(large)
        repeat_out = b"".join(
            packet.application_payload
            for packet in payload_packets(self.open_repeat, self.node_repeat)
            if packet.direction == "OUT"
        )
        self.assertEqual(len(large), 57)
        self.assertEqual(len(candidate), 463373)
        self.assertEqual(
            hashlib.sha256(candidate).hexdigest(),
            "dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426",
        )
        self.assertNotIn(candidate, repeat_out)


if __name__ == "__main__":
    unittest.main()


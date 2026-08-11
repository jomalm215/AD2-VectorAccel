"""Regression tests for the documented MPSSE transport extraction."""

from __future__ import annotations

import hashlib
from pathlib import Path
import sys
import unittest


TOOLS = Path(__file__).resolve().parents[1]
ROOT = Path(__file__).resolve().parents[3]
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from analyze_transport_frames import build_report


KNOWN_RAW_HASH = "dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426"


class TransportAnalysisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.report = build_report(ROOT)

    def test_all_three_normalized_streams_identical(self) -> None:
        self.assertTrue(self.report["all_normalized_streams_identical"])

    def test_known_raw_hashes(self) -> None:
        for name in ("original", "cold_a", "cold_b"):
            with self.subTest(name=name):
                self.assertEqual(self.report["analyses"][name]["raw_candidate_sha256"], KNOWN_RAW_HASH)

    def test_transfer_and_byte_accounting(self) -> None:
        self.assertEqual(len(self.report["frame_rows"]), 57)
        self.assertEqual(sum(row["payload_length"] for row in self.report["frame_rows"]), 463373)
        self.assertEqual(sum(row["configuration_bytes"] for row in self.report["frame_rows"]), 463085)
        self.assertEqual(len(self.report["removal_ledger"]), 288)
        self.assertEqual(self.report["ledger_role_counts"]["MPSSE_COMMAND"], 172)

    def test_frame_shapes(self) -> None:
        for row in self.report["frame_rows"][:-1]:
            self.assertEqual(row["payload_length"], 8197)
            self.assertEqual(row["prefix_hex"], "19 ff 1f")
            self.assertEqual(row["suffix_hex"], "81 87")
            self.assertEqual(row["configuration_bytes"], 8192)
        final = self.report["frame_rows"][-1]
        self.assertEqual(final["payload_length"], 4341)
        self.assertEqual(final["prefix_hex"], "19 ec 10")
        self.assertEqual(final["suffix_hex"], "1b 06 00 81 87")
        self.assertEqual(final["configuration_bytes"], 4333)

    def test_exact_boundaries(self) -> None:
        boundaries = self.report["boundaries"]
        self.assertEqual(boundaries["sync_normalized"], [16, 20])
        self.assertEqual(boundaries["sync_raw"], [19, 23])
        self.assertEqual(boundaries["final_desync_packet_raw_offset"], 463337)
        self.assertEqual(boundaries["trailing_partial_nop_raw_offset"], 463367)
        self.assertEqual(boundaries["final_mpsse_suffix_raw"], [463368, 463373])

    def test_timing_not_claimed_exactly_deterministic(self) -> None:
        assessment = self.report["timing_assessment"]
        self.assertTrue(assessment["payload_byte_deterministic"])
        self.assertFalse(assessment["gap_sequence_exactly_deterministic"])


if __name__ == "__main__":
    unittest.main()

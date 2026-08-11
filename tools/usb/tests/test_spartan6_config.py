from __future__ import annotations

from pathlib import Path
import sys
import unittest

USB_TOOL_DIR = Path(__file__).resolve().parents[1]
PROJECT_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(USB_TOOL_DIR))

from cold_warm_cold_analysis import (  # noqa: E402
    KNOWN_CANDIDATE_SHA256,
    build_report,
)


class ColdWarmColdRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report, cls.parsed = build_report(PROJECT_ROOT)
        cls.observations = cls.report["capture_observations"]
        cls.summary = cls.parsed["summary"]

    def test_cold_a_candidate_hash_matches_known_value(self):
        self.assertEqual(
            self.observations["cold_a"]["candidate_sha256"], KNOWN_CANDIDATE_SHA256
        )

    def test_cold_b_candidate_hash_matches_known_value(self):
        self.assertEqual(
            self.observations["cold_b"]["candidate_sha256"], KNOWN_CANDIDATE_SHA256
        )

    def test_cold_transfer_shape_and_endpoint_match(self):
        for label in ("cold_a", "cold_b"):
            with self.subTest(capture=label):
                item = self.observations[label]
                self.assertEqual(item["candidate_transfer_count"], 57)
                self.assertEqual(
                    item["candidate_transfer_size_distribution"], {"4341": 1, "8197": 56}
                )
                self.assertEqual(item["candidate_bytes"], 463373)
                self.assertEqual(item["candidate_endpoint"], "0x02")

    def test_all_cold_raw_and_normalized_streams_are_equal(self):
        comparison = self.report["candidate_comparison"]
        self.assertTrue(comparison["all_three_raw_candidates_byte_identical"])
        self.assertTrue(comparison["all_three_transport_normalized_streams_byte_identical"])

    def test_warm_capture_contains_no_candidate(self):
        comparison = self.report["candidate_comparison"]
        self.assertFalse(self.observations["warm"]["candidate_present"])
        self.assertEqual(comparison["warm_large_out_transfer_count"], 0)
        self.assertEqual(comparison["warm_8197_byte_out_transfer_count"], 0)
        self.assertFalse(comparison["known_candidate_found_in_warm_all_out_stream"])

    def test_sync_is_found_at_expected_offset(self):
        self.assertEqual(self.summary["sync_offset"], 16)

    def test_idcode_matches_xc6slx16_mask(self):
        self.assertEqual(self.summary["idcode"], "0x04002093")
        self.assertTrue(self.summary["idcode_matches_xc6slx16"])

    def test_wcfg_is_found(self):
        self.assertTrue(self.summary["wcfg_found"])

    def test_start_is_found(self):
        self.assertTrue(self.summary["start_found"])

    def test_desync_is_found(self):
        self.assertTrue(self.summary["desync_found"])
        self.assertEqual(self.summary["final_desync_packet_offset"], 463054)

    def test_parser_reaches_accounted_end_without_structural_failure(self):
        self.assertEqual(self.summary["structural_failure_count"], 0)
        self.assertEqual(self.summary["unexplained_unparsed_bytes"], 0)
        self.assertEqual(self.summary["trailing_partial_bytes"], 1)
        self.assertEqual(self.summary["parsed_through_offset"], 463084)
        self.assertTrue(self.summary["structural_complete"])

    def test_complete_packet_and_fdri_counts_are_stable(self):
        self.assertEqual(self.summary["valid_type1_packets"], 437)
        self.assertEqual(self.summary["valid_type2_packets"], 72)
        self.assertEqual(self.summary["auto_crc_values"], 72)
        self.assertEqual(self.summary["total_fdri_words"], 229938)


if __name__ == "__main__":
    unittest.main()

"""Small synthetic UG380/MPSSE fixtures suitable for public CI.

These byte strings are test-only packet constructions. They contain no bytes
from the captured manufacturer configuration image and cannot configure the
target design.
"""

from __future__ import annotations

from pathlib import Path
import sys
import unittest


TOOLS = Path(__file__).resolve().parents[1]
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from parse_spartan6_config import (  # noqa: E402
    Spartan6ParseError,
    parse_spartan6_config,
    remove_ad2_transport,
)
from spartan6_decoder_reference import (  # noqa: E402
    ReferenceDecodeError,
    decode_reference,
)
from usb_capture import reverse_bits_each_byte  # noqa: E402


def _type1(register: int, *words: int) -> bytes:
    header = 0x3000 | (register << 5) | len(words)
    return header.to_bytes(2, "big") + b"".join(word.to_bytes(2, "big") for word in words)


def _synthetic_stream() -> bytes:
    # One-word FDRI followed by a synthetic 32-bit AUTO CRC value.
    type2_fdri = b"\x50\x60\x00\x00\x00\x01\xbe\xef\x12\x34\x56\x78"
    return b"".join(
        (
            bytes.fromhex("aa995566"),
            _type1(0x05, 0x0007),  # RCRC
            _type1(0x0D, 0x0430),  # FLR
            _type1(0x0E, 0x0400, 0x2093),  # XC6SLX16 IDCODE
            _type1(0x05, 0x0001),  # WCFG
            type2_fdri,
            _type1(0x05, 0x0005),  # START
            _type1(0x05, 0x000D),  # DESYNC
        )
    )


class SyntheticParserTests(unittest.TestCase):
    def test_independent_decoders_agree_on_synthetic_stream(self) -> None:
        data = _synthetic_stream()
        primary = parse_spartan6_config(data)["summary"]
        reference = decode_reference(data, known_candidate_profile=False)
        self.assertTrue(primary["structural_complete"])
        self.assertEqual(primary["valid_type1_packets"], reference["type1_packets"])
        self.assertEqual(primary["valid_type2_packets"], reference["type2_packets"])
        self.assertEqual(primary["total_fdri_words"], reference["fdri_words"])
        self.assertEqual(primary["idcode"], reference["idcode"])
        self.assertEqual(primary["flr"], reference["flr"])
        self.assertEqual(primary["command_sequence"], reference["command_sequence"])

    def test_synthetic_stream_recovers_required_landmarks(self) -> None:
        summary = parse_spartan6_config(_synthetic_stream())["summary"]
        self.assertEqual(summary["sync_offset"], 0)
        self.assertEqual(summary["idcode"], "0x04002093")
        self.assertTrue(summary["idcode_matches_xc6slx16"])
        self.assertEqual(summary["total_fdri_words"], 1)
        self.assertTrue(summary["wcfg_found"])
        self.assertTrue(summary["start_found"])
        self.assertTrue(summary["desync_found"])

    def test_corrupt_sync_is_rejected(self) -> None:
        corrupted = b"\xab" + _synthetic_stream()[1:]
        with self.assertRaises(Spartan6ParseError):
            parse_spartan6_config(corrupted)
        with self.assertRaises(ReferenceDecodeError):
            decode_reference(corrupted, known_candidate_profile=False)

    def test_bit_reversal_is_an_involution(self) -> None:
        value = bytes(range(256))
        self.assertEqual(reverse_bits_each_byte(reverse_bits_each_byte(value)), value)

    def test_synthetic_mpsse_byte_envelope_accounting(self) -> None:
        payload = b"test"
        transfer = b"\x19\x03\x00" + payload + b"\x81\x87"
        normalized, evidence = remove_ad2_transport([transfer])
        self.assertEqual(normalized, payload)
        self.assertEqual(evidence["raw_bytes"], 9)
        self.assertEqual(evidence["normalized_bytes"], 4)
        self.assertEqual(evidence["removed_bytes"], 5)


if __name__ == "__main__":
    unittest.main()

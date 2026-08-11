"""In-memory malformed-input regression tests for both UG380 decoders."""

from __future__ import annotations

from pathlib import Path
import sys
import unittest


TOOLS = Path(__file__).resolve().parents[1]
ROOT = Path(__file__).resolve().parents[3]
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from parse_spartan6_config import Spartan6ParseError, validate_known_candidate
from spartan6_decoder_reference import ReferenceDecodeError, decode_reference


FIXTURE = ROOT / "reports" / "usb" / "candidates" / "candidate_001_clock_data_bit_reversed.bin"


class MalformedSpartan6Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.valid = FIXTURE.read_bytes()
        validate_known_candidate(cls.valid)
        decode_reference(cls.valid)

    def assert_both_reject_deterministically(self, mutated: bytes) -> None:
        messages: list[tuple[str, str]] = []
        for decoder, error in (
            (validate_known_candidate, Spartan6ParseError),
            (decode_reference, ReferenceDecodeError),
        ):
            with self.assertRaises(error) as first:
                decoder(mutated)
            with self.assertRaises(error) as second:
                decoder(mutated)
            self.assertEqual(str(first.exception), str(second.exception))
            self.assertTrue(str(first.exception).strip())
            messages.append((error.__name__, str(first.exception)))
        self.assertNotEqual(messages[0][1], "")

    def test_truncated_preamble(self) -> None:
        self.assert_both_reject_deterministically(self.valid[1:])

    def test_missing_sync(self) -> None:
        self.assert_both_reject_deterministically(self.valid[:16] + self.valid[20:])

    def test_corrupt_sync(self) -> None:
        mutated = bytearray(self.valid)
        mutated[16] ^= 0x01
        self.assert_both_reject_deterministically(bytes(mutated))

    def test_truncated_type1_header(self) -> None:
        self.assert_both_reject_deterministically(self.valid[:21])

    def test_truncated_type2_count(self) -> None:
        # The first Type-2 header begins at normalized offset 162.
        self.assert_both_reject_deterministically(self.valid[:165])

    def test_invalid_register_address(self) -> None:
        # FLR Type-1 header at offset 26; replace register 0x0d with unused 0x11.
        mutated = bytearray(self.valid)
        header = int.from_bytes(mutated[26:28], "big")
        header = (header & ~0x07E0) | (0x11 << 5)
        mutated[26:28] = header.to_bytes(2, "big")
        self.assert_both_reject_deterministically(bytes(mutated))

    def test_truncated_fdri_payload(self) -> None:
        # Preserve the first Type-2 count but provide only a fraction of its payload.
        self.assert_both_reject_deterministically(self.valid[:200])

    def test_corrupt_command(self) -> None:
        # START command data is at offset 463038.
        mutated = bytearray(self.valid)
        mutated[463038:463040] = b"\x00\x06"
        self.assert_both_reject_deterministically(bytes(mutated))

    def test_missing_start(self) -> None:
        self.assert_both_reject_deterministically(self.valid[:463036] + self.valid[463040:])

    def test_missing_desync(self) -> None:
        self.assert_both_reject_deterministically(self.valid[:463054] + self.valid[463058:])

    def test_extra_trailing_bytes(self) -> None:
        self.assert_both_reject_deterministically(self.valid + b"\xde\xad")


if __name__ == "__main__":
    unittest.main()

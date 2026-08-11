# Spartan-6 parser malformed-input robustness

> **Safety:** Every mutation is created in memory during a unit test. No
> malformed candidate is saved, transmitted, replayed, or presented as a
> hardware-usable artifact.

Both `parse_spartan6_config.validate_known_candidate` and the independently
implemented `spartan6_decoder_reference.decode_reference` reject each case
with a non-empty, deterministic exception message.

| In-memory mutation | Primary | Reference | Expected result |
|---|---|---|---|
| Truncated preamble | PASS | PASS | rejected |
| Missing sync | PASS | PASS | rejected |
| Corrupt sync | PASS | PASS | rejected |
| Truncated Type-1 header | PASS | PASS | rejected |
| Truncated Type-2 count | PASS | PASS | rejected |
| UG380-unassigned register address | PASS | PASS | rejected |
| Truncated FDRI payload | PASS | PASS | rejected |
| Corrupt/unknown command | PASS | PASS | rejected |
| Missing START | PASS | PASS | rejected |
| Missing DESYNC | PASS | PASS | rejected |
| Extra trailing bytes | PASS | PASS | rejected |

Exact command:

```powershell
python -m unittest discover -s tools\usb\tests -p "test_*.py" -v
```

Result on 2026-08-11: **36 tests, OK** in 10.586 seconds. The suite includes
the eleven malformed cases plus capture, hash, equality, framing, boundary,
timing-classification, and primary-parser regressions.

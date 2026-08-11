# M4.5/M5 verification record — 2026-08-11 UTC

## Scope

Offline capture analysis, parser cross-validation, malformed-input tests,
documentation, paper, host mocks, RTL reference tests, retained M2 HDL evidence,
lint, and CPU benchmark. No live `device-info` or `status` task was run because
those enumerate/contact the physical AD2 and were outside this milestone's
safety boundary.

## Exact final test results

| Command | Result |
|---|---|
| `.\tasks.cmd test-host` | PASS — 14 tests, 0.030 s, OK |
| `.\tasks.cmd test-rtl` | Python/reference PASS — 8 tests, 0.042 s, OK; local HDL rerun skipped because `iverilog`/`vvp` are not installed |
| Retained external M2 Icarus transcript | PASS — 1,009 completed cases, including 1,000 randomized, plus reset, busy/start, and consecutive checks |
| `.\tasks.cmd test-usb` | PASS — 36 tests, 10.711 s, OK |
| `.\tasks.cmd analyze-usb` | PASS — cold/warm/cold checks true; parser cross-validation PASS; 57 frames; 288 ledger rows; normalized streams identical |
| `.\tasks.cmd lint` | PASS — Python compile and safety scan; `ruff` not installed and explicitly skipped |
| `.\tasks.cmd benchmark` | PASS — 100,000 CPU baseline iterations; checksum 14,921,370; 506,423.219 dot products/s in that run |

An earlier direct `python -m unittest discover -s host\python\tests -v` attempt
failed with two import errors because `host/python` was not on `PYTHONPATH`.
The supported task runner sets that path; its subsequent 14/14 run passed. This
was an invocation/environment error, not a test failure in host behavior.

## Offline decoder results

- Cross-validation: PASS.
- Sync: normalized offset 16.
- Type-1 / Type-2: 437 / 72.
- IDCODE: `0x04002093`; masked XC6SLX16 match: yes.
- FLR: 1072 (`0x0430`).
- FAR write packets: 165.
- FDRI words: 229,938.
- Commands include WCFG, START, and DESYNC.
- Final DESYNC packet offset: 463054.
- Parsed-through offset: 463084.
- Accounted non-packet bytes: 17; unexplained bytes: 0.
- Eleven malformed in-memory variants: rejected deterministically by both
  decoders.

## Unresolved issues

- Complete AD2/WaveForms session semantics, response/GPIO meanings,
  configuration-pin ownership, prerequisites, error recovery, and replay safety
  remain unknown.
- The final byte-clock byte plus final MPSSE bit command provides only 15
  NOP-like bits, so the terminal structure is intentionally reported as partial.
- Cold payload content is deterministic across supplied captures; timing is
  similar but not exact and is not a proven clock requirement.
- M2's retained external transcript is actual HDL evidence but is not
  cryptographically bound to the exact checked-in source files.
- `ruff` and a local HDL simulator are not installed.

## Safety conclusion

No physical device communication, replay, USB injection, FPGA programming,
EEPROM/calibration modification, or WaveForms file modification occurred.

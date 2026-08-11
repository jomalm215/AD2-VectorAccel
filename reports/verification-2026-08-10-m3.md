# M3 verification report — 2026-08-10 local / 2026-08-11 UTC

> **Historical snapshot:** This predates receipt and review of the retained M2
> Icarus transcript. Current M2 status is recorded in
> `reports/rtl/m2_audit.md`; the earlier local-tool limitation remains here as
> provenance.

## Environment

- Windows 11 `10.0.26200`
- Python 3.14.6
- TShark/Capinfos 4.6.7
- No project-local Git metadata
- No Icarus Verilog, Verilator, or other probed HDL simulator

## Exact commands and results

| Command | Result |
|---|---|
| `tasks.cmd analyze-usb` | PASS, exit 0, 13.8 s; regenerated all current offline outputs |
| `tasks.cmd test-usb` | PASS, 7/7 tests in 3.290 s |
| `tasks.cmd test-host` | PASS, 14/14 tests in 0.046 s |
| `tasks.cmd test-rtl` | Python reference PASS, 8/8 tests in 0.061 s; HDL SKIPPED |
| `tasks.cmd lint` | PASS; compile and safety scan passed, ruff unavailable/skipped |
| Seven `tools/usb/*.py --help` invocations | PASS |
| `tasks.cmd benchmark` | PASS; 100,000 self-checked CPU operations |

## USB capture results

| Capture | Packets | Duration (s) | Candidate node | IN packets/bytes | OUT packets/bytes | Control/bulk submissions |
|---|---:|---:|---|---:|---:|---:|
| 01 enumeration | 280 | 5.680992 | bus 1, addr 4 | 260 / 1,346 | 2 / 8 | 131 / 0 |
| 02 first open | 12,276 | 17.503280 | bus 1, addr 4 | 11,106 / 13,815 | 1,152 / 470,098 | 206 / 5,916 |
| 03 repeat open | 9,552 | 14.669447 | bus 1, addr 4 | 8,912 / 10,957 | 622 / 3,271 | 196 / 4,569 |

All captures report VID:PID `0403:6014`; paired vendor responses contain
`Analog Discovery 2`, `Digilent`, and `Digilent USB Device`. Observed bulk
endpoints are `0x02` OUT and `0x81` IN. No interrupt or isochronous transfer
submission occurs.

## Differential/candidate result

Capture 02/03 logical alignment found 475 structurally aligned decoded payload
operations: 463 exact payloads (3,579 bytes) and 12 same-size changed payloads
(61 differing bytes). Capture 02 includes a 352-operation session-only region.

Candidate 001 is capture 02 frames 935–1159: 57 `0x02` OUT transfers totaling
463,373 bytes, SHA-256
`dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426`.
It is absent from capture 01 and capture 03. Removing observed length framing
yields 463,085 bytes; per-byte bit reversal exposes `AA 99 55 66` at offset 16.

Classification: configuration-like hypothesis, medium confidence. This is not
proof of an FPGA bitstream or target identity.

## RTL status

M2 sign/product extension and handshake behavior were audited and the benches
were strengthened to 1,000 randomized vectors. Because no HDL simulator was
available, M2 remains **NOT PASSED**.

## Safety conclusion

No live USB operation, replay, undocumented write, device open, EEPROM change,
calibration change, or FPGA programming occurred during M3 analysis.

**SAFE TO CONTINUE PASSIVE ANALYSIS: YES**

**SAFE TO ATTEMPT CUSTOM FPGA PROGRAMMING: NO**

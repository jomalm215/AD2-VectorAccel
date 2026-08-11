# Engineering log

## M3 USB capture environment

Host OS: Windows
Capture tool: Wireshark + USBPcap
Operator note for AD2 root hub: USBPcap3
Device serial: recorded separately

### 2026-08-10 local / 2026-08-11 UTC — offline analysis

- Audited three capture files before analysis; their SHA-256 values are locked
  in `reports/usb/capture_summary.md`.
- Found TShark/Capinfos 4.6.7 in the standard Wireshark installation directory;
  neither was on `PATH`.
- Observed that all PCAPNG files identify their capture interface as
  `\\.\USBPcap1` and bus 1, which conflicts with the earlier USBPcap3 operator
  note. Cause unknown.
- Isolated bus 1/device 4 from descriptor VID:PID `0403:6014` and embedded
  recorded strings `Analog Discovery 2`, `Digilent`, and `Digilent USB Device`.
- Generated capture summary CSV/Markdown, time-phase JSON, operation-aligned
  diff JSON/Markdown, reconstructed streams, and candidate binaries entirely
  offline.
- Observed capture 02 has 470,098 OUT USB bytes versus 3,271 in capture 03.
- Reconstructed candidate 001: 57 OUT transfers, 463,373 bytes, SHA-256
  `dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426`.
- Removing validated per-transfer length framing yields 463,085 bytes. A
  per-byte bit reversal exposes `AA 99 55 66` at offset 16.
- Candidate 001 is absent from capture 01 and capture 03. Classification:
  configuration-like hypothesis, medium confidence, not proof.
- Offline USB tooling tests: 7/7 PASS in 2.494 seconds on the first complete run.
- No USB transfer was sent and no hardware state was changed.

### M2 parallel audit

- Made 8→16 operand and 16→20 product sign extension explicit.
- Raised the M2 SystemVerilog bench to six directed cases and 1,000 randomized
  vectors; added continuous busy, reset, start-while-busy, consecutive-request,
  exact-latency, and one-cycle-valid checks.
- Python reference tests: 8/8 PASS. No HDL simulator was installed, so M2
  remains NOT PASSED.

## M4 cold/warm/cold analysis

### 2026-08-10 local / 2026-08-11 UTC — offline configuration identification

- Read captures 02, 04, 05, and 06 through tshark 4.6.7 without contacting the
  AD2. All source PCAPNG hashes are retained in the generated JSON report.
- OBSERVED cold A and cold B each contain 56×8197-byte plus 1×4341-byte bulk
  OUT transfers on endpoint `0x02`; their 463373-byte candidates exactly equal
  original Candidate 001 byte-for-byte and share SHA-256
  `dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426`.
- OBSERVED the warm reopen has no large OUT candidate, no 8197-byte OUT
  transfer, and no Candidate 001 occurrence in its concatenated OUT stream.
- Added a removal ledger covering all 288 removed transport bytes. All three
  463085-byte normalized streams are byte-identical.
- Implemented a parser based only on AMD/Xilinx UG380 v2.11. OBSERVED results:
  sync offset 16; 437 Type-1 packets; 72 Type-2 packets; 229938 FDRI words;
  IDCODE `0x04002093`; FLR 1072; WCFG, START, and DESYNC present; final DESYNC
  packet offset 463054.
- INFERRED 72 post-FDRI 32-bit values are AUTO CRC words. This is the only
  tested placement rule that maintains UG380 packet alignment through DESYNC.
- Accounted explicitly for 16 pre-sync `ff` bytes and a final `20` byte,
  inferred as a partial trailing NOP. Structural failures and unexplained bytes:
  zero.
- Generated `cold_warm_cold_analysis.{md,json}` and the complete ordered
  `spartan6_config_events.{md,json}` reports.
- Offline USB tooling tests: 19/19 PASS in 6.042 seconds for the first complete
  M4 regression run.
- INFERRED conclusion: Candidate 001 is Spartan-6 configuration traffic, HIGH
  confidence. UNKNOWN: replay readiness; answer remains NO. Custom programming
  remains prohibited.

## M4.5 transport and independent-decoder hardening

### 2026-08-11 UTC — offline only

- Checked the 57 candidate records against FTDI AN_108. OBSERVED transfers
  1-56 are `19 ff 1f` + 8,192 bytes + `81 87`; transfer 57 is
  `19 ec 10` + 4,333 bytes + `1b 06 00 81 87`.
- Generated `transport_frames.csv`/`.md`, `transport_analysis.json`, and a
  288-row `transport_removal_ledger.csv`. Every excluded byte has a capture
  frame, transfer index, raw offset, value, role, and documented reason.
- Established exact configuration boundaries: sync normalized/raw offsets
  16/19; packet start 20/23; DESYNC packet 463054/463337; partial final NOP byte
  463084/463367; terminal MPSSE suffix raw `[463368,463373)`.
- Implemented `spartan6_decoder_reference.py` independently of the primary
  parser. Field-by-field cross-validation result: PASS.
- Added eleven malformed in-memory cases. Both decoders rejected every case
  clearly and deterministically; no mutated binary was persisted.
- OBSERVED Cold A/B durations 0.400344/0.399300 s and raw rates
  1,157,437.104/1,160,463.311 B/s. Payloads are identical; timestamp-gap
  sequences are not exactly deterministic.
- Offline USB regression: 36/36 PASS in 10.586 seconds.
- Added an evidence-backed Markdown paper and transport-hypothesis document.
  Replay readiness remains NO; custom programming remains prohibited.

## M2 retained HDL evidence review

### 2026-08-11 UTC

- Inspected `m2_hdl_sim.txt` and its EDA Playground screenshot. The transcript
  identifies Icarus Verilog 12.0 with `-Wall -g2012` and reports
  `M2 PASS: 1009 completed cases (1000 randomized) plus reset, busy/start, and consecutive checks`.
- Transcript warning locations and `$finish` line are internally consistent
  with the checked-in RTL and testbench. No `$fatal` appears.
- Promoted M2 to PASS on actual external HDL-simulation evidence, with the
  explicit caveat that the screenshot/transcript are not cryptographically
  bound to the source panes. A pinned local/CI rerun remains desirable.

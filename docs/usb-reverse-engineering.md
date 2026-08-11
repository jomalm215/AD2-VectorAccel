# Passive USB reverse-engineering methodology

## Safety boundary

All M3/M4 analysis reads existing PCAPNG files through tshark 4.6.7. The tools
contain no live-capture, USB-open, transfer, replay, fuzzing, EEPROM-write, or
FPGA-programming function. Candidate binaries are reconstructed files on disk;
they must never be replayed to the device.

## Environment

- Host: Windows 11
- Capture format: USBPcap PCAPNG
- Offline dissector: TShark 4.6.7, discovered from `TSHARK_PATH`, `PATH`, or a
  standard Wireshark installation directory
- Metadata cross-check: Capinfos 4.6.7
- Analysis code: dependency-free Python standard library plus tshark

The Wireshark executables were installed but not on `PATH`; automatic discovery
checks the standard Windows location and the `TSHARK_PATH` environment variable.

## Reproducible workflow

```powershell
.\tasks.cmd test-usb
.\tasks.cmd analyze-usb
```

Individual tools under `tools/usb/` provide `--help`:

- `capture_summary.py`: capture and candidate-node statistics in Markdown/CSV
- `extract_usb_transfers.py`: deterministic per-operation JSONL
- `compare_captures.py`: logical operation alignment and JSON diff
- `reconstruct_streams.py`: time-contiguous decoded stream reconstruction
- `find_candidate_payloads.py`: large OUT-region detection and binary output
- `xilinx_heuristics.py`: framing/entropy/transform heuristics
- `phase_analysis.py`: statistics for explicit hypothesis time ranges
- `cold_warm_cold_analysis.py`: capture-state comparison, exact stream equality,
  timing/endpoint evidence, and report generation
- `parse_spartan6_config.py`: byte-accounted AD2 envelope removal and UG380-only
  Spartan-6 packet/event decoding
- `spartan6_decoder_reference.py`: independent UG380 decoder that does not
  import the primary parser
- `cross_validate_spartan6.py`: field-by-field primary/reference comparison
- `analyze_transport_frames.py`: FTDI MPSSE frame, boundary, timing, and
  288-byte removal-ledger reporting

## Measurement conventions

- Packet counts count captured USBPcap records, so submission and completion
  records are separate.
- Logical transfer counts count records with USBPcap IRP direction zero
  (submission).
- USB payload-byte totals sum `usb.data_len`. FTDI bulk IN lengths include its
  status prefix.
- Reconstructed application payload uses tshark's FTDI TX/RX payload fields;
  FTDI IN status prefixes are therefore excluded.
- Candidate streams concatenate decoded payload in capture order and retain
  transfer sizes, frames, timestamps, first/last bytes, and SHA-256.

## Differential method

The AD2 node is selected per capture from descriptor VID:PID and then validated
with recorded identity strings. Capture 01 defines connection/enumeration
behavior. Captures 02 and 03 are aligned by the tuple `(endpoint, direction,
transfer type, decoded payload length)`, not raw packet number. Aligned payloads
are compared byte-for-byte; session-only regions are retained as alignment
deletions/insertions.

Time-phase labels such as `device_initialization`, `large_out_candidate`, and
`idle_polling` are hypotheses bounded at observed gaps or traffic-shape
transitions. The underlying timestamps/counts are observations.

## M4 cold/warm/cold evidence

**OBSERVED:** Captures 02, 04, and 06 each contain one endpoint `0x02` bulk OUT
region comprising 56 transfers of 8197 bytes and one final transfer of 4341
bytes. Each reconstructed raw sequence is 463373 bytes and has SHA-256
`dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426`.
Direct byte comparison—not hash comparison alone—shows all three are identical.
Capture 05 has no 8197-byte OUT transfer, no large-OUT candidate, and no exact
Candidate 001 occurrence in its complete concatenated OUT payload.

**INFERRED:** The cold/warm difference reflects state-dependent initialization.
The exact owner and lifetime of that state are **UNKNOWN**.

## Transport normalization

Each selected transfer starts with `0x19`. The public [FTDI AN_108 MPSSE
specification](https://ftdichip.com/Support/Documents/AppNotes/AN_108_Command_Processor_for_MPSSE_and_MCU_Host_Bus_Emulation_Modes.pdf)
defines this as clocking bytes out on the negative edge, LSB-first, with no
read. The following little-endian length-minus-one field exactly bounds 8,192
data bytes in transfers 1-56 and 4,333 in transfer 57. Each record ends in
documented `0x81` (read low GPIO) and `0x87` (send immediate) commands. The
final record also contains documented `1b 06 00`, which clocks seven zero bits.

**OBSERVED:** These commands and their arguments account for all 288 bytes
outside the 463085-byte byte-clock stream. The individual record is
`reports/usb/transport_removal_ledger.csv`; frame and boundary data are in
`reports/usb/transport_frames.{csv,md}`. The three normalized streams are
byte-identical. Reversing bits within each byte exposes `AA 99 55 66` at offset
16, consistent with MPSSE LSB-first output and UG380's MSB-first word notation.

**UNKNOWN:** The complete AD2/WaveForms session protocol, returned GPIO meaning,
state prerequisites, pin/control ownership, and replay safety remain unknown.

## UG380 configuration parser

Definitions come only from AMD/Xilinx UG380 v2.11: IDCODE Table 5-13; opcode,
Type-1, and Type-2 Tables 5-23 through 5-29; configuration registers Table
5-30; commands Table 5-33; and bitstream structure Table 5-50.

**OBSERVED:** The normalized decoded stream contains:

- sync at offset 16;
- 437 valid Type-1 and 72 valid Type-2 packets;
- 229938 FDRI words (459876 bytes);
- IDCODE `0x04002093`, matching UG380's XC6SLX16 pattern `0xX4002093` when the
  revision nibble is masked;
- FLR `0x0430` (1072);
- RCRC, WCFG, MFW, GRESTORE, LFRM, START, and DESYNC commands;
- final DESYNC header/data offsets 463054/463056;
- 72 32-bit values immediately following FDRI Type-2 payloads.

**INFERRED:** Those 72 values are AUTO CRC words. UG380 identifies AUTO CRC as
a normal configuration-body element and specifies a 32-bit CRC; consuming them
at the observed locations uniquely preserves valid packet alignment through
the final DESYNC.

Of 463085 normalized bytes, 463068 are sync/packet/AUTO-CRC bytes. The 17
non-packet bytes are 16 pre-sync `ff` fill bytes and a trailing `20`. The latter
is **INFERRED** to be the first byte of a final NOP header `0x2000`; no complete
16-bit word remains. The parser reports zero unexplained bytes and zero
structural failures while preserving that partial byte explicitly.

## Configuration identification

**INFERRED, HIGH confidence:** Candidate 001 is Spartan-6 configuration traffic.
This conclusion rests on three byte-identical cold observations, warm absence,
and an ordered UG380-conformant sequence containing the exact target-family
IDCODE, configuration-frame writes, startup, and desynchronization—not on the
sync marker alone.

**UNKNOWN / not proven:** The current extraction is not replay-ready. Offline
syntax does not establish transport ownership, electrical timing, state
prerequisites, completeness for replay, or hardware safety. Replay and custom
FPGA programming remain prohibited.

## M4.5 parser cross-validation and malformed inputs

The independent `spartan6_decoder_reference.py` has its own constants, word
reader, packet loop, and validation and does not import the primary parser.
Both decoders agree on sync offset, Type-1/Type-2/AUTO-CRC counts, IDCODE, FLR,
FAR and FDRI totals, command sequence, parsed end, and DESYNC offset. The
field-by-field result is `reports/usb/parser_cross_validation.md`: **PASS**.

Both decoders deterministically reject eleven in-memory mutations: truncated
preamble; missing and corrupt sync; truncated Type-1 header; truncated Type-2
count; unassigned register; truncated FDRI payload; corrupt command; missing
START; missing DESYNC; and extra trailing bytes. No mutated stream is written
as a transmittable artifact.

The complete offline USB regression result on 2026-08-11 is 36/36 PASS. This
hardens syntax identification only and does not promote replay readiness.

## Timing and configuration-frequency hypothesis

Cold A transfers the candidate in 0.400344 s; Cold B takes 0.399300 s. Their
mean inter-transfer gaps are 0.007149 s and 0.007130357 s. Payload bytes are
deterministic; gap sequences and total durations are not exactly identical.
The timing is therefore similar host/USB behavior, not a proven configuration
clock constraint.

Current captures contain one candidate per cold open and none on warm reopen.
Whether multiple configurations can occur within one powered session is
**UNKNOWN**. The next safe test is a passive single recording containing one
cold open followed by one powered close/reopen, with pre-registered offline
counting and hashing of sync-bearing MPSSE regions. No replay or undocumented
traffic is needed.

## Earlier configuration heuristics

The candidate analysis checks raw, byte-reversed, and per-byte bit-reversed
streams for Xilinx synchronization bytes, hashes every representation, and
reports entropy and long zero/`FF` runs. Finding `AA 99 55 66` is supporting
format evidence only. The M4 conclusion above depends on the full evidence set;
no marker, parser result, or hash authorizes replay or programming.

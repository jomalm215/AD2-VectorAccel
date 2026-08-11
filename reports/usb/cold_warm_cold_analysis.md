# Cold/warm/cold configuration-traffic analysis

> **Safety boundary:** This is offline analysis of recorded PCAPNG files. No USB
> traffic was sent, no device was opened, and no FPGA was programmed. Candidate
> bytes and decoded streams must not be replayed.

Evidence labels used below: **OBSERVED** is directly measured, **INFERRED** is
the best explanation of those measurements, and **UNKNOWN** is not established.

## Capture evidence

| Capture | State | Large OUT transfers | Size distribution | Bytes | Endpoint | Start–end (s) | Duration (s) | Raw SHA-256 |
|---|---|---:|---|---:|---|---|---:|---|
| `02_waveforms_device_open.pcapng` | original cold-like capture | 57 | 1×4341, 56×8197 | 463373 | 0x02 | 6.942708–7.344329 | 0.401621 | `dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426` |
| `04_cold_open_A.pcapng` | cold A | 57 | 1×4341, 56×8197 | 463373 | 0x02 | 27.927606–28.327950 | 0.400344 | `dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426` |
| `05_warm_reopen.pcapng` | warm reopen | 0 | none | 0 | — | — | — | `—` |
| `06_cold_open_B.pcapng` | cold B | 57 | 1×4341, 56×8197 | 463373 | 0x02 | 31.138938–31.538238 | 0.399300 | `dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426` |

**OBSERVED:** Cold A, original Candidate 001, and cold B are exactly
byte-identical at both the raw-candidate and normalized-clock-data levels.
Their raw SHA-256 is `dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426`. The warm capture
contains no transfer of 8197 bytes, no large-OUT candidate, and no exact
occurrence of Candidate 001 in its concatenated OUT application payload.

The three cold sequences use bulk OUT endpoint `0x02`, with 56 transfers of
8197 bytes and one final transfer of 4341 bytes (463373 bytes total). Their
configuration-region durations are approximately 0.399–0.402 seconds. Full
captured endpoint record counts and exact UTC/relative timestamps are retained
in the companion JSON report.

**INFERRED:** The cold/warm difference is state-dependent initialization
behavior. It does not by itself prove which component owns that state.

## Transport normalization

**OBSERVED:** Each cold transfer is a syntactically complete documented FTDI
MPSSE command group. `0x19` and its little-endian length-minus-one field
exactly bound the retained byte-clock data; every record ends in `81 87`,
and the final record also has `1b 06 00` for seven zero bits. Accounting
for those commands and arguments removes exactly 288 bytes and produces
463085 bytes with SHA-256
`2cbef8b07f4492d985a84bd925d977dd2175d47f082e7cc5f6e3806b38f96cfb`. Reversing
bits within every byte produces SHA-256
`44eaf1d1a51a32b92676b9c7d14991d7e792040fa0b255f8565e9cd7795b0ecc`.

The command meanings come from [FTDI AN_108](https://ftdichip.com/Support/Documents/AppNotes/AN_108_Command_Processor_for_MPSSE_and_MCU_Host_Bus_Emulation_Modes.pdf).
Every removed byte and reason is retained in `transport_removal_ledger.csv`.
**UNKNOWN:** Complete AD2 session semantics and replay safety are not established.

## UG380 packet validation

The decoder is based only on [AMD/Xilinx UG380 v2.11](https://docs.amd.com/v/u/en-US/ug380): Type-1/Type-2 packet
tables 5-23 through 5-29, register table 5-30, command table 5-33,
IDCODE table 5-13, and bitstream structure table 5-50.

- **OBSERVED:** Sync `AA99 5566` at normalized offset 16.
- **OBSERVED:** 437 valid Type-1 packets and 72 valid Type-2 packets.
- **OBSERVED:** 229938 FDRI words (459876 bytes).
- **OBSERVED:** IDCODE `0x04002093` matches UG380's XC6SLX16 pattern `0xX4002093` under mask `0x0fffffff`.
- **OBSERVED:** FLR is 1072 (`0x0430`).
- **OBSERVED:** WCFG, START, and final DESYNC are present; DESYNC packet/data offsets are 463054 / 463056.
- **OBSERVED:** 72 32-bit values occur immediately after FDRI Type-2 payloads.
- **INFERRED:** Those values are AUTO CRC words. This interpretation follows UG380's AUTO CRC bitstream element and is the alignment rule that preserves valid packets through DESYNC.
- **OBSERVED:** 463068 bytes parse as sync/packets/AUTO CRC; 17 do not form packets (16 pre-sync `ff` bytes and one trailing `20` byte).
- **INFERRED:** The final `20` is the high byte of a trailing NOP header `0x2000`; unexplained byte count is 0 and structural failure count is 0.

The complete ordered event list—offsets, header/count words, packet type,
operation, register, data hashes/previews, and decoded meaning—is in
`reports/usb/spartan6_config_events.md` and `.json`.

## Conclusions

**IS CANDIDATE 001 SPARTAN-6 CONFIGURATION TRAFFIC? YES**

**CONFIDENCE: HIGH**

This is an INFERRED identification supported by three byte-identical cold
observations and a complete UG380-consistent packet sequence carrying the exact
XC6SLX16 device ID, configuration writes, startup, and desynchronization.

**IS THE CURRENT EXTRACTION PROVEN REPLAY-READY? NO**

Transport ownership, state prerequisites, low-level timing, and replay safety remain
UNKNOWN. Syntax validity and repeatability do not establish replay correctness.

**SAFE TO CONTINUE OFFLINE REVERSE ENGINEERING? YES**

**SAFE TO PROGRAM CUSTOM FPGA IMAGE? NO**

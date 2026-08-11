# AD2 USB transport hypothesis

## Scope and safety

This document describes passive, offline evidence from previously recorded
USBPcap files. It is not a loader design, a replay plan, or permission to send
USB traffic. The repository still contains no replay path and no custom FPGA
image has been programmed.

Evidence labels have strict meanings:

- **OBSERVED:** directly measured in the supplied captures or produced by a
  deterministic byte transformation.
- **INFERRED:** the best explanation consistent with observations and public
  specifications, but not directly measured.
- **UNKNOWN:** not established by the current captures.

## Candidate transport grammar

**OBSERVED:** Candidate 001 is 57 endpoint `0x02` bulk OUT application-payload
records. Transfers 1-56 are each 8,197 bytes; transfer 57 is 4,341 bytes.

```text
transfers 1-56:
  19 ff 1f | 8192 byte-data bytes | 81 87

transfer 57:
  19 ec 10 | 4333 byte-data bytes | 1b 06 00 | 81 87
```

These fields match the public [FTDI AN_108 MPSSE command
definitions](https://ftdichip.com/Support/Documents/AppNotes/AN_108_Command_Processor_for_MPSSE_and_MCU_Host_Bus_Emulation_Modes.pdf):

| Bytes | Documented MPSSE meaning | Count in candidate |
|---|---|---:|
| `19` | Clock data bytes out, falling edge, LSB-first, no input | 57 |
| two following bytes | Little-endian byte count encoded as N-1 | 114 bytes |
| `1b` | Clock data bits out, falling edge, LSB-first, no input | 1 |
| `06` after `1b` | Bit count encoded as N-1; seven bits | 1 |
| `00` after `1b 06` | Seven zero data bits | 1 |
| `81` | Read low GPIO byte | 57 |
| `87` | Send immediate / flush buffered input to host | 57 |

**OBSERVED:** The documented length fields consume exactly 8,192 data bytes
in each of the first 56 transfers and 4,333 in the final transfer. Removing the
57 byte-command headers and the documented suffix commands/arguments accounts
for exactly 288 bytes and retains 463,085 byte-clock data bytes. The ledger at
`reports/usb/transport_removal_ledger.csv` records every removed byte, its USB
frame, transfer index, raw offset, value, role, and reason.

**INFERRED:** The 463,085 retained bytes, plus the final seven zero bits from
`1b 06 00`, are an MPSSE serial-clock representation of the Spartan-6
configuration operation. Byte-wise bit reversal is required because `0x19`
explicitly clocks each byte LSB-first while UG380 expresses configuration words
MSB-first.

**UNKNOWN:** The meaning of returned GPIO samples, the surrounding FTDI setup
commands, WaveForms state prerequisites, device-side reset/configuration-pin
ownership, acceptable timing variation, error recovery, and whether every
required session operation was captured. These unknowns make replay unsafe.

## Exact boundaries

All intervals are half-open. Bit reversal is one-to-one and does not change
offsets.

```text
raw candidate [0, 463373)
  transfer 1 [0, 8197)
    MPSSE prefix [0,3)
    normalized config [0,8192) maps to raw [3,8195)
      sixteen FF pre-sync bytes: normalized [0,16), raw [3,19)
      AA 99 55 66 sync:          normalized [16,20), raw [19,23)
      packet stream begins:      normalized 20, raw 23
    MPSSE suffix [8195,8197)

  transfers 2-56: same 8192-byte configuration payload shape

  transfer 57 [459032,463373)
    MPSSE prefix [459032,459035)
    normalized [458752,463085) maps to raw [459035,463368)
      DESYNC packet:             normalized 463054, raw 463337
      DESYNC data:               normalized 463056, raw 463339
      parsed-through boundary:   normalized 463084
      partial NOP byte 20:       normalized 463084, raw 463367
    MPSSE suffix [463368,463373): 1b 06 00 81 87
```

The UG380 parser consumes complete packet structure through normalized offset
463084. The final normalized byte `20` is explicitly retained and is
**INFERRED** to be the high byte of a Type-1 NOP header `2000`; there is no low
byte in the byte-clock stream. The following `1b 06 00` contributes seven zero
bits. Together those fields put 15 NOP-like bits on the serial wire, one bit
short of a complete 16-bit header. The parser therefore correctly preserves a
partial terminal structure instead of inventing a completed packet.

## Timing observations

| Metric | Cold A | Cold B |
|---|---:|---:|
| Start/end duration | 0.400344 s | 0.399300 s |
| Raw throughput | 1,157,437.104 B/s | 1,160,463.311 B/s |
| Configuration-byte throughput | 1,156,717.723 B/s | 1,159,742.049 B/s |
| Inter-transfer gaps | 56 | 56 |
| Minimum gap | 0.007019 s | 0.006996 s |
| Maximum gap | 0.007509 s | 0.007393 s |
| Mean gap | 0.007149 s | 0.007130357 s |
| Median gap | 0.007109 s | 0.007109 s |
| Population standard deviation | 0.000098875 s | 0.000094597 s |

**OBSERVED:** The raw payloads are byte-identical, but the duration and all gap
sequences are not exactly identical.

**INFERRED:** The transfer schedule is repeatable in shape and approximate
rate, not timestamp-deterministic. USBPcap timestamps reflect host scheduling
as well as device/USB behavior and must not be treated as FPGA configuration
clock requirements.

## Multiple-configuration hypothesis

**OBSERVED:** A cold open contains the candidate. A warm WaveForms reopen,
without removing power, does not. The current captures contain only one cold
candidate per cold experiment; no second matching large region follows it.

**INFERRED:** Some power-lifetime state makes the cold path require a complete
configuration operation while the warm path reuses already established state.
The state could reside in the Spartan-6 configuration itself, the FTDI/AD2
control path, WaveForms software state, or a combination.

**UNKNOWN:** Whether WaveForms can intentionally reconfigure the FPGA more than
once during one powered session, which UI/API action would trigger it, and
whether a second image would be identical.

A future lowest-risk passive test is: start capture before power-up, open and
close WaveForms once, leave the AD2 powered and idle for a fixed interval, then
close/reopen WaveForms once, stop capture, and analyze the file offline. This
is a repeat of already observed documented UI behavior, not replay. The test
should be pre-registered to count sync-bearing MPSSE regions, their hashes, and
timestamps; no undocumented write, custom image, or USB injection is allowed.

## Current conclusion

- MPSSE command syntax and byte accounting: **OBSERVED and understood**.
- Mapping from MPSSE byte commands to a UG380 stream: **INFERRED, HIGH confidence**.
- Complete AD2/WaveForms transport contract: **UNKNOWN**.
- Configuration boundaries in the supplied candidate: **OBSERVED/PARTIAL**;
  complete packet boundaries are exact, while seven terminal serial bits sit
  outside the byte-normalized representation.
- Replay readiness: **NO**.

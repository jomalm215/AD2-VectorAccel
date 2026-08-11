# Repurposing an Analog Discovery 2 as a USB-Attached FPGA Accelerator: An Evidence-First Study

## 1. Abstract

This project investigates whether a Digilent Analog Discovery 2 (AD2), whose
programmable device is a Xilinx Spartan-6 XC6SLX16, could eventually serve as a
USB-attached vector accelerator. Work to date is deliberately split between a
safe present implementation and future research. The present repository
provides documented WaveForms SDK lifecycle software, signed INT8 dot-product
RTL and verification, passive USB-capture analysis, two independent Spartan-6
configuration decoders, regression tests, and reproducible reports. Three cold
opens contain byte-identical 463,373-byte bulk OUT candidates; a warm reopen
does not. After exact FTDI MPSSE command accounting, the common 463,085-byte
stream decodes under AMD UG380 into an XC6SLX16 configuration sequence ending
in START and DESYNC. This supports a HIGH-confidence identification of factory
configuration traffic, but does not establish a safe or complete replay
contract. No custom image has been loaded, and replay/programming remain out of
scope.

## 2. Motivation and research question

Low-cost laboratory instruments combine USB connectivity, mixed-signal I/O,
and programmable logic, making them interesting platforms for studying
hardware/software co-design. The research question is not merely whether an
FPGA exists inside the AD2, but whether a documented, reversible, and safe path
could someday support a custom compute contract without damaging calibration,
EEPROM contents, host software, or hardware.

The initial compute kernel is a 16-element signed INT8 dot product. It is small
enough for exhaustive reasoning about width and control yet representative of
the multiply-accumulate primitive used by vector and inference workloads. The
mathematical range is -260096 through +262144, requiring a signed 20-bit result.

## 3. Safety and evidence method

The project prohibits EEPROM/calibration changes, FT_Prog, custom FPGA
programming, WaveForms installation changes, undocumented live USB writes,
protocol replay, and assumed package pin maps. Hardware contact is restricted
to documented WaveForms SDK lifecycle calls; M4/M5 analysis reads recorded
PCAPNG files only.

Claims use three classifications. **OBSERVED** means directly measured or
deterministically transformed. **INFERRED** means supported by observations and
public specifications. **UNKNOWN** means the supplied evidence does not answer
the question. Packet definitions are taken from [AMD/Xilinx UG380
v2.11](https://docs.amd.com/v/u/en-US/ug380), and transport-command meanings
from [FTDI AN_108](https://ftdichip.com/Support/Documents/AppNotes/AN_108_Command_Processor_for_MPSSE_and_MCU_Host_Bus_Emulation_Modes.pdf).

## 4. Current system architecture

```text
CURRENT
PC host -> documented WaveForms SDK -> USB -> AD2 factory FPGA image

OFFLINE RESEARCH
PCAPNG -> tshark/Python -> MPSSE normalization -> UG380 decoders -> reports

FUTURE, NOT IMPLEMENTED
PC host -> validated transport contract -> custom VectorAccel RTL -> expansion PCB
```

The Python `AD2Device` abstraction enumerates, identifies, opens, and closes a
device without binding or calling output-enable functions. RTL is simulated in
isolation and has no physical-device path. The offline analyzer contains no USB
library or transmission function.

## 5. RTL accelerator and verification

M1 is a combinational 16-lane dot product. M2 latches two packed 128-bit
vectors, executes one signed multiply-accumulate per busy cycle, ignores start
while busy, produces a one-cycle result-valid pulse after 16 work cycles, and
supports synchronous active-low reset. Operand and product sign extensions are
explicit.

The checked-in M2 bench covers six directed results (`816`, `-96`, `0`,
`258064`, `-260096`, and `262144`), 1,000 deterministic randomized vectors,
reset during work, start while busy with input mutation, exact busy/latency,
one-cycle result-valid, and no-bubble consecutive acceptance. A retained
external Icarus Verilog 12.0 transcript dated 2026-08-11 reports:

```text
M2 PASS: 1009 completed cases (1000 randomized) plus reset, busy/start, and consecutive checks
```

The transcript and screenshot are internally consistent with the checked-in
module/testbench line locations. They are not cryptographically bound to the
source files, so a future pinned local/CI run remains desirable. The Python
model also passes 8 tests but is supporting evidence, not a substitute for the
HDL transcript.

## 6. USB cold/warm/cold evidence

| Capture | State | Candidate transfers | Endpoint | Candidate bytes | Raw SHA-256 |
|---|---|---:|---|---:|---|
| 02 original | open | 56x8197 + 1x4341 | `0x02` bulk OUT | 463373 | `dc72b047...de6426` |
| 04 cold A | power removed >=60 s | 56x8197 + 1x4341 | `0x02` bulk OUT | 463373 | `dc72b047...de6426` |
| 05 warm | remained powered | none | n/a | 0 | n/a |
| 06 cold B | power removed >=60 s | 56x8197 + 1x4341 | `0x02` bulk OUT | 463373 | `dc72b047...de6426` |

**OBSERVED:** Direct comparisons, not hashes alone, show that the three cold
candidates are byte-identical. The warm capture contains no 8,197-byte OUT
transfer, no large candidate, and no exact Candidate 001 occurrence in its
complete OUT stream.

Each transfer is a documented FTDI MPSSE command group. Transfers 1-56 contain
`19 ff 1f`, 8,192 data bytes, and `81 87`. The final transfer contains
`19 ec 10`, 4,333 data bytes, and `1b 06 00 81 87`. All 288 command/argument
bytes have an individual ledger entry. The three normalized byte streams are
identical and have SHA-256
`2cbef8b07f4492d985a84bd925d977dd2175d47f082e7cc5f6e3806b38f96cfb`.

Cold A lasts 0.400344 s (1,157,437 raw B/s); cold B lasts 0.399300 s
(1,160,463 raw B/s). Payload content is deterministic across these captures;
timestamp gaps are similar but not exact.

## 7. Spartan-6 configuration decoding

After reversing bits within each MPSSE byte, `AA 99 55 66` occurs at normalized
offset 16. The primary and separately implemented reference decoders agree on
all compared results:

| Result | Value |
|---|---:|
| Normalized bytes | 463085 |
| Parsed sync/packet/AUTO-CRC bytes | 463068 |
| Accounted non-packet bytes | 17 (16 pre-sync + 1 partial trailing byte) |
| Unexplained bytes / structural failures | 0 / 0 |
| Type-1 / Type-2 packets | 437 / 72 |
| FDRI words | 229938 |
| FAR write packets | 165 |
| IDCODE | `0x04002093` |
| FLR | 1072 (`0x0430`) |
| Final DESYNC packet offset | 463054 |

UG380 identifies `0xX4002093` as XC6SLX16; masking the revision nibble makes
the observed IDCODE an exact match. The ordered command sequence is RCRC,
repeated WCFG/MFW configuration phases, GRESTORE, LFRM, GRESTORE, START, and
DESYNC. Seventy-two Type-2 FDRI writes account for 229,938 words; consuming one
32-bit value after each as AUTO CRC preserves packet alignment through DESYNC.
That placement is **INFERRED** from UG380's AUTO-CRC definition and the observed
alignment.

Eleven deliberately malformed in-memory variants test truncated preamble,
missing/corrupt sync, truncated Type-1 and Type-2 fields, invalid register,
truncated FDRI, corrupt command, missing START, missing DESYNC, and extra
trailing bytes. Both parsers reject every mutation clearly and deterministically.

## 8. Conclusions and next steps

Candidate 001 is **INFERRED with HIGH confidence** to be Spartan-6
configuration traffic. The conclusion rests on reproducible cold/warm state
differentiation, exact cross-capture equality, documented MPSSE framing, a
UG380-conformant packet stream, the XC6SLX16 IDCODE, frame-data writes, START,
and DESYNC.

The extraction is not replay-ready. Known command syntax does not establish
complete session semantics, pin/control ownership, returned-status meaning,
timing constraints, error recovery, or safety. The next lowest-risk,
highest-information experiment is a pre-registered passive cold-open followed
by one powered close/reopen in the same capture, then offline counting and
hashing of every sync-bearing MPSSE region. No replay, injection, or custom
programming is required or authorized.

VectorAccel Dock Rev A is presently an early hierarchical KiCad concept. Its
subsystem sheets and empty PCB establish intended project organization only;
they do not constitute an electrically reviewed, routed, manufacturable, or
hardware-validated design.

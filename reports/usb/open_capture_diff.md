# WaveForms-open capture differential analysis

Inputs:

- `02_waveforms_device_open.pcapng`, SHA-256
  `9b749bbf13d578270529687ebf3d83bade8ed11fed29e5622cc50ef9a8987cf4`
- `03_waveforms_device_open_repeat.pcapng`, SHA-256
  `1832749d2a65e6c68b970faf9e750003cdf39aa50b5e4b44778847f649f46da5`

Machine-readable alignment is in `open_capture_diff.json`. Operations were
aligned by endpoint, direction, transfer type, and decoded payload size rather
than frame number.

## Principal result

Capture 02 and capture 03 are not equivalent open sessions. Capture 02 has
470,098 USB OUT payload bytes and a 463,373-byte large decoded OUT sequence;
capture 03 has only 3,271 USB OUT payload bytes and no transfer larger than 282
bytes. The large region therefore does **not** repeat in capture 03.

This rules out the requested claim “large deterministic OUT transfer appearing
in both open captures” for the current evidence. It does not rule out a
one-time/persistent configuration action because the device was not power
cycled between captures, but that explanation is a hypothesis.

## Enumeration-only versus WaveForms open

Capture 01 contains 262 candidate-node packets, all control traffic on endpoint
zero (`0x80` IN/`0x00` OUT), over 49.004 ms after connection. It contains 131
submitted control transfers, zero bulk transfers, 1,346 IN USB bytes, and 8 OUT
USB bytes. The dominant pattern is 128 vendor-specific IN requests decoded as
request `0x90`, each returning two bytes.

Capture 02 begins with an equivalent descriptor/control region, then adds bulk
`0x02` OUT and `0x81` IN traffic: 5,916 submitted bulk transfers, 470,098 OUT
USB bytes, and 13,815 IN USB bytes. Bulk activity starts with query/setup
patterns, enters the large candidate at 6.942708 s, continues with small
post-candidate operations, and then settles into approximately one-second
polling. None of those bulk phases exists in enumeration-only capture 01.

**INFERRED:** Bulk traffic is associated with WaveForms opening/operating the
device rather than USB connection enumeration. Endpoint meaning below that
association remains undocumented by this analysis.

## Logical alignment

| Measure | Result |
|---|---:|
| Decoded payload operations, capture 02 | 980 |
| Decoded payload operations, capture 03 | 495 |
| Structurally aligned operations | 475 |
| Exact aligned payload operations | 463 |
| Exact aligned payload bytes | 3,579 |
| Same-size aligned operations with changes | 12 |
| Differing bytes within those operations | 61 |
| Structural sequence similarity | 0.644068 |
| Relative-time delta, capture 03 minus 02 (median) | -1.095542 s |

The 12 changed operations comprise one 23-byte OUT command (2 changed bytes)
and eleven IN responses/polls. Most changed IN operations differ in 4–7 bytes,
consistent with session/state data, but their field semantics are unknown.

The largest alignment deletion is 352 capture-02 operations with no capture-03
counterpart. It covers the large OUT region and interleaved responses. A later
142-operation deletion reflects capture 02's longer idle tail.

## Hypothesis phases

Phase boundaries use visible idle gaps and traffic-shape transitions. Names are
interpretive; timestamps/counts are observed. Detailed endpoint/pattern data is
in `phases02.json` and `phases03.json`.

### Capture 02

| Hypothesis phase | Relative time (s) | Packets | USB bytes | Decoded bytes | Notable sizes |
|---|---:|---:|---:|---:|---|
| Capture-start descriptor snapshot | 0.000000 | 6 | 74 | 0 | standard control descriptors |
| Open/control query | 5.615881–5.682475 | 294 | 1,334 | 258 | 129 × 2-byte responses |
| Observed idle gap | 5.682476–6.670719 | 0 | 0 | 0 | — |
| Device initialization | 6.670720–6.942707 | 616 | 2,868 | 2,354 | small commands plus 1,005-byte OUT |
| Large OUT candidate | 6.942708–7.344329 | 225 | 463,541 | 463,429 | 56 × 8,197 and 1 × 4,341 OUT; interleaved IN |
| Post-candidate queries/setup | 7.344330–7.736460 | 1,318 | 5,992 | 5,092 | mainly 8/16-byte commands, max 282 |
| Idle polling | 8.565537–16.539842 | 8,004 | 8,312 | 324 | repeated 8-byte OUT + 28-byte IN |

### Capture 03

| Hypothesis phase | Relative time (s) | Packets | USB bytes | Decoded bytes | Notable sizes |
|---|---:|---:|---:|---:|---|
| Capture-start descriptor snapshot | 0.000000 | 6 | 74 | 0 | standard control descriptors |
| Open/control query | 5.475867–5.521638 | 326 | 1,366 | 258 | 129 × 2-byte responses |
| Observed idle gap | 5.521639–6.270045 | 0 | 0 | 0 | — |
| Device initialization | 6.270046–6.445819 | 947 | 4,262 | 3,450 | small 8/16-byte commands, max 282 |
| Idle polling | 7.389021–14.366414 | 7,005 | 7,278 | 288 | repeated 8-byte OUT + 28-byte IN |

## Repeated and session-specific regions

**OBSERVED:** The 258-byte vendor-control response stream is identical between
captures 02 and 03. Common small initialization operations and the 8-byte idle
command `000000811b000000` repeat. The idle command occurs approximately once
per second (nine instances in the selected capture-02 idle window and eight in
capture 03), paired with 28-byte decoded IN responses whose state bytes vary.

**OBSERVED:** Capture 02 alone contains the large candidate and a 1,005-byte
zero-heavy OUT transfer immediately before it. Capture 03 proceeds directly
through small initialization/query traffic.

**INFERRED:** The common small transfers represent deterministic portions of
device query/setup and polling. The differing response bytes likely carry
session or live state.

**UNKNOWN:** Whether the large capture-02-only region is intentionally skipped
because configuration persisted, because the two sessions began from different
device states, or because the capture conditions differed in another way.

## Large candidate 001

| Property | Value |
|---|---|
| Source | Capture 02, frames 935–1159 |
| Time | 6.942708–7.344329 s |
| Endpoint/direction | `0x02` OUT bulk |
| Transfers | 57 |
| Transfer sizes | 56 × 8,197 bytes; 1 × 4,341 bytes |
| Concatenated bytes | 463,373 |
| SHA-256 | `dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426` |
| Present in enumeration-only | No |
| Identical stream present in capture 03 | No |
| Packet-boundary comparison | Not applicable: no corresponding repeat region |

First 64 bytes:

```text
19ff1fffffffffffffffffffffffffffffffff5599aa660c8500e004008c85200c8c82bc608c8690778c43200004c90c8700f30c830089040004000400040004
```

Last 64 bytes:

```text
0400040004000c8500500c8500a00c8700ff0c8300890c400068ce1f0c8500b00400040004000400040004000400040004000400040004000400041b06008187
```

Every transfer validates as an observed `0x19`, little-endian
length-minus-one, data, trailer structure. Removing these wrappers yields
463,085 bytes (SHA-256
`2cbef8b07f4492d985a84bd925d977dd2175d47f082e7cc5f6e3806b38f96cfb`).
Bit-reversing every data byte yields SHA-256
`44eaf1d1a51a32b92676b9c7d14991d7e792040fa0b255f8565e9cd7795b0ecc`
and exposes `AA 99 55 66` at offset 16, followed by structured data beginning
`30 a1 00 07 20 00 31 a1 ...`.

## FPGA-configuration assessment

**OBSERVATION:** A large, structured, host-to-device sequence occurs only
during capture 02. It is carried in consistent length-framed transfers. A
per-byte bit reversal exposes the Xilinx synchronization pattern near the
beginning. The decoded stream is 463,085 bytes and has entropy 3.302 bits/byte,
254 distinct byte values, a 260-byte longest `FF` run, and a 74,880-byte longest
zero run.

**HYPOTHESIS:** The data is consistent with a serially clocked Xilinx
configuration-like stream and may be the factory FPGA configuration sent on
the first WaveForms open after connection.

**EVIDENCE FOR:** Direction, size, framing regularity, location in the open
sequence, and transformed Xilinx sync marker all support the hypothesis.

**EVIDENCE AGAINST / LIMITS:** It does not repeat in capture 03; no complete
configuration-packet parser, target-device ID validation, or independent
power-cycle repeat exists. A sync marker alone is not proof, and the transport
transformation has not been validated against public protocol documentation.

**CONFIDENCE:** Medium that this is FPGA-configuration-like traffic; insufficient
to claim that FPGA configuration has been definitively identified.

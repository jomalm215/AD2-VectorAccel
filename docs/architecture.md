# Architecture and trust boundaries

This document separates implemented components, evidence pipelines, and future
research targets. A line in a diagram is not permission to cross the safety
boundary in [SAFETY.md](../SAFETY.md).

## Physical AD2 architecture relevant to this project

The Analog Discovery 2 is a USB mixed-signal instrument. Public Digilent
documentation and passive capture evidence establish the project-relevant
high-level blocks:

```mermaid
flowchart LR
    PC[Host PC] --> USB[USB 2.0]
    USB --> FTDI[FTDI FT232H / MPSSE path]
    FTDI --> FPGA[Xilinx Spartan-6 XC6SLX16]
    FPGA --> Instruments[Factory mixed-signal instrument logic]
    Instruments --> Header[AD2 external signal header]
```

The diagram is intentionally logical. It does not assert FPGA package pins,
configuration-pin ownership, internal board nets, or a custom-programming path.

## Host stack

```mermaid
flowchart TD
    CLI[vectoraccel CLI] --> Device[AD2Device lifecycle API]
    Device --> Loader[ctypes DWF loader]
    Loader --> SDK[Documented WaveForms SDK]
    SDK --> AD2[AD2 factory behavior]
```

The host package binds version/error queries, enumeration metadata, opened
state, open, and close. It deliberately does not bind analog or digital output,
calibration, EEPROM, device-configuration, or FPGA-programming functions.
`AD2Device` owns exactly one handle and closes it on context-manager exit,
including exception paths.

## RTL architecture

```mermaid
flowchart LR
    A[16 x signed INT8 A] --> Latch[Input latch]
    B[16 x signed INT8 B] --> Latch
    Latch --> MAC[One signed MAC per cycle]
    Control[start / busy / reset] --> MAC
    MAC --> Result[signed 20-bit result]
    MAC --> Valid[one-cycle result_valid]
```

M1 is a combinational reference implementation. M2 is sequential and takes 16
work cycles after an accepted request. Both use lane 0 in bits `[7:0]` and an
exact signed result range of -260096 through +262144.

The RTL is not connected to the physical AD2. Its current trust anchor is the
self-checking testbench and retained Icarus evidence.

## Passive USB capture pipeline

```mermaid
flowchart LR
    Private[Private PCAPNG captures] --> Tshark[tshark field extraction]
    Tshark --> Records[Logical USB operations]
    Records --> Regions[Large OUT-region detection]
    Regions --> Hashes[Hashes, timing, transfer tables]
    Hashes --> Public[Sanitized public reports]
```

This path reads files only. Raw captures contain a device serial and capture
metadata and are excluded from publication. Report generators redact those
fields while preserving relative timing, counts, endpoints, sizes, and hashes.

## Configuration parser pipeline

```mermaid
flowchart LR
    Bulk[57 bulk OUT payloads] --> MPSSE[MPSSE command accounting]
    MPSSE --> Bytes[463085 byte-clock bytes]
    Bytes --> Reverse[Reverse bits within each byte]
    Reverse --> Primary[Primary UG380 parser]
    Reverse --> Reference[Independent UG380 parser]
    Primary --> Compare[Cross-validation]
    Reference --> Compare
    Compare --> Events[Ordered events and regression reports]
```

FTDI AN_108 explains the byte/bit clock commands and all 288 excluded bytes.
AMD UG380 supplies packet, register, command, IDCODE, and configuration-sequence
definitions. Decoder agreement reduces parser-specific risk but does not prove
safe transport replay.

## Future VectorAccel Dock Rev A

The KiCad hierarchy reserves conceptual sheets for the AD2 interface, power,
memory, user I/O, UART, and expansion. Only early interface work exists; the
other sheets and PCB are effectively placeholders. The design has not received
electrical-rule review, layout, manufacturing review, or hardware validation.

External DIO labels in the schematic are connector-level concepts, not FPGA
package-pin assertions. No dock signal is approved for connection or drive.

## Future target architecture

```mermaid
flowchart LR
    Host[Host command/result API] --> Contract[Versioned transport contract]
    Contract --> Custom[XC6SLX16 VectorAccel RTL]
    Custom --> Dock[Validated expansion dock]
```

Every arrow is future work. Required gates include target synthesis, exact
board/package mapping from authoritative evidence, safe recovery, documented
configuration semantics, independent review, and explicit authorization.

## Trust and safety boundaries

| Boundary | Trusted today | Not established |
|---|---|---|
| Host SDK | Documented enumerate/open/close calls and mock-tested cleanup | Output/configuration behavior for this project |
| USB evidence | Passive bytes, hashes, endpoints, relative timing | Complete WaveForms session state and replay safety |
| MPSSE | Documented command syntax and exact byte accounting | Meaning of all returned samples and required surrounding state |
| UG380 parser | Two agreeing implementations and malformed-input tests | Proprietary factory image intent beyond observable structure |
| RTL | Mathematical model, randomized bench, retained HDL run | Spartan-6 synthesis/timing/physical execution |
| Dock | Versioned KiCad source hierarchy | Electrical correctness, layout, assembly, or safe connection |

# AD2 VectorAccel

I was cleaning up my room and found an Analog Discovery 2. I started this project because the AD2 is something I used as a test instrument (as a student and TA), but inside it is a real Xilinx Spartan-6 FPGA that normally stays hidden behind the Digilent WaveForms software stack. I wanted to see how far I could push the hardware beyond its intended use: first by understanding how the FPGA is configured, then by designing and verifying my own accelerator architecture around it. The result is part FPGA design project, part reverse-engineering study, and part exercise in turning an off-the-shelf lab tool into a more general-purpose compute platform.

Thesis: Engineering research into whether the Xilinx Spartan-6 FPGA inside a Digilent
Analog Discovery 2 can be safely and reproducibly repurposed as a compute accelerator.

> **Current result:** The accelerator RTL is verified, and the AD2's normal
> Spartan-6 configuration traffic has been passively identified and decoded.
> Custom FPGA execution has **not** been attempted. This repository is not a
> flashing guide and contains no replay-ready loader.

## Why this project exists

The Analog Discovery 2 is normally a compact mixed-signal instrument, but its
digital core contains a Xilinx Spartan-6 XC6SLX16 FPGA. That makes it an
interesting systems-research platform: can an existing commercial instrument
be studied as a potential accelerator without compromising calibration,
factory behavior, or hardware safety?

The work intentionally spans several disciplines:

- signed-arithmetic RTL and randomized SystemVerilog verification;
- Python `ctypes` integration with the documented WaveForms SDK;
- passive USBPcap/Wireshark analysis and reproducible evidence handling;
- FTDI MPSSE transport analysis and Spartan-6 configuration decoding;
- independent-parser validation and malformed-input testing;
- an early KiCad expansion-dock architecture; and
- technical writing, automation, and benchmark infrastructure.

## Project goals

1. Build and verify a small signed INT8 vector accelerator independently of
   the physical device.
2. Establish a safe, documented host-software baseline.
3. Characterize normal AD2 behavior passively before proposing any new
   hardware interaction.
4. Define explicit evidence and safety gates for future synthesis,
   board-level mapping, and configuration research.
5. Preserve enough methodology and sanitized evidence for independent review.

## Architecture

```mermaid
flowchart TD
    subgraph verified[Currently verified]
        Host[Python host] -->|documented enumerate/open/close only| DWF[WaveForms SDK]
        DWF --> USB[USB]
        USB --> AD2[Analog Discovery 2 factory image]

        PCAP[Private PCAPNG evidence] --> Extract[Offline tshark extraction]
        Extract --> MPSSE[FTDI MPSSE normalization]
        MPSSE --> Decode[Two independent UG380 decoders]
        Decode --> Reports[Sanitized reports and regression checks]

        Oracle[Python reference model] --> TB[Self-checking SystemVerilog benches]
        TB --> RTL[M1/M2 signed INT8 RTL]
    end

    subgraph future[Future target architecture — not implemented]
        FutureHost[Host command/result contract] --> FutureUSB[Validated transport]
        FutureUSB --> FPGA[XC6SLX16 running VectorAccel RTL]
        FPGA --> Dock[VectorAccel Dock Rev A]
    end
```

The verified paths do not connect custom RTL to the physical AD2. The future
path is a research target, not a demonstrated capability. See
[docs/architecture.md](docs/architecture.md) for component and trust boundaries.

## Major results so far

| Milestone | Result | Evidence |
|---|---|---|
| M1 reference RTL | **PASS** | Directed signed INT8 arithmetic, including `816`, `-96`, `0`, `258064`, and `-260096` |
| M2 clocked accelerator | **PASS** | Retained Icarus run: 1,009 completed transactions, 1,000 randomized, plus reset, busy/start, and consecutive checks |
| M2.5 SDK enumeration | **PASS** | Physical device identified as Analog Discovery 2 through documented WaveForms SDK calls |
| M2.6 safe host layer | **PASS** | 14 hardware-free tests; no output/configuration API bindings |
| M3 passive USB characterization | **PASS** | AD2 identified at `0403:6014`; bulk OUT `0x02`, bulk IN `0x81` |
| M4 configuration identification | **PASS** | Three identical cold candidates; warm absence; XC6SLX16 IDCODE, FDRI, START, and DESYNC recovered |
| M4.5 independent decoder | **PASS** | Two separate UG380 decoders agree; malformed/truncated inputs rejected deterministically |
| M5 MPSSE framing | **PASS, partial session semantics** | All 288 normalization bytes match documented FTDI MPSSE commands/arguments; replay semantics remain unknown |
| M6 VectorAccel Dock Rev A | **IN PROGRESS** | Hierarchical KiCad concept exists; PCB, electrical review, and hardware validation are pending |

M2's retained transcript is actual HDL-simulator evidence, not a Python-model
substitute. The external transcript and screenshot are internally consistent
with source line locations but are not cryptographically bound to the exact
checked-in source files; public CI is intended to provide that stronger binding.

## RTL accelerator

The initial workload is an exact 16-element signed INT8 dot product:

```text
y = sum(a[i] * b[i]), i = 0..15
```

Its mathematical range is -260096 through +262144, so the result is signed
20-bit. M1 is combinational. M2 latches two packed 128-bit vectors, performs one
multiply-accumulate per clock, remains busy for exactly 16 work cycles, ignores
`start` while busy, accepts a consecutive request without an extra idle bubble,
and pulses `result_valid` for one clock.

## USB reverse engineering

USB work is passive: captures were made during normal WaveForms operation and
analyzed later. A cold open contains 56 x 8,197-byte plus one 4,341-byte bulk
OUT transfers. Three cold candidates are byte-identical with SHA-256
`dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426`;
a warm reopen has no equivalent transfer.

Documented FTDI MPSSE syntax accounts for every excluded byte. After
normalization and per-byte bit reversal, two UG380-based decoders independently
recover sync at offset 16, IDCODE `0x04002093`, FLR 1072, 437 Type-1 packets,
72 Type-2 packets, 229,938 FDRI words, START, and DESYNC. This identifies normal
Spartan-6 configuration traffic with high confidence. It does **not** establish
a safe replay contract.

Raw captures and recovered manufacturer configuration binaries are intentionally
not part of the public repository. See [docs/data-policy.md](docs/data-policy.md).

## Repository structure

| Path | Purpose |
|---|---|
| `host/python/vectoraccel/` | Safe WaveForms SDK package and CLI |
| `rtl/` | M1 and M2 SystemVerilog implementations |
| `simulation/` | Self-checking HDL benches and Python reference model |
| `tools/usb/` | Offline capture, MPSSE, and UG380 analysis tools |
| `tools/usb/tests_public/` | Synthetic, private-data-free parser tests for CI |
| `hardware/` | VectorAccel Dock Rev A KiCad work in progress |
| `docs/` | Architecture, methods, milestones, safety, and data policy |
| `reports/` | Reviewed, sanitized engineering evidence |
| `benchmarks/` | CPU-only deterministic baseline infrastructure |
| `paper/` | Evidence-backed technical paper draft |
| `.github/workflows/` | Hardware-independent CI definition |

## Reproducing safe tests

Install the dependency-free host package:

```bash
python -m pip install -e .
```

Hardware-independent tests on Windows:

```powershell
.\tasks.cmd test-host
.\tasks.cmd test-rtl
.\tasks.cmd test-usb-public
.\tasks.cmd lint
```

With Icarus Verilog installed on Linux/macOS/WSL:

```bash
bash scripts/test_rtl.sh
```

Local evidence tests require the private PCAPNG files described in the data
policy:

```powershell
.\tasks.cmd test-usb
.\tasks.cmd analyze-usb
```

The following command requires a physical AD2 and a WaveForms installation. It
only enumerates, opens, and immediately closes the device; it does not enable
outputs:

```powershell
.\tasks.cmd device-info
# equivalent after installation:
python -m vectoraccel.cli device-info
```

## Safety boundary

Read [SAFETY.md](SAFETY.md) before any hardware work.

- No custom FPGA image has been loaded.
- No USB traffic has been replayed.
- No EEPROM, calibration, or WaveForms installation data has been modified.
- No FPGA package-pin mapping is asserted.
- No replay-ready loader or custom flashing procedure is provided.
- Do not attempt undocumented programming based solely on this repository.

## Current limitations

- Complete WaveForms/AD2 session semantics and returned GPIO meanings are unknown.
- No target-specific Spartan-6 synthesis, timing closure, or bitstream exists.
- No package-to-board safety map has been validated.
- The expansion dock is an incomplete schematic architecture; its PCB is empty.
- No custom RTL has executed on the physical FPGA.
- No FPGA performance or physical-accelerator benchmark exists.

## Roadmap

1. Bind M2 results to exact source revisions through public Icarus CI.
2. Complete and review the VectorAccel Dock Rev A schematic before layout.
3. Perform target-specific synthesis without generating or loading hardware
   configuration data.
4. Establish a documented board-level safety map and independent design review.
5. Keep custom configuration blocked until a separately approved safety gate
   resolves transport, recovery, and electrical risks.

## Documentation

- [Architecture and trust boundaries](docs/architecture.md)
- [Milestones and pass criteria](docs/milestones.md)
- [Passive USB methodology](docs/usb-reverse-engineering.md)
- [MPSSE transport hypothesis](docs/ad2-usb-transport-hypothesis.md)
- [Verification plan](docs/verification-plan.md)
- [M2 audit and retained evidence](reports/rtl/m2_audit.md)
- [Resume-oriented project summary](docs/project-summary.md)
- [Technical paper](paper/ad2_vectoraccel.md)

## References

- [AMD/Xilinx Spartan-6 Configuration User Guide, UG380](https://docs.amd.com/v/u/en-US/ug380)
- [FTDI AN_108: Command Processor for MPSSE and MCU Host Bus Emulation Modes](https://ftdichip.com/Support/Documents/AppNotes/AN_108_Command_Processor_for_MPSSE_and_MCU_Host_Bus_Emulation_Modes.pdf)
- [Digilent Analog Discovery 2 Reference Manual](https://digilent.com/reference/_media/reference/test-and-measurement/analog-discovery-2/ad2_rm.pdf)
- [Digilent WaveForms SDK getting-started documentation](https://digilent.com/reference/test-and-measurement/guides/waveforms-sdk-getting-started)

## License

No public license has been selected yet. Until the repository owner adds one,
the source is not offered under an open-source license. Reasonable options to
review include MIT or Apache-2.0 for code, with explicit consideration of how
hardware design files and documentation should be licensed.

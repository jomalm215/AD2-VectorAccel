# AD2 VectorAccel — project summary

## Problem

The Digilent Analog Discovery 2 is sold as a USB mixed-signal instrument, but
its digital core contains a Xilinx Spartan-6 XC6SLX16 FPGA. AD2 VectorAccel asks
whether that existing programmable logic could eventually be repurposed as a
general compute accelerator through a safe, reproducible engineering process.

The project does not begin with custom flashing. It first separates four
questions: does the accelerator RTL work, can host lifecycle software be made
safe, what does the factory device normally do over USB, and what evidence
would be required before any physical configuration experiment?

## Approach

The initial workload is a 16-element signed INT8 dot product. A combinational
reference and a 16-cycle sequential multiply-accumulate design establish the
compute contract. Self-checking SystemVerilog benches cover directed extremes,
1,000 randomized comparisons, reset during work, start while busy, exact busy
duration, one-cycle result validity, and consecutive requests.

The host layer uses Python `ctypes` and only documented WaveForms SDK lifecycle
functions. Passive USBPcap captures from normal WaveForms opens are processed
offline: transfers are reconstructed, hashed, normalized according to public
FTDI MPSSE syntax, bit-reversed, and decoded with two independently implemented
AMD UG380 parsers.

## Technical challenges

- Preserving signedness through packed INT8 lanes, 16-bit products, and a
  20-bit exact accumulator.
- Verifying cycle-level handshake behavior rather than arithmetic alone.
- Wrapping a native C SDK with explicit signatures, typed failures, ownership,
  and exception-safe cleanup without enabling outputs.
- Distinguishing USBPcap records from logical operations and FTDI application
  payloads.
- Recovering a word-oriented, MSB-described Spartan-6 stream from an MPSSE
  LSB-first byte-clock representation.
- Accounting for Type-1, Type-2, FDRI, FAR, command, IDCODE, and AUTO-CRC
  structure without depending on a single parser implementation.
- Publishing reproducible results while withholding device identifiers, raw
  captures, and recovered manufacturer configuration bytes.

## Key results

- M2 completed 1,009 transactions in retained Icarus HDL evidence, including
  1,000 randomized cases plus reset and handshake scenarios.
- Host mock tests pass 14/14 with no output/configuration API bindings.
- Three cold-open candidates are byte-identical; a warm reopen has no
  equivalent large transfer.
- All cold candidates share raw SHA-256
  `dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426`.
- Two independent decoders recover XC6SLX16 IDCODE `0x04002093`, 437 Type-1
  packets, 72 Type-2 packets, 229,938 FDRI words, START, and DESYNC.
- Public FTDI MPSSE definitions account for every one of the 288 bytes excluded
  during byte-stream normalization.
- Eleven malformed/truncated variants are rejected deterministically by both
  decoders; public CI adds private-data-free synthetic parser coverage.

## Engineering skills demonstrated

- SystemVerilog RTL and randomized self-checking verification
- signed fixed-width arithmetic and cycle-level protocol design
- Python, `ctypes`, native SDK integration, packaging, and structured logging
- USBPcap, Wireshark/tshark, PCAP analysis, hashing, and evidence management
- FTDI MPSSE and Xilinx Spartan-6 configuration architecture
- independent implementation and differential parser validation
- Windows task automation and GitHub Actions CI design
- technical documentation, safety gates, and privacy-aware publication
- early KiCad hierarchical schematic architecture, accurately labeled as work
  in progress rather than completed PCB design

## Current status

The accelerator RTL is verified, and normal AD2 Spartan-6 configuration traffic
is identified with high confidence. MPSSE frame syntax is substantially
understood, but complete WaveForms/AD2 session semantics are not. No custom
image has been generated or loaded, no USB traffic has been replayed, and no
FPGA performance claim is made. VectorAccel Dock Rev A is an incomplete KiCad
concept awaiting schematic, electrical, and layout review.

## Next steps

1. Run the public hardware-independent CI workflow and bind HDL output to the
   exact published source revision.
2. Complete Dock Rev A schematic review without connecting hardware.
3. Perform synthesis-only Spartan-6 feasibility and timing analysis.
4. Build an authoritative board-level voltage/direction/contention safety map.
5. Keep custom configuration blocked until transport, recovery, and electrical
   gates receive explicit independent approval.

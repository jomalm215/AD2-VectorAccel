# Safe reverse-engineering research plan

This is a planning document, not authorization to interact below the current
WaveForms SDK boundary.

## Phase 0: preserve the baseline

- Record WaveForms SDK/runtime version, public device model, local serial, OS,
  commands, and UTC timestamps.
- Keep the factory image, EEPROM, calibration, drivers, and WaveForms files
  unchanged.
- Archive capture hashes, project-created source, logs, reports, and simulation
  output without modifying the original PCAPNG files.

Exit gate: reproducible host and RTL simulation baselines exist.

## Phase 1: public and documented information

- Review Digilent manuals, public schematics, WaveForms SDK documentation, and
  Xilinx public device documentation.
- Maintain a source-backed distinction among facts, hypotheses, and unknowns.
- Do not infer FPGA package pins from connector labels or USB observations.

Exit gate: architecture assumptions and unknowns have citations and review.

## Phase 2: passive capture analysis

- Identify devices from per-capture descriptors/strings rather than stable
  address assumptions.
- Align logical transfers and reconstruct candidate byte streams offline.
- Classify findings as observed, inferred, or unknown.
- Repeat passive captures with an explicit power-state/session-state matrix
  when evidence depends on whether the device was previously opened.

Exit gate: current results are reproducible from capture hashes and do not rely
on replay or undocumented writes.

## Phase 3: software-only transport contract

- Define framing, signed-data layout, status, timeout, error, and version fields
  independent of any USB endpoint or FPGA pin.
- Build a host-side mock and fuzz/error tests.
- Model throughput with explicit setup, transfer, compute, and result costs.

Exit gate: the contract is fully testable without an AD2.

## Deferred phases requiring new approval

Any USB replay, undocumented write, bitstream load, EEPROM/calibration operation,
pin-level experiment, soldering, or expansion PCB connection is deferred. A new
passive capture may observe approved documented application behavior but may not
inject or alter traffic. Before any active experiment is considered, write a
separate proposal that identifies
the documented mechanism, exact writes/signals, electrical limits, isolation,
rollback method, stop conditions, and risk owner.

FT_Prog, custom FPGA programming, package-pin assumptions, and undocumented USB
protocol replay are explicitly outside the current plan.

# Milestones

“PASS” means the stated acceptance criteria were met; it never authorizes work
outside [SAFETY.md](../SAFETY.md).

| Milestone | Scope | Status | Pass criteria / evidence |
|---|---|---|---|
| M0 | Project architecture | **PASS** | Repository structure, safety policy, current/future architecture, and evidence classifications documented |
| M1 | Reference RTL | **PASS** | Signed 16-element INT8 dot-product directed results agree with the mathematical contract |
| M2 | Clocked accelerator | **PASS** | Retained Icarus HDL run completes 1,009 cases: 1,000 randomized plus directed, reset, busy/start, latency, valid-pulse, and consecutive-request checks |
| M2.5 | SDK enumeration | **PASS** | Physical device identified as Analog Discovery 2 through documented WaveForms SDK enumeration |
| M2.6 | Safe host layer | **PASS** | Package API and CLI support enumerate/open/close; 14/14 hardware-free tests; no output/configuration bindings |
| M3 | USB capture methodology | **PASS** | Passive USBPcap workflow identifies device node/endpoints and produces deterministic hashes/statistics without replay |
| M4 | Spartan-6 configuration identification | **PASS** | Cold candidates identical, warm candidate absent, UG380 stream reaches XC6SLX16 IDCODE, FDRI, START, and DESYNC with no unexplained bytes |
| M4.5 | Independent decoder | **PASS** | Separate decoders agree on required fields and deterministically reject malformed/truncated inputs |
| M5 | MPSSE framing analysis | **PASS / PARTIAL SEMANTICS** | All 288 removed bytes match documented MPSSE syntax; complete AD2 session semantics and replay readiness remain unknown |
| M6 | VectorAccel Dock Rev A | **IN PROGRESS / PENDING** | Hierarchical KiCad concept exists; schematic completion, ERC, layout, DRC, and review pending |
| M7 | Spartan-6 target synthesis | **PENDING** | Synthesize/inspect resource use and timing without generating or loading a custom configuration image |
| M8 | FPGA board-level safety map | **PENDING** | Authoritative package/board mapping, voltage domains, directionality, contention analysis, and independent review |
| M9 | Custom configuration gate | **BLOCKED** | Requires explicit approval, recovery plan, complete transport/safety evidence, and resolved M7/M8 gates |
| M10 | Physical acceleration | **FUTURE** | No criteria activated until M9 is safely passed |
| M11 | Benchmarks | **FUTURE** | Compare verified physical results against reproducible CPU baselines only after M10 |
| M12 | Final paper/demo | **FUTURE** | Evidence-backed paper and safe demonstration without unsupported claims |

## Evidence qualifications

- M2 is based on retained external Icarus evidence. The transcript is
  internally consistent with source line locations but not cryptographically
  bound to the checked-in source; public CI is intended to improve provenance.
- M5 validates framing syntax, not a replay contract.
- M6 source files are publishable design work in progress, not a reviewed or
  manufacturable board.

## Next lowest-risk work

Run the hardware-independent CI workflow, complete schematic-only review of the
dock, and perform synthesis-only feasibility work. Replay, configuration image
generation/loading, and physical dock connection remain outside the current
safety gate.

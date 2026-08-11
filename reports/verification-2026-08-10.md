# Verification report — 2026-08-10

> **Historical snapshot:** This records what was known on 2026-08-10. It is
> superseded for current M2 status by `reports/rtl/m2_audit.md`, which documents
> retained external Icarus HDL evidence. The original local-tool result below
> is preserved rather than rewritten retroactively.

Environment: Windows 11 `10.0.26200`, Python 3.14.6, WaveForms SDK runtime
3.25.1. No project-local Git metadata was available.

## Completed checks

| Command | Result |
|---|---|
| `tasks.cmd lint` | PASS: Python compile and prohibited-DWF-binding scan; `ruff` unavailable/skipped |
| `tasks.cmd test-host` | PASS: 14 tests in 0.070 s |
| `tasks.cmd test-rtl` | Python reference PASS: 7 tests in 0.030 s; HDL simulation SKIPPED |
| `tasks.cmd benchmark` | PASS: self-checked 100,000-iteration CPU baseline |

The full baseline report is `reports/cpu_baseline.json` (generated and ignored
by Git). Recorded values include corpus SHA-256
`89664fa6aa5fb8dc7951b1bf0bf2e0f9b6c1afa517213ba1d109681778248e34`,
checksum `14921370`, and 100,000 iterations. Throughput is environment-dependent
and is not an AD2 result.

## HDL result

`iverilog`, `vvp`, and `verilator` were not present on `PATH`. The checked-in
SystemVerilog benches therefore did not run. M1 and M2 RTL are **not locally
simulator-validated**, and M2 is **not passed**. The Python suite validates the
mathematical oracle and intended cycle contract only.

## Physical smoke-test result

`tasks.cmd device-info` was run with an external 30-second bound. It printed:

```text
WaveForms SDK version: 3.25.1
```

It then remained blocked in documented `FDwfEnum` until the timeout. The same
enumeration behavior occurred with both the WaveForms3 DLL and the System32 DLL;
no WaveForms/Digilent application process was found. Because enumeration never
returned:

- no device model or serial was available in the current run;
- `FDwfDeviceOpen` and `FDwfDeviceClose` were not reached;
- no output/configuration API was bound or called;
- the smoke test has no PASS/FAIL SDK result and is recorded as unresolved.

This does not overwrite the user-supplied historical observation that the AD2
was connected and detected. It documents a current, reproducible discrepancy
that should be resolved through connection/driver/vendor-tool checks before
retrying the smoke test.

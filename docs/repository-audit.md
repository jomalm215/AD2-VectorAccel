# Repository audit

Audit date: 2026-08-10. The audit was read-only and completed before edits.

## Initial contents

The checkout contained two zero-byte files (`README.md`, `SAFETY.md`), two
Python scripts (`host/python/detect_ad2.py`, `host/python/open_ad2.py`), and
empty `benchmarks`, `docs`, `hardware`, `reports`, `rtl`, and `simulation`
directories. No other regular project files were found, including hidden files.

There was no project-local `.git` entry. Git attempted to discover metadata in
the workspace parent and failed; consequently, a meaningful initial Git status
was not available.

## Existing host behavior

The scripts loaded `dwf.dll`, enumerated device metadata, and—in
`open_ad2.py`—opened device index zero and closed it in `finally`. They did not
call output, EEPROM, calibration, FPGA-programming, or USB-replay functions.

Issues identified:

- DWF loading and error handling were duplicated.
- Functions had no `argtypes`/`restype` declarations.
- Several enumeration metadata return values were unchecked.
- Errors terminated the interpreter rather than raising reusable exceptions.
- There was no package API, automated test seam, structured log, or CLI module.
- Device zero was opened without checking model or already-open state.
- The installed `WaveForms3` DLL location was not among the explicit paths.
- The session waited two seconds unnecessarily and printed a raw SDK handle.

The original close-in-`finally` behavior was sound once an open succeeded.

## RTL and stated history inconsistency

The supplied project state reports historical M1 outputs (`816`, `-96`, `0`,
`258064`, `-260096`) and says clocked M2 RTL exists. Neither RTL nor a testbench
was present in this checkout, so the historical implementation could not be
reviewed or reproduced. The new RTL and benches are clean-room baselines and
must not be conflated with the missing historical artifacts.

## Local tools found

- Python 3.14.6 from the local MSYS2 installation
- WaveForms SDK header in its standard Windows installation directory
- DWF runtime in standard WaveForms and Windows runtime locations
- No `iverilog`, `vvp`, `verilator`, `yosys`, `ruff`, `mypy`, `make`, or `nmake`
  on `PATH`

Tool presence is machine-local and should be refreshed with `tasks.cmd status`.

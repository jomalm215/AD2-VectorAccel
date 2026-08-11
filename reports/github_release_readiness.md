# GitHub release readiness

## Publication ready

**YES AFTER LISTED FIXES**

Required owner actions before describing the repository as fully released:

1. Select and add an explicit license, or intentionally publish as all-rights-reserved.
2. Review the initialized repository's untracked/ignored set and confirm no
   private capture/binary/KiCad-session artifact is staged.
3. Push to a review branch and let the new GitHub Actions workflow complete at
   least once before displaying a passing-CI claim or badge.

## 1. Repository summary

AD2 VectorAccel is an evidence-first FPGA/USB research repository combining
signed INT8 accelerator RTL, randomized verification, safe WaveForms SDK host
software, passive USB analysis, independent Spartan-6 decoders, MPSSE framing,
early KiCad architecture, automation, and a technical paper.

## 2. Current engineering achievements

- Verified M1 signed INT8 dot-product behavior.
- Retained M2 Icarus evidence for 1,009 completed cases, including 1,000 randomized.
- Built a 14/14 hardware-free host lifecycle/error/logging test suite.
- Identified repeatable cold versus warm configuration behavior.
- Recovered XC6SLX16 IDCODE `0x04002093`, FDRI, START, and DESYNC.
- Cross-validated two independent UG380 parsers.
- Accounted for all 288 normalization bytes using public FTDI MPSSE definitions.
- Added privacy-safe public synthetic parser tests and hardware-independent CI.

## 3. Completed milestones

M0, M1, M2, M2.5, M2.6, M3, M4, and M4.5 are PASS. M5 is PASS for MPSSE
framing with partial higher-level session semantics. See `docs/milestones.md`.

## 4. Outstanding technical work

- Dock Rev A schematic completion, ERC, layout, DRC, and independent review.
- Spartan-6 synthesis/timing feasibility without loading hardware.
- Authoritative board/package/voltage/direction/contention safety mapping.
- Complete session semantics, response interpretation, recovery, and replay-risk analysis.
- Any custom configuration or physical acceleration remains blocked.

## 5. Privacy findings

The AD2 serial, workstation identity, personal paths, capture timestamps, and
capture-interface metadata were found in raw/generated evidence. Public reports
are sanitized, and risky source artifacts are ignored. Details:
`reports/github_privacy_audit.md`.

## 6. Raw-data policy

Raw PCAP/PCAPNG and reconstructed manufacturer configuration binaries are kept
local and ignored. Hashes, methods, sanitized reports, parser code, and
synthetic CI tests remain public. Details: `docs/data-policy.md`.

## 7. Broken links fixed

Personal/local paths were removed from public documentation. The final local
Markdown-link scan found **0 missing relative links** and **0 absolute local
links**.

## 8. CI status

`.github/workflows/ci.yml` is created and manually/syntactically reviewed. It
installs Python 3.12 and Icarus Verilog, installs the package, compiles Python,
runs host/reference/synthetic parser tests, and runs both HDL benches.

The workflow has **not** run on GitHub. Local publication verification produced:

| Check | Exact result |
|---|---|
| Editable package install in ignored `.venv` | PASS; `ad2-vectoraccel 0.1.0` built and installed with no dependencies |
| `python -m vectoraccel.cli --help` | PASS; no device access |
| Host tests | PASS; 14 tests in 0.079 s |
| RTL Python/reference tests | PASS; 8 tests in 0.041 s |
| Public synthetic USB/parser tests | PASS; 5 tests in 0.001 s |
| Private local USB evidence tests | PASS; 36 tests in 10.813 s |
| Compile/safety lint | PASS; `ruff` unavailable and skipped |
| CPU-only benchmark | PASS; 100,000 iterations, checksum 14,921,370, 556,819.226 dot products/s for this run |

The first system-wide editable-install attempt was rejected by the
PEP-668-managed Python environment; the supported isolated `.venv` install then
passed. Icarus and Bash are unavailable in the current Windows environment, so
`scripts/test_rtl.sh` could not be executed locally; M2 retains its external
Icarus transcript meanwhile.

## 9. Documentation status

README, architecture, milestones, data policy, project summary, hardware scope,
verification plan, paper, privacy audit, repository audit, and release report
are current. Dated verification snapshots have supersession banners rather than
having historical results rewritten.

## 10. Large/untracked files

An empty project-local Git repository was initialized. It currently has 0
tracked files, 108 publishable untracked files, and 940 ignored files (mostly
the verification `.venv`). Ignore rules were confirmed with `git check-ignore`
for raw PCAPNG, candidate binaries, KiCad backup/session state, and `.venv`.
Files at or above 100 kB:

`git status`, `git ls-files`, `git check-ignore`, `git diff --check`, and
`git diff --cached --check` were run. The diffs are empty because this is an
untracked initial tree. A separate publication-file whitespace/conflict scan
found zero trailing-whitespace and zero conflict-marker findings. The managed
agent environment denied creation of `.git/index.lock` for a staging dry-run,
so no file was staged; the owner can perform the recommended staging review in
their normal shell.

| Category | Files | Publication decision |
|---|---|---|
| Raw PCAPNG | 6 files, 19 kB-1.23 MB | DO NOT COMMIT |
| Candidate binaries | 3 files, ~463 kB each | DO NOT COMMIT |
| `spartan6_config_events.json` | 436,089 bytes | COMMIT; derived structure, no FDRI payload |
| `open_capture_diff.json` | 215,059 bytes | COMMIT; derived sanitized evidence |
| M2 evidence screenshot | 180,785 bytes | COMMIT; visually privacy-checked |
| `transport_analysis.json` | ~158 kB | COMMIT; derived sanitized evidence |
| `00_ad2_interface.kicad_sch` | ~101 kB | COMMIT; source design work in progress |

Python caches, top-level benchmark JSON, KiCad backups/session files, and logs
are also ignored.

## 11. License status

**No license selected.** The previous unsupported MIT metadata declaration was
removed. The owner should choose deliberately. MIT is simple/permissive;
Apache-2.0 adds an express patent grant. Hardware and documentation may warrant
separate CERN-OHL-S/CC licensing review. No license was added automatically.

## 12. Recommended GitHub repository description

> Reverse-engineering and FPGA compute-acceleration research using the Xilinx
> Spartan-6 inside a Digilent Analog Discovery 2.

## 13. Suggested GitHub topics

`fpga`, `spartan6`, `verilog`, `systemverilog`, `reverse-engineering`, `usb`,
`digital-design`, `hardware-acceleration`, `digilent`, `analog-discovery`,
`python`, `embedded-systems`

## 14. Exact first-commit recommendation

After adding a license and reviewing the already verified ignored set:

```text
feat: publish verified AD2 VectorAccel research baseline
```

Recommended pre-commit review:

```text
git status --short --ignored
git add .
git status --short
git diff --cached --check
git diff --cached --stat
```

Do not stage any `*.pcapng`, candidate `*.bin`, KiCad backup/session file,
`__pycache__`, `.pyc`, local log, or generated benchmark JSON.

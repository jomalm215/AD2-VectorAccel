# GitHub repository audit

Audit date: 2026-08-11. Scope: every project file present before and after the
publication pass, including ignored/private/generated artifacts and the later
verification virtual environment. No evidence file was deleted. Path globs
below are exhaustive for repeated generated families; named exceptions are
listed separately.

An empty project-local Git repository was initialized to verify ignore rules
and the initial publication set. No file was staged or committed.

## Classification key

| Classification | Meaning |
|---|---|
| PUBLIC | Appropriate for the first public commit |
| PUBLIC AFTER CLEANUP | Appropriate after the redaction/documentation change recorded here |
| PRIVATE / DO NOT COMMIT | Retain locally; excluded by `.gitignore` |
| GENERATED | Rebuildable machine/session output; excluded unless explicitly reviewed evidence |
| OBSOLETE | Historical snapshot retained with a supersession banner |
| UNKNOWN | Requires owner decision before commit |

## Root and automation

| Path | Classification | Reason | Action taken | Commit? |
|---|---|---|---|---:|
| `.gitignore` | PUBLIC | Publication boundary | Expanded for Python, EDA, KiCad, private USB evidence, editors, and OS files | YES |
| `.gitattributes` | PUBLIC | Stable text/binary handling | Added explicit line-ending and binary rules | YES |
| `.github/workflows/ci.yml` | PUBLIC | Hardware-independent CI | Added Python, synthetic parser, and Icarus jobs; not yet run on GitHub | YES |
| `README.md` | PUBLIC AFTER CLEANUP | Primary landing page | Rewritten; current/future status, safety, evidence, commands, references, and license status reconciled | YES |
| `SAFETY.md` | PUBLIC | Controlling safety boundary | Reviewed; no expansion of hardware authority | YES |
| `pyproject.toml` | PUBLIC AFTER CLEANUP | Host package metadata | Removed unsupported MIT declaration; declared zero runtime dependencies | YES |
| `tasks.cmd` | PUBLIC | Windows task entry point | Retained | YES |
| `tasks.ps1` | PUBLIC AFTER CLEANUP | Windows automation | Added private-data-free `test-usb-public` task | YES |
| `scripts/test_rtl.sh` | PUBLIC | Linux/CI RTL reproduction | Added M1/M2 Icarus compile/run and exact M2 PASS check | YES |

## Documentation and paper

| Path | Classification | Reason | Action taken | Commit? |
|---|---|---|---|---:|
| `docs/architecture.md` | PUBLIC AFTER CLEANUP | System/trust architecture | Rewritten with Mermaid diagrams and explicit current/future boundaries | YES |
| `docs/milestones.md` | PUBLIC AFTER CLEANUP | Project status | Rewritten to M0-M12 with pass criteria | YES |
| `docs/data-policy.md` | PUBLIC | Privacy/raw-data policy | Added capture/candidate hashes and reproduction method | YES |
| `docs/project-summary.md` | PUBLIC | Resume landing material | Added evidence-backed 1-2 page summary | YES |
| `docs/ad2-usb-transport-hypothesis.md` | PUBLIC | MPSSE evidence/unknowns | Reviewed; no local path or private identifier | YES |
| `docs/engineering-log.md` | PUBLIC AFTER CLEANUP | Chronological provenance | Removed personal filesystem location; retained historical evidence | YES |
| `docs/repository-audit.md` | OBSOLETE | Initial repository snapshot | Removed personal filesystem paths; retained as dated provenance | YES |
| `docs/reverse-engineering-plan.md` | PUBLIC | Safety-gated research plan | Reviewed | YES |
| `docs/usb-device-identification.md` | PUBLIC AFTER CLEANUP | Device identification evidence | Replaced unique serial with `<AD2_SERIAL_REDACTED>` | YES |
| `docs/usb-reverse-engineering.md` | PUBLIC AFTER CLEANUP | Passive methodology | Removed local tool path; documented public/local test split | YES |
| `docs/verification-plan.md` | PUBLIC AFTER CLEANUP | Verification contract | Added public synthetic versus private evidence suites | YES |
| `paper/ad2_vectoraccel.md` | PUBLIC AFTER CLEANUP | Technical paper draft | Confirmed M2/M4 status; added dock limitation; no physical-performance claim | YES |

## Host, RTL, simulation, benchmark, and USB sources

| Path | Classification | Reason | Action taken | Commit? |
|---|---|---|---|---:|
| `host/python/detect_ad2.py` | PUBLIC | Compatibility CLI wrapper | Reviewed | YES |
| `host/python/open_ad2.py` | PUBLIC | Compatibility CLI wrapper | Reviewed | YES |
| `host/python/vectoraccel/{__init__,cli,device,dwf_loader,errors,logging_utils}.py` | PUBLIC | Safe documented SDK package | Reviewed; standard install-path probes are not personal paths | YES |
| `host/python/tests/{__init__,test_device,test_dwf_loader}.py` | PUBLIC | Hardware-free mocks | Reviewed | YES |
| `rtl/dot_product_int8_comb.sv` | PUBLIC | M1 RTL | Reviewed | YES |
| `rtl/vectoraccel_m2.sv` | PUBLIC | M2 RTL | `timescale 1ns/1ps` already present; no functional change needed | YES |
| `simulation/{reference_model,test_reference_model}.py` | PUBLIC | Mathematical/cycle oracle | Reviewed | YES |
| `simulation/tb_dot_product_int8_comb.sv` | PUBLIC | M1 self-checking bench | Reviewed | YES |
| `simulation/tb_vectoraccel_m2.sv` | PUBLIC | M2 self-checking bench | Reviewed; exact CI PASS line retained | YES |
| `benchmarks/benchmark_dot_product.py` | PUBLIC | CPU-only baseline | Reviewed; explicitly not an AD2 result | YES |
| `benchmarks/README.md` | PUBLIC | Benchmark interpretation | Reviewed | YES |
| `tools/usb/*.py` | PUBLIC AFTER CLEANUP | Offline capture/MPSSE/UG380 tools | Publication redaction added to report generators; no live USB path | YES |
| `tools/usb/README.md` | PUBLIC AFTER CLEANUP | Tooling guide | Public/local test boundary documented | YES |
| `tools/usb/tests/*.py` | PUBLIC | Local evidence test source | Requires private hashes/files but contains no private payload or serial | YES |
| `tools/usb/tests_public/*.py` | PUBLIC | Synthetic public CI tests | Added; no captured manufacturer bytes | YES |

## Hardware

| Path | Classification | Reason | Action taken | Commit? |
|---|---|---|---|---:|
| `hardware/README.md` | PUBLIC AFTER CLEANUP | Hardware scope | Labeled dock as incomplete/not safe to build | YES |
| `hardware/vectoraccel_dock_rev_a/vectoraccel_dock_rev_a/vectoraccel_dock_rev_a.kicad_pro` | PUBLIC | KiCad project source | Reviewed; no personal Git credential values | YES |
| `hardware/vectoraccel_dock_rev_a/vectoraccel_dock_rev_a/vectoraccel_dock_rev_a.kicad_sch` | PUBLIC | Hierarchical schematic root | Reviewed | YES |
| `hardware/vectoraccel_dock_rev_a/vectoraccel_dock_rev_a/00_ad2_interface.kicad_sch` | PUBLIC | Early connector-level interface concept | Reviewed; external DIO names are not FPGA package pins | YES |
| `hardware/vectoraccel_dock_rev_a/vectoraccel_dock_rev_a/{01_power,02_memory,03_user_IO,04_UART,05_expansion}.kicad_sch` | PUBLIC | Valid but empty hierarchy placeholders | Retained and documented as incomplete | YES |
| `hardware/vectoraccel_dock_rev_a/vectoraccel_dock_rev_a/vectoraccel_dock_rev_a.kicad_pcb` | PUBLIC | Empty PCB source placeholder | Retained and documented as unrouted/unreviewed | YES |
| `hardware/**/vectoraccel_dock_rev_a.kicad_prl` | GENERATED | KiCad local UI/session state | Ignored | NO |
| `hardware/**/*-backups/*.zip` | GENERATED | KiCad automatic backups | Ignored; retained locally | NO |
| `hardware/**/_autosave-*`, `hardware/**/*lck`, `hardware/**/#auto_saved_files#` | PRIVATE / DO NOT COMMIT | May expose hostname, username, absolute paths, or transient edits | Ignore rules added; transient files were present during initial audit | NO |

## Reports and evidence

| Path | Classification | Reason | Action taken | Commit? |
|---|---|---|---|---:|
| `reports/README.md` | PUBLIC AFTER CLEANUP | Report policy | Rewritten to distinguish reviewed evidence from generated/private artifacts | YES |
| `reports/rtl/m2_audit.md` | PUBLIC | Current M2 status/provenance | Retained | YES |
| `reports/rtl/m2_hdl_sim.txt` | PUBLIC | External Icarus transcript | Retained with hash/provenance caveat | YES |
| `reports/rtl/m2_hdl_simulation.png` | PUBLIC | Visual EDA evidence | Visually checked; no account, hostname, username, or device identifier visible | YES |
| `reports/usb/*.md` | PUBLIC AFTER CLEANUP | Human-readable derived evidence | Serial/timestamp/interface fields sanitized where applicable | YES |
| `reports/usb/*.csv` | PUBLIC AFTER CLEANUP | Derived tables/ledgers | Capture summary and frame timestamps sanitized | YES |
| `reports/usb/*.json` | PUBLIC AFTER CLEANUP | Reproducible derived evidence | Contains hashes/structure, not FDRI payload; timestamps sanitized where applicable | YES |
| `reports/usb/candidates/*.json` | PUBLIC | Candidate metadata/hashes | Retained without manufacturer payload | YES |
| `reports/usb/streams02/streams.json`, `reports/usb/streams03/streams.json` | PUBLIC | Derived stream metadata | Retained; no device serial found | YES |
| `reports/usb/candidates/*.bin` | PRIVATE / DO NOT COMMIT | Recovered manufacturer configuration representations | Ignored; retained locally | NO |
| `reports/verification-2026-08-10.md`, `reports/verification-2026-08-10-m3.md` | OBSOLETE | Accurate dated pre-M2-evidence snapshots | Added supersession banners; retain for provenance | YES |
| `reports/verification-2026-08-11-m45.md` | PUBLIC | Current M4.5 verification snapshot | Reviewed | YES |
| `reports/cpu_baseline*.json` | GENERATED | Machine/time-dependent benchmark output | Already ignored at `reports/*.json`; Markdown evidence retains interpretation | NO |

## Private captures, logs, and generated caches

| Path | Classification | Reason | Action taken | Commit? |
|---|---|---|---|---:|
| `usb-captures/README.md` | PUBLIC | Explains absent local evidence | Added | YES |
| `usb-captures/**/*.pcap`, `usb-captures/**/*.pcapng` | PRIVATE / DO NOT COMMIT | Unique device serial, absolute timestamps, capture metadata, complete traffic | Ignored; six files retained locally | NO |
| `logs/README.md` | PUBLIC | Local-log policy | Retained | YES |
| `logs/*.jsonl` | PRIVATE / DO NOT COMMIT | May contain local device serial and operation history | Ignored; current file is empty | NO |
| `**/__pycache__/**`, `*.pyc` | GENERATED | Interpreter caches include absolute source paths | Ignored | NO |
| `.venv/**` | GENERATED | Local packaging-verification environment with machine paths and installed tools | Ignored | NO |

## Unknowns and deletions

- **UNKNOWN files:** none after this pass.
- **Deleted files:** none.
- Raw evidence and KiCad backup/session state remain on disk; publication
  control is implemented through `.gitignore`, not destructive cleanup.
- Final Git inventory: 0 tracked, 108 publishable untracked files, and 940
  ignored generated/private files (the ignored count is dominated by `.venv`).

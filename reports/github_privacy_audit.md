# GitHub privacy audit

Audit date: 2026-08-11. The scan covered source, documentation, reports,
hardware files, generated caches, raw captures, and reconstructed binaries.

## Findings and actions

| Finding | Location(s) | Risk | Action |
|---|---|---|---|
| Unique AD2 serial | Raw PCAPNG files; formerly `docs/usb-device-identification.md` and `reports/usb/capture_summary.{md,csv}` | Identifies a physical unit | Public files now use `<AD2_SERIAL_REDACTED>`; raw captures ignored |
| Windows username and hostname | KiCad lock/autosave state observed during initial audit | Personal machine metadata | KiCad lock, autosave, marker, backup, and `.kicad_prl` files ignored |
| Personal workspace path | KiCad autosave marker and Python bytecode; formerly initial audit prose | Exposes username/workspace | Generated artifacts ignored; public prose generalized |
| Absolute capture timestamps | Raw captures and formerly generated capture/transport JSON/CSV/Markdown | Host activity metadata | Public report generators now emit `<CAPTURE_TIMESTAMP_REDACTED>` while preserving relative timing |
| USBPcap interface identifier | Raw captures and formerly capture summary | Local capture topology | Public summary emits `<USB_CAPTURE_INTERFACE_REDACTED>` |
| Local tool installation paths | Historical documentation | Machine-specific but not secret | Personal paths removed; code retains only standard Windows discovery locations |
| EDA screenshot | `reports/rtl/m2_hdl_simulation.png` | Could expose an account/UI identity | Visually inspected; no account name, hostname, serial, or personal path visible |
| Local operation logs | `logs/*.jsonl` | May contain device serial/operations | Ignored; current log is empty |

## Negative findings

No public text file contains:

- the observed physical AD2 serial;
- the observed workstation hostname or username;
- a person-specific Windows home-directory path;
- a local-file URI;
- a MAC address or private/local IP address identified as host metadata; or
- an absolute local Markdown link.

The source code contains standard Windows install-path probes for DWF and
Wireshark. These are portable discovery defaults, not paths to a person-specific
directory, and were retained.

## Raw evidence decision

Six PCAPNG files and three reconstructed manufacturer configuration binaries
are **PRIVATE / DO NOT COMMIT**. They were not deleted. Public hashes and
reproduction steps are in `docs/data-policy.md`.

## Redaction policy

Redactions are explicit placeholders, not silent omission. Analytical fields
needed for review—relative timing, frame numbers, endpoint, transfer shape,
packet counts, hashes, IDCODE, and decoded events—remain available.

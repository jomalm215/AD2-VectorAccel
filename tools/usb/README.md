# Offline USB analysis tools

These scripts read PCAP/PCAPNG files only. They cannot capture live traffic or
send USB transfers. TShark is discovered from `TSHARK_PATH`, `PATH`, or the
standard Wireshark installation directories on Windows.

Run `python tools/usb/<tool>.py --help` for individual options or use:

```powershell
.\tasks.cmd test-usb
.\tasks.cmd analyze-usb
```

Generated binary candidates are observations reconstructed from captures. Do
not replay them to any device.

Public CI runs `tests_public/`, whose packet constructions are synthetic and
contain no captured configuration data. `tests/` is the local evidence suite;
it requires private captures matching the hashes in `docs/data-policy.md`.

M4/M4.5 adds strictly offline tools:

- `cold_warm_cold_analysis.py` reproduces the 02/04/05/06 state comparison,
  raw and normalized equality checks, timing/endpoint evidence, and reports.
- `parse_spartan6_config.py` removes the observed AD2 transfer envelope with a
  byte-accounting ledger and parses the normalized 16-bit stream using only
  AMD/Xilinx UG380 v2.11 packet, register, command, IDCODE, and CRC definitions.
- `spartan6_decoder_reference.py` independently decodes the already normalized,
  bit-reversed stream without importing or reusing the primary parser.
- `cross_validate_spartan6.py` compares the two decoder summaries and emits a
  field-by-field PASS/FAIL report.
- `analyze_transport_frames.py` records all 57 FTDI MPSSE frames, exact
  configuration offsets, timing statistics, and a 288-row removal ledger.

The generated `spartan6_config_events` report is a decoder artifact, not a
replay recipe. Neither tool imports a USB library or has any live-device path.

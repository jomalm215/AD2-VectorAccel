# Data and publication policy

## Public/private boundary

The project publishes source code, sanitized derived reports, hashes, packet
statistics, methods, and small synthetic test constructions. It does not
publish raw USB captures or recovered manufacturer FPGA configuration bytes.

This is both a privacy and responsible-publication decision. PCAPNG files
contain a unique AD2 serial string, absolute capture timestamps, local capture
interface metadata, and complete normal device traffic. Recovered candidates
contain Digilent's factory FPGA configuration data. Neither is necessary for a
reader to understand the method or run public CI.

`.gitignore` excludes these artifacts without deleting the owner's local copy.

## Private raw evidence inventory

| Local file | SHA-256 |
|---|---|
| `usb-captures/baseline/01_enumeration_only.pcapng` | `01d64ceadf19d8c5b4f210d476c2cba6e59144137330d9662ebbd1ccce68fcbf` |
| `usb-captures/baseline/02_waveforms_device_open.pcapng` | `9b749bbf13d578270529687ebf3d83bade8ed11fed29e5622cc50ef9a8987cf4` |
| `usb-captures/baseline/03_waveforms_device_open_repeat.pcapng` | `1832749d2a65e6c68b970faf9e750003cdf39aa50b5e4b44778847f649f46da5` |
| `usb-captures/baseline/04_cold_open_A.pcapng` | `913eda6806329eed8e6dd16b2f3c1726a6af461557fa78c0f901c0634efb87a9` |
| `usb-captures/baseline/05_warm_reopen.pcapng` | `80474500ec4e976fc2a4b227bfe8f045736845a1e18c4247632e662ae8e2acd5` |
| `usb-captures/baseline/06_cold_open_B.pcapng` | `f3c9bb68c0e7c405f6dc53acf61489733c611ad69b2994ba3146f027db1c08a8` |

## Private reconstructed evidence inventory

| Representation | Bytes | SHA-256 |
|---|---:|---|
| Raw Candidate 001 | 463373 | `dc72b0473edf4c39cfc97e381ac09fc69f3830d1c73357fdda3a8e5af0de6426` |
| MPSSE byte-clock data | 463085 | `2cbef8b07f4492d985a84bd925d977dd2175d47f082e7cc5f6e3806b38f96cfb` |
| Per-byte bit-reversed configuration representation | 463085 | `44eaf1d1a51a32b92676b9c7d14991d7e792040fa0b255f8565e9cd7795b0ecc` |

These hashes support local verification and independent reproduction; they do
not authorize replay or redistribution of the underlying bytes.

## Public evidence retained

- capture hashes, packet counts, endpoints, transfer sizes, and relative timing;
- cold/warm/cold comparison and equality results;
- complete ordered packet/event summaries without FDRI payload bytes;
- MPSSE framing and 288-byte removal ledger;
- primary/reference parser comparison;
- source code for offline analysis; and
- in-memory synthetic parser tests containing no captured configuration data.

Public report generators replace unique serial strings, absolute timestamps,
and capture-interface identifiers with explicit `<..._REDACTED>` placeholders.

## Reproducing the passive experiment

Another AD2 owner can reproduce the method without receiving these files:

1. Read [SAFETY.md](../SAFETY.md) and use normal WaveForms behavior only.
2. Start a passive USBPcap/Wireshark capture before a cold device connection.
3. Open the device normally in WaveForms; stop and save the capture.
4. Repeat a powered close/reopen capture and a second cold capture.
5. Keep raw captures private and record their SHA-256 values.
6. Run `tasks.cmd analyze-usb` locally with the expected baseline filenames.
7. Compare derived counts/hashes and review redacted reports before publication.

No undocumented transfer, replay, custom bitstream, EEPROM/calibration change,
or WaveForms installation modification is part of this reproduction.

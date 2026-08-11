# Safety policy

This repository is intentionally limited to reversible host research and RTL
simulation. The connected Analog Discovery 2 remains on its factory FPGA image.

## Prohibited actions

- Do not modify EEPROM contents, calibration, or device identity.
- Do not use FT_Prog or equivalent EEPROM utilities.
- Do not program or flash a custom FPGA bitstream.
- Do not change WaveForms installation files.
- Do not issue undocumented device writes or replay USB traffic.
- Do not infer or publish FPGA package-pin mappings as fact.
- Do not perform an irreversible hardware or software change.

## Currently allowed hardware interaction

Host software may call only the documented WaveForms SDK functions needed to
load the runtime, query its version, enumerate device metadata/opened state,
open a session, and close that session. The package deliberately does not bind
analog-output, digital-output, calibration, device-configuration, EEPROM, or
FPGA-programming calls.

The `device-info` smoke test opens the first device whose SDK model name
contains `Analog Discovery 2`, then immediately closes it in a context manager.
Opening a device is not permission to enable an instrument or output.

Existing PCAP/PCAPNG files may be analyzed entirely offline. Reconstructed
payloads and derived candidate binaries are research artifacts only: do not
replay them, send undocumented control transfers, fuzz USB, or use them to
program the FPGA. Passive evidence does not expand the hardware boundary.

## Stop conditions

Stop and review before any experiment that requires a pin assignment, output
enable, undocumented protocol, firmware/bitstream operation, calibration write,
or modification outside this repository. A future activity must have a written
test plan, rollback argument, and explicit approval before crossing the current
boundary.

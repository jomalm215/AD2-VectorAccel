# Hardware boundary

The target is a Digilent Analog Discovery 2 containing a Xilinx Spartan-6
XC6SLX16 FPGA. This repository contains no package-pin assumptions, FPGA board
constraints, EEPROM images, calibration data, programming utility, or FPGA
bitstream.

`vectoraccel_dock_rev_a/` is an **in-progress KiCad architecture**, not a
manufacturing release. Its hierarchy names AD2 interface, power, memory, user
I/O, UART, and expansion sheets. Only early interface work exists; the other
sheets and PCB are placeholders. No ERC/DRC, layout, BOM, electrical review,
assembly, or hardware validation has been completed.

Signal names such as `DIO0` refer to documented external AD2 connector signals,
not inferred FPGA package pins. Do not build or connect the dock based on the
current files.

## License

Software in this repository is licensed under the Apache License 2.0.

Hardware design files and documentation may be subject to separate licensing
as the project develops. See the relevant directories for details.
# USB device identification

## Result

The Analog Discovery 2 candidate is USB bus 1, device address 4 in each of the
three supplied captures. The address happened to remain stable, but the tools
identify the node independently in every file; USB addresses must not be
assumed stable between sessions.

## Observed evidence

1. The device descriptor at capture-local node `1.4` reports VID:PID
   `0403:6014`, decoded by Wireshark as an FTDI FT232H interface.
2. Its configuration descriptor exposes bulk IN endpoint `0x81` and bulk OUT
   endpoint `0x02`, each with a reported 512-byte maximum packet size.
3. Paired responses to repeated vendor-specific IN request `0x90` contain the
   ASCII string `Analog Discovery 2`, the UTF-16LE strings `Digilent` and
   `Digilent USB Device`, and serial string `<AD2_SERIAL_REDACTED>`.
4. The same strings and node appear in enumeration-only capture 01 and both
   WaveForms-open captures. Captures 02 and 03 have identical 258-byte paired
   response streams (SHA-256
   `f21f63e0581865bc51ef831922d799784ccc2edc8fd9c08433fe087ddaf28be1`).
   Capture 01's 256-byte stream is exactly the suffix after the first two bytes
   of that stream.
5. Only this node begins the expected heavy bidirectional activity when
   WaveForms opens.

The strings were reconstructed from already-recorded control responses by IRP
ID. No control request was sent by this project.

## Classification

**OBSERVED:** Node `1.4` has VID:PID `0403:6014`, the endpoint topology above,
and recorded payload text naming Analog Discovery 2/Digilent.

**INFERRED (high confidence):** Node `1.4` is the captured Analog Discovery 2.
The product string is substantially stronger evidence than VID:PID alone,
because an FT232H identifier is not unique to AD2 hardware.

**UNKNOWN:** The captures do not include ordinary USB string-descriptor
responses for manufacturer/product/serial. The strings instead occur in the
vendor-response data. This analysis does not assign undocumented semantics to
request `0x90` beyond reporting its decoded request value and responses.

## Capture-interface discrepancy

`docs/engineering-log.md` originally said the root hub was `USBPcap3`, while
all three PCAPNG files record interface `\\.\USBPcap1` and USB bus ID 1. The
capture contents are the authoritative observation for this analysis; why the
operator note differs is unknown.

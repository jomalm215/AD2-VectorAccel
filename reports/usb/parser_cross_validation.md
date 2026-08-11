# Spartan-6 parser cross-validation

> **Safety:** Offline decoding only. This result is not replay authorization.

**Result: PASS**

Both implementations use packet definitions from [AMD/Xilinx UG380 v2.11](https://docs.amd.com/v/u/en-US/ug380). The reference decoder has separate constants and cursor/control logic and does not import the primary parser.

| Field | Primary parser | Reference decoder | Agreement |
|---|---|---|---|
| sync offset | `16` | `16` | PASS |
| valid Type-1 packets | `437` | `437` | PASS |
| valid Type-2 packets | `72` | `72` | PASS |
| AUTO CRC values | `72` | `72` | PASS |
| IDCODE | `"0x04002093"` | `"0x04002093"` | PASS |
| XC6SLX16 masked match | `true` | `true` | PASS |
| FLR | `1072` | `1072` | PASS |
| FAR write packets | `165` | `165` | PASS |
| total FDRI words | `229938` | `229938` | PASS |
| command sequence | `["RCRC","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","WCFG","GRESTORE","LFRM","GRESTORE","START","DESYNC"]` | `["RCRC","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","MFW","WCFG","WCFG","GRESTORE","LFRM","GRESTORE","START","DESYNC"]` | PASS |
| final DESYNC packet offset | `463054` | `463054` | PASS |
| parsed-through offset | `463084` | `463084` | PASS |

## Evidence classification

- **OBSERVED:** The two programs independently produced the values above from the same normalized, bit-reversed bytes.
- **INFERRED:** Agreement substantially reduces implementation-specific parsing risk; it does not prove transport replay semantics.
- **UNKNOWN:** The captured image's proprietary design intent and all undocumented session state remain unknown.

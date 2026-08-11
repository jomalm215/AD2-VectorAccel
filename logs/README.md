# Local operation logs

`vectoraccel device-info` writes JSON Lines records to `vectoraccel.jsonl`.
Each record has a UTC timestamp, SDK version, device model, serial, operation,
PASS/FAIL status, and structured exception information when relevant. JSONL
logs are intentionally ignored by Git because serial numbers are local device
identifiers.


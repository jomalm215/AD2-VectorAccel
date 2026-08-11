# Private USB capture workspace

Raw `*.pcap` and `*.pcapng` files in this directory are intentionally ignored.
They can contain device identifiers, host/capture metadata, and complete normal
device traffic. Do not publish them by default.

Hashes and reproduction guidance are recorded in
[`docs/data-policy.md`](../docs/data-policy.md). Public CI uses only small
synthetic in-memory parser fixtures and does not require this directory's raw
evidence.

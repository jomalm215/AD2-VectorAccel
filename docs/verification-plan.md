# Verification plan

## Mathematical contract

For signed INT8 vectors `a` and `b` of length 16:

```text
result = sum(a[i] * b[i]) for i = 0..15
```

One product ranges from -16256 (`-128 * 127`) through +16384 (`-128 * -128`).
The 16-lane result ranges from -260096 through +262144, which fits signed 20
bits. Verification compares exact integer values; overflow or saturation is not
part of the contract.

## Coverage matrix

| Requirement | Python oracle | M1 bench | M2 bench |
|---|---:|---:|---:|
| Directed positive (`816`) | Yes | Yes | Yes |
| Negative values (`-96`) | Yes | Yes | Yes |
| Zero vectors | Yes | Yes | Yes |
| INT8 extremes (`258064`, `-260096`, `262144`) | Yes | Yes | Yes |
| Seeded randomized vectors | 1,000 math / 1,000 M2 | 500 | 1,000 |
| Accepted-start/busy handshake | Yes | N/A | Yes |
| Start while busy ignored | Yes | N/A | Yes |
| Reset from idle and busy | Yes | N/A | Yes |
| One-cycle `result_valid` | Yes | N/A | Yes |
| 16-work-cycle result timing | Yes | N/A | Yes |

## Local execution

```powershell
.\tasks.cmd test-rtl
```

The task always runs the Python oracle suite. If `iverilog` and `vvp` are on
`PATH`, it then compiles with `-g2012` and executes both SystemVerilog benches.
If they are absent, the task prints an explicit HDL simulation warning; the
Python pass must not be reported as an M1/M2 RTL pass.

## EDA Playground fallback

Use a SystemVerilog 2012-capable simulator. For M1, place
`rtl/dot_product_int8_comb.sv` and
`simulation/tb_dot_product_int8_comb.sv` in the design/testbench panes and set
the top to `tb_dot_product_int8_comb`. Repeat for M2 with
`rtl/vectoraccel_m2.sv`, `simulation/tb_vectoraccel_m2.sv`, and top
`tb_vectoraccel_m2`. Preserve the tool/version, source commit or archive hash,
complete console transcript, and PASS line.

## Promotion rule

M2 may be called passed only if its SystemVerilog bench compiles and reaches its
final PASS message with no `$fatal`, using the checked-in RTL and testbench.
Python model results, source inspection, or historical recollection are not
substitutes.

The retained 2026-08-11 Icarus Verilog 12.0 transcript satisfies the behavioral
portion of this rule: 1,009 completed cases, including 1,000 randomized cases,
and no `$fatal`. Its transcript/screenshot are internally consistent with the
checked-in line locations but not cryptographically bound to the source files;
a pinned local/CI rerun remains the preferred provenance improvement.

## Offline USB tooling verification

`tasks.cmd test-usb-public` executes five small synthetic grammar/accounting
tests that contain no captured manufacturer configuration bytes and require no
private PCAPNG files. This is the USB/parser suite used by public CI.

`tasks.cmd test-usb` is the local evidence suite and executes tests against the
recorded captures themselves; no fabricated protocol fixture is used for its
evidence claims. The suite locks capture SHA-256 values,
packet/candidate-node counts, identity-string recovery, endpoint/direction
grouping, deterministic stream reconstruction, reproducible capture alignment,
and candidate payload SHA-256/absence from the repeat capture.

M4.5 additionally requires independent primary/reference decoder agreement,
exact 288-byte MPSSE removal accounting, exact cold-stream equality, and
deterministic rejection of eleven in-memory malformed variants. Mutations are
never written as candidate binaries and no USB transmit path exists.

Generated reports are reproducible only for the exact capture hashes recorded
in `reports/usb/capture_summary.md` and tshark 4.6.7. A dissector-version change
requires review rather than silently promoting altered results.

Public CI validates parser mechanics and both independent implementations; it
does not reproduce the private-capture evidence. The latter remains locally
reproducible by an owner with captures matching `docs/data-policy.md`.

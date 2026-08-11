# M2 clocked accelerator audit

## Datapath and control

- Sixteen signed INT8 lanes are packed lane 0 first in two 128-bit inputs.
- Each selected lane is explicitly sign-extended from 8 to 16 bits; each
  signed 16-bit product is explicitly sign-extended to the signed 20-bit
  accumulator/result width.
- The exact result range is -260096 through +262144, so 20 bits are sufficient.
- An idle `start` at edge N latches both vectors and asserts `busy`; completion
  is at edge N+16. `result_valid` pulses for one cycle as `busy` clears.
- `start` is ignored while busy. A new transaction can be accepted on the next
  edge after completion. Synchronous active-low reset cancels in-flight work.

## Verification assets

The SystemVerilog bench contains six directed results (`816`, `-96`, `0`,
`258064`, `-260096`, `262144`), 1,000 deterministic random vectors, an
independent signed calculation, exact latency/continuous-busy checks,
one-cycle-valid checking, idle and busy reset, input mutation/start while busy,
and consecutive transactions.

An externally retained Icarus Verilog 12.0 run dated 2026-08-11 compiled with
`-Wall -g2012` and ended with:

```text
M2 PASS: 1009 completed cases (1000 randomized) plus reset, busy/start, and consecutive checks
```

The only diagnostics were a missing explicit design timescale warning and
Icarus notices that constant selects in `always_*` sensitivity are treated as
all bits. The run reached `$finish` and contains no `$fatal`.

Evidence hashes:

| Artifact | SHA-256 |
|---|---|
| `reports/rtl/m2_hdl_sim.txt` | `75563d9c2e6cb3eef2482ef07ac8d4da151aa59c155b5ebabac0dad52c43a616` |
| `reports/rtl/m2_hdl_simulation.png` | `e6df6119c7335d6c9ebe46b5ed42bcf3ead2c8af78dfd5876b6752d3a54a159f` |
| `rtl/vectoraccel_m2.sv` | `c039ff2cb47b55351a3177b1434b0370257cde561d62947d4fedf4e93bad09bd` |
| `simulation/tb_vectoraccel_m2.sv` | `a87d5f2011e4bb09628c2b1aed3765713444d0a83a05b6bb4b5c58d14f838b4b` |

The transcript/screenshot line locations and final text are internally
consistent with the checked-in sources. Because the evidence is not
cryptographically bound to the exact uploaded source panes, a pinned local/CI
rerun remains desirable.

Publication cleanup removed two trailing spaces from the transcript command
line only. The locally received byte-for-byte artifact had SHA-256
`5177f986feb937e0940c63daeb661c258785191fb93ed46fcfa9c015f072f8c5`;
its command, diagnostics, PASS line, and simulator output are otherwise
unchanged.

Python cycle/math reference suite: 8/8 PASS. It is supporting evidence only,
not the reason for promotion.

## Status

**M2: PASS on retained external HDL simulation evidence, with provenance caveat.**

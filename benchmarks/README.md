# Benchmarks

`benchmark_dot_product.py` is a deterministic CPU/Python baseline for a
16-element signed INT8 dot product. It is infrastructure validation, not an
AD2 acceleration result. The report includes the seed, input-corpus hash,
runtime, Python/platform information, and checksum.

Run from the repository root:

```powershell
.\tasks.cmd benchmark
```

Future hardware benchmarks must report transfer setup separately from steady
state throughput and must retain the same deterministic input corpus.

# Generated and reviewed reports

Reproducible benchmark commands write machine-readable JSON results at the
top level of this directory. Those environment-specific JSON files are ignored;
record any result promoted to project evidence in a reviewed Markdown report
with its command and environment.

`reports/usb/` contains reviewed, sanitized passive-analysis outputs tied to
immutable capture SHA-256 values. Its JSON/CSV/Markdown evidence is intended
for publication after privacy scanning. Candidate `*.bin` files are retained
locally, ignored by Git, and must never be replayed or redistributed by default.

`reports/rtl/` retains the M2 external HDL transcript, screenshot, and an audit
that states the evidence and provenance limitation explicitly.

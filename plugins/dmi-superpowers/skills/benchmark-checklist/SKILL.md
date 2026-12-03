---
name: benchmark-checklist
description: Use when a performance, latency, memory, or throughput claim is being made, compared, or reported — a diff that is claimed to be faster, a new hot path, a measurement you are about to trust
---

# Benchmark Checklist

## Overview

A number from one run is not evidence. This skill turns a performance claim into a small, reproducible comparison: baseline against treatment, on the same machine, same inputs, same protocol, with the run count, the spread, and the limiter attached to the number.

## Before You Measure

- Name the decision the number would change, and the noise floor (what spread would make the difference uninterpretable).
- Name the input, the workload, the machine, and the metric. If you cannot, stop and ask.
- Write down the current number's source, and the command that produces it.

## Measure

1. Capture the baseline: the same command, the same inputs, the worst realistic warm state, on the same machine.
2. Capture the treatment: same command, same inputs, same environment, after the change.
3. Record how many runs, the median and the spread, and the limiter (the resource or code path that bounds the result).
4. For memory, record peak, not average, and capture the heap or equivalent at the same point.

## Judgment

- If the run-to-run spread is larger than the effect, the number is noise. Stop. Write that down.
- Name what else the number could be measuring (errors, skipped or cached work, a code path that never ran, an untuned side) and rule out each one with evidence.
- Keep the run count, the spread, and the limiter with the number wherever it appears: PR, README, chart, or report.

## What to Hand Back

| Metric | Baseline | Treatment | Runs | Spread | Limiter |
| --- | --- | --- | --- | --- | --- |
| ... | ... | ... | n | ... | ... |

Plus: whether the spread is smaller than the effect, and the decision the number informs.

## Common Mistakes

- Comparing a cold run to a warm run
- One run, then "it is faster"
- Reporting an average of a spread that contains an outlier without naming it
- Claiming a limiter from code-reading alone — a profile or counters, taken during a run, or it is a guess

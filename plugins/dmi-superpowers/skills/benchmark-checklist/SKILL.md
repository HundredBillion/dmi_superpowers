---
name: benchmark-checklist
description: Use when measuring, verifying, interpreting, or reporting a performance claim about speed, latency, memory, or throughput
---

# Benchmark Checklist

## Overview

A number from one run is not evidence. This skill turns a performance claim into a small, reproducible comparison: baseline against treatment, on the same machine, same inputs, same protocol, with the run count, the spread, and the limiter attached to the number.

For a performance claim, use this checklist as the verification and reporting procedure. Reuse the same evidence for completion checks.

## Before You Measure

- Name the decision, the result that would change it, and the noise floor (what spread would make the difference uninterpretable).
- Name the input, the workload, the machine, and the metric. If you cannot, stop and ask.
- Write down the current number's source, and the command that produces it.

## Measure

1. Capture the baseline with the same command, inputs, machine, and cache state planned for the treatment. If cold and warm behavior matter, compare each state separately.
2. Capture the treatment: same command, same inputs, same environment, after the change.
3. Run both variants multiple times. Check that both completed equivalent work. Record the run count, median, and spread.
4. For memory, record peak, not average, and capture the heap or equivalent at the same point.

## Judgment

- If the run-to-run spread is larger than the effect, report that the runs cannot establish the claimed change. Stop measuring unless another run could change the decision.
- Name what else the number could be measuring (errors, skipped or cached work, a code path that never ran, an untuned side) and rule out each one with evidence.
- If the decision depends on what limits the result, use a profile or runtime counters to identify the bottleneck. Otherwise, use existing measurements and mark the limiter unknown if the evidence cannot establish it.
- Keep the run count, spread, and known limiter with the number wherever it appears.

## What to Hand Back

| Metric | Baseline | Treatment | Runs | Spread | Limiter |
| --- | --- | --- | --- | --- | --- |
| ... | ... | ... | n | ... | ... |

State the verdict on the original claim and the decision the evidence supports. If conditions cannot be matched, explain which mismatch prevents a verdict.

## Common Mistakes

- Comparing a cold run to a warm run
- One run, then "it is faster"
- Reporting an average of a spread that contains an outlier without naming it
- Claiming a limiter from code-reading alone — a profile or counters, taken during a run, or it is a guess

---
name: explain-the-number
description: Use before measuring, trusting, reporting, or acting on a number — a speedup, a regression, a throughput, a latency, an eval result
---

# Explain the Number

## Overview

A number is a hypothesis, not a fact. Before you trust, report, or act on it, find what it is actually measuring and rule out what it is not.

## Steps

1. Write the decision before you run. Name the result that would change it, and the noise floor.
2. Ask "why not double?" — name the resource or code path that bounds the result, from a profile or counters taken during a run. A guess from reading code is not a limiter.
3. List what else the number could be measuring (errors, skipped or cached work, a code path that never ran, an untuned side, noise, a piece too small to matter) and rule out each one with evidence.
4. Keep the run count, the spread, and the limiter with the number.
5. Stop when the run-to-run spread is larger than the effect.

## What to Hand Back

| Number | Limits | Spread | Runs | Rules out | Decision |
| --- | --- | --- | --- | --- | --- |
| ... | ... | ... | n | ... | ... |

## Iron Law

Do not report a number without its spread, its run count, and what could be bounding it. A number without those is not a measurement.

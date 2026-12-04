---
name: verify-this
description: Use when a specific functional behavior or fix needs proof, such as a regression that should now pass or a workflow that should work end to end
---

# Verify This

## Overview

Verification is not a recap. It proves or disproves a specific claim with repeatable evidence and returns one of three verdicts. If you cannot restate the claim falsifiably, the claim is not ready to verify.

Use `benchmark-checklist` for claims about speed, latency, throughput, or memory consumption.

## Workflow

1. Restate the claim in falsifiable form: condition, metric, threshold.
2. Pick the smallest local surface that can disprove it.
3. Capture the baseline from the old state: merge base, parent commit, failing branch, or the current broken repro.
4. Capture the treatment from the changed state: the same command, the same data, the same warm state, the same environment.
5. Compare raw artifacts: numbers, screenshots, transcripts, HTTP responses, profiles, heap snapshots, or test output.
6. Return exactly one verdict: `VERIFIED`, `NOT VERIFIED`, or `INCONCLUSIVE`.

## Local Surfaces

- Code behavior: focused unit or integration test, or a minimal repro script.
- CLI/TUI behavior: terminal transcript or demo recording.
- API behavior: local HTTP/RPC request and response diff.

## What to Hand Back

| Claim | Baseline | Treatment | Verdict | Evidence |
| --- | --- | --- | --- | --- |
| ... | ... | ... | VERIFIED / NOT VERIFIED / INCONCLUSIVE | raw artifact |

An `INCONCLUSIVE` is an honest answer. It means the claim is unproven, not that the claim is true.

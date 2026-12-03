---
name: verify-this
description: Use when a specific claim needs proof — "did this fix it", "prove it works", "is this actually fast", "did the fix hold across the whole path"
---

# Verify This

## Overview

Verification is not a recap. It proves or disproves a specific claim with repeatable evidence and returns one of three verdicts. If you cannot restate the claim falsifiably, the claim is not ready to verify.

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
- Performance: same-machine baseline and treatment timings.
- Memory: heap snapshots before and after the suspected operation.

## What to Hand Back

| Claim | Baseline | Treatment | Verdict | Evidence |
| --- | --- | --- | --- | --- |
| ... | ... | ... | VERIFIED / NOT VERIFIED / INCONCLUSIVE | raw artifact |

An `INCONCLUSIVE` is an honest answer. It means the claim is unproven, not that the claim is true.

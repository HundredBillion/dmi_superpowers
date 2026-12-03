---
name: interrogate
description: Use when a change needs a hard adversarial review before merge — a subtle bug you do not trust, an ambitious refactor, a risky diff, or a "is this actually right?" check
---

# Interrogate

## Overview

Fresh eyes do not find what the author already stopped looking for. This skill runs an adversarial review: enumerate what would falsify the work, dispatch independent reviewers (or self-review in a fresh context if subagents are unavailable), require findings to be proven by a run, and hand back a disagreement table instead of a verdict.

## The Break-List

Before anything else, write down everything that would prove the work wrong:

- every assumption the change makes about inputs, environment, or neighbors,
- every edge the implementation could silently drop (empty, huge, concurrent, reordered, half-finished),
- every claim the diff makes that nothing checks ("handles retries", "idempotent", "does not regress"),
- anything a prior review pass could have missed.

A break-list that is not written down is a wish. Enumerate it before reading the code.

## Run the Review

Dispatch one independent reviewer per break-list item (or per risk cluster). When subagents are unavailable, do the review in a fresh context: re-read the diff and the break-list, not the authoring transcript.

Each reviewer:

1. Holds only the diff, the break-list item, and the surrounding code.
2. Tries to refute the item by running the real code (a script, a test, a command that fails loudly if it is wrong).
3. Reports exactly one of: `PROVEN` (with the run and the failure it surfaced), `CLEARED` (with how), or `UNKNOWABLE` (with what is missing).

**A finding that is not run-proven is not a finding.** A plausible-looking bug that no run confirmed is a hypothesis, and it is labeled as one.

## Hand-Back

| Break-list item | Verdict | Proof / reason |
| --- | --- | --- |
| ... | PROVEN / CLEARED / UNKNOWABLE | run output or stated reason |

Then:

- the findings (only run-proven ones), ordered by severity,
- the unproven hypotheses, labeled as unproven,
- the disagreement table if multiple reviewers disagreed,
- what to re-run before merging.

## Iron Law

Do not report "looks correct" or a clean bill of health from a read-through. The review is a list of falsification attempts with runs attached. If no break-list item was proven to fail and none could be, the honest answer is `UNKNOWABLE`, not `CLEAN`.

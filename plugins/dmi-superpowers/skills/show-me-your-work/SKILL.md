---
name: show-me-your-work
description: Use when an agent must report what it did and what is verified — before claiming done, before opening a PR, or when the next person needs to trust the result
---

# Show Me Your Work

## Overview

A completion claim is a promise, not a fact. This skill makes the promise auditable: every claim gets a re-run, a read, or a test attached to it, and the claims that cannot be attached are labeled as unverified.

## The Ledger

Keep one row per claim, in the format:

| # | Claim | Evidence | Confidence | Status |
| --- | --- | --- | --- | --- |
| 1 | "tests pass" | fresh `make test` output, exit 0 | high | verified |

- Evidence is a re-run, a readback, a screenshot, or a test output. Not a paraphrase of what the agent produced.
- Confidence is high/medium/low with a reason, not a mood.
- Status is either `verified`, `unverified`, or `excluded` with a reason.

## Rules

- Never claim a result the ledger does not support.
- Unverified claims are listed, not hidden.
- Excluded items are listed with the reason, so the gap is visible.
- Do not restate the work in prose and call it evidence.

## Hand-Back

The ledger, then the claims it supports, then the honest list of what is not yet supported.

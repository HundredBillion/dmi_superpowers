---
name: blast-radius
description: Use when a change's safety is unclear — a risky diff you do not trust, a small change to shared code, a refactor that could break a neighbor — before it ships
---

# Blast Radius

## Overview

Listing the callers is not the job. The job is the breakage grep will not show you: the library's pinned version and local patches, the JSON an API returns, a wire format another language reads, a feature flag, a code path three hops downstream.

## Steps

1. Read the change: the diff, the symbols it adds, changes, or deletes, and what the part the diff does not spell out now does.
2. Find the one fact the change is safe because of. Most risky changes are safe because of a single fact. Spend your time here, not on a long list of maybes.
3. Look where grep stops: the library you call (pinned version, local patch), when things run (microtasks, unmount and teardown, event ordering), the formats and flags the change does not touch but a consumer relies on.
4. Be honest about each risk: how it breaks, the file:line or search, how likely, how bad. Keep the ones you confirmed. List the ones you checked and cleared separately.
5. Prove the one fact. Write a script or test that runs the real code and fails loudly if the fact is wrong.

## Honesty Ladder

For each fact the safety depends on, get as far down this list as is cheap, and say where it stopped:

1. You said so (worthless)
2. You pointed at the line
3. You walked the failure case and it does not reach
4. You ran it
5. You reproduced it in the running app

Step 4 is usually one small script that imports the same library the app ships and calls the exact function you are worried about.

## What to Hand Back

- What the change does, including the part not obvious in the diff.
- The one fact it is safe because of, with the step honesty level reached and the proof.
- Confirmed risks (each with how it breaks, likelihood, cost, how to check).
- For each confirmed compatibility break, recommend the concrete change that preserves the existing contract or migrates the affected consumers. Name the field, interface, or behavior to preserve or migrate.
- Cleared risks, and why.
- The cheapest repro that catches the real bug.

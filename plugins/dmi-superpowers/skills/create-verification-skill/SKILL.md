---
name: create-verification-skill
description: Use when an end-to-end check must be repeatable — a deployment gate, a CI check, a "this must work every time" ritual — that currently lives in a prompt or a memory rather than a permanent skill
---

# Create a Verification Skill

## Overview

An end-to-end check that lives only in a conversation is a check that will be skipped. This skill codifies the check as a permanent, re-runnable skill.

## Steps

1. Name the exact check: the command, the surface, the pass/fail condition.
2. Define the preconditions (repo state, environment, dependencies).
3. Write the failure mode: what "fails" means, what the artifact looks like when it does, and where the evidence lands.
4. Write the success mode: what the agent should see, and the artifact to paste into the report.
5. Decide what the skill does on failure: stop, report, or retry with bounded effort. Do not let a flaky check silently pass.
6. Write the skill using the `writing-skills` skill and its structure.

## Hand-Back

- The skill file path.
- The evidence: a run of the skill's own check, with the output or artifact.
- Any preconditions that are not yet satisfied.

## Iron Law

Do not report the skill created without having run it. The first run of a new verification skill is the test that it can fail.

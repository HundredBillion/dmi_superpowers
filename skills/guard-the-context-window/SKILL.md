---
name: guard-the-context-window
description: Use when context is filling up — large outputs, long files, repeated reads, fan-out planning, repeated summaries — and the next step keeps getting worse
---

# Guard the Context Window

## Overview

Context overflow degrades reasoning, creates compression artifacts, and halts progress. The fix is not "read less"; it is to route bulk out of the main thread and keep summaries there.

## Patterns

- Size phases and cap scope. Limit files per phase, set explicit turn budgets, and account for mechanism costs (tool calls, subagent dispatch).
- Route bulk to subagents: long-file reads, log scanning, broad search, and fan-out planning belong in a subagent that returns a summary.
- Keep summaries in the main thread, not raw payloads. A summary is a sentence or two the main thread can cite.
- Do not re-read what you already read. If the context holds the answer or a credible summary, cite it instead of re-opening the file.
- Checkpoint progress. Record decisions and partial results to a durable place (a plan file, a note, a commit) before the context is lost.

## What to Hand Back

- What the main thread now holds.
- What was routed to subagents, and the summary returned.
- What the next phase will need, and how it will get it.

## Iron Law

Do not keep a verbose raw payload in the main thread "just in case". If it can be subagent-summarized, it should be.

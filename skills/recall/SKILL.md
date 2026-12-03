---
name: recall
description: Use when starting or resuming work and the agent needs to reconstruct the user's recent working context — "where was I", "catch me up", "what have I been working on"
---

# Recall

## Overview

Before you start or resume work, rebuild the user's recent working context and hand back a tight capsule: where things stand, the threads, the problems, and the single next move.

## Steps

1. Lock the scope. Pin the window ("recent" is a real range — default the last 7 days), the topic if named, and the workspace. Never quietly turn "all" into "recent N". State the scope back.
2. Classify, then route. One specific prior chat is a session-pickup. Habits becoming durable skills are a reflect task. Recall loads working context across recent chats and the wider record before you act.
3. Fan out across chat history. Search the topic, read only the matching chats and the relevant region of each, and skip obvious noise (subagent, eval, and test chats). For one or two chats, search directly.
4. Sweep the shared record. For any topic naming a feature, file, subsystem, or bug, check the record: issues, PRs, docs, error tracking. Null results are findings.
5. Verify against live state. Check the PRs, branches, and tickets the mining surfaced.
6. Write the brief to the contract below.

## Output Contract

- **Capsule.** At most 5 bullets: what this work is and where it stands overall.
- **Threads.** One line each, prefixed with exactly one tag: `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]`, or `[planned, not started]`.
- **Problems.** At most 5, the recurring ones: symptoms users keep reporting, fixes that shipped and reverted.
- **Next move.** The single most useful next action, concrete.

An adjacent feature or ticket stays out unless it blocks this one.

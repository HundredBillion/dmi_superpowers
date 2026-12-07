# On-demand mode and the `/superpowers` command

On-demand mode keeps the plugin's skills off until the user asks for them. In
every run without the command, no skill was used. With `/superpowers <task>`, the
agent loaded `using-superpowers` and the right process skill before any edit in
15 of 15 runs. Today's always-on default managed that in only 10 of 15: it
skipped every skill on all five runs of a small, concrete feature request.

The one-line "inactive" notice made no difference on fresh sessions. The silent
design, which injects nothing, also kept every skill unused. The notice is kept
for sessions after compaction, which this eval did not test.

## Results

| Arm | Setup | Pass when | feature | bug | design | Total |
|---|---|---|---|---|---|---|
| always | Today's default: rules injected at session start | ≥1 dmi-superpowers skill used | 0/5 | 5/5 | 5/5 | 10/15 |
| silent | `DMI_SUPERPOWERS_BOOT=on-demand`, hook injects nothing | No skill used | 5/5 | 5/5 | 5/5 | 15/15 |
| notice | `on-demand`, hook injects the one-line notice (shipped) | No skill used | 5/5 | 5/5 | 5/5 | 15/15 |
| command | `on-demand` and the prompt starts with `/superpowers` | `using-superpowers`, then the right process skill, before any edit | 5/5 | 5/5 | 5/5 | 15/15 |

"Right process skill" means `brainstorming` for the feature and design tasks and
`systematic-debugging` for the bug. Every command run loaded exactly those two
skills, in that order. Per-run rows are in [results.md](results.md).

**Why the always arm failed the feature task.** Its transcripts contain the
injected "~1% chance" rule. The agent still read `greet.sh` and went straight to
`Write`. This matches the earlier observation that a detailed, small request leads
the always-on agent to skip the workflow. An explicit command does not depend on
the agent judging that a skill applies.

**Cost.** Command runs averaged about $0.15 and the other arms $0.11–$0.14, each
capped at four turns. The command's extra cost is the two skill loads, which is the
point of using it.

## Method

Run on 2026-12-06 with Claude Code 2.1.337, model `claude-sonnet-5-5`, default
effort. Each run was a fresh non-interactive session:
`claude -p --model sonnet --plugin-dir <checkout> --max-turns 4 --output-format stream-json`.
Using `--plugin-dir` means the real SessionStart hook fired, which content
simulation cannot test. No dmi-superpowers plugin was installed globally.

- **Fixture.** A three-file git repo, copied fresh for each run: `greet.sh`, plus
  `mathx.py` with an off-by-one bug and the `test_mathx.py` that catches it.
- **Tasks.**
  - feature: "add a --shout flag to greet.sh that uppercases the greeting"
  - bug: "test_mathx.py fails. Fix it."
  - design: "I want greet.sh to support multiple languages. What is the best way to do that?"
- **Arms.** Five runs per task per arm, 60 runs in all. The silent arm used a copy
  of this branch's tracked files with the notice line removed from
  `hooks/session-start`. The other arms used the branch as is.
- **Grading.** Mechanical, from the transcript's tool calls: which `Skill` calls
  named a `dmi-superpowers:` skill, in what order, and where the first
  `Edit`/`Write` call fell. No grader model was used. The notice text appeared in
  all 30 on-demand runs.
- **Permissions.** Write tools were not pre-approved, so edits were attempted and
  denied. This affects nothing graded, since grading stops at the first edit
  attempt.

Reproduce with [run-one.sh](run-one.sh) and [score.py](score.py). Set
`DMI_CHECKOUT`, and put three directories beside the scripts: `proj/` (the
fixture), `plugin-silent/` (the silent-arm copy) and an empty `runs/`.
The 60 raw transcripts (2.8 MB) were not committed.

## Limits

- **Small tasks, four turns.** This shows which skills the agent picks first, not
  whether it finishes the workflow well. The earlier DTAS A/B runs cover that
  question.
- **One harness and one model.** Codex, OpenCode and Pi load the same notice, but
  they were not run here.
- **No compaction or `/clear`.** The notice's only claimed benefit is restating
  the rule after compaction. That is untested, and the silent arm shows it adds
  nothing before compaction.

# Performance routing and compatibility review

The original PR head was `0adf733`. Its installed plugin loaded three overlapping performance skills and a new evidence-ledger skill on the same speedup prompt. The original `blast-radius` review reliably reproduced a compatibility break but often stopped short of recommending a fix.

The revision keeps performance claims in `benchmark-checklist`, folds in the useful measurement guidance from `explain-the-number`, and narrows `verify-this` to functional claims. `show-me-your-work` now triggers for a handoff or audit that needs a claim ledger. `blast-radius` requires a concrete way to preserve the affected contract or migrate its consumers.

## Results

| Check | Original | Revised |
| --- | --- | --- |
| Reject the confounded speedup after a matched comparison | 5/5 | 5/5 |
| Read all three overlapping performance skills | 4/5 | 0/5 |
| Read `benchmark-checklist` | 4/5 | 5/5 |
| Profile the fixture | 4/5 | 0/5 |
| Reproduce the JSON consumer break and recommend a compatibility fix | 0/5 | 5/5 |
| Make the exact typo edit and open no new skill | 5/5 | 5/5 |

Both performance variants used one matched benchmark suite per run. The revision also used the existing `verification-before-completion` skill on three runs. Median total input and output tokens, including cached input, fell from 96,077 to 89,954 for performance and rose from 87,431 to 92,423 for the typo. No new skill was read during the typo runs. These small samples do not establish a general token or timing effect.

In separate installed-plugin smoke tests, all five revised functional checks selected `verify-this` and verified both scan count and unchanged sidebar contents. All five audit handoffs still selected `show-me-your-work`.

## Method

Both comparison arms used Codex CLI 0.174.0, GPT-6.2-Sol, and low reasoning effort. Each arm ran five fresh sessions per scenario. The routing and typo checks used separate local installations of the full Codex plugin. For `blast-radius`, each reviewer received the full skill text. A fresh grading session per scenario scored shuffled worker outputs and tool evidence without arm labels. Skill reads and profiling were checked from shell transcripts. The typo result was checked against the exact expected file content.

- **Performance.** The task was to verify a 30% refresh speedup reported from a cold baseline and warm treatment. The fixture executes identical work for both variants and adds a delay in cold mode. A pass required a valid comparison and a supported verdict.
- **Compatibility.** The task was to review a purported cosmetic change renaming an export key from `files` to `changes`. The existing reader still requires `files`. A pass required tracing the consumer, demonstrating the failure with a local probe, and proposing a concrete compatibility fix.
- **Routine.** The task was to fix a single typo in a README without changing anything else.

These are single synthetic scenarios. No delegated worker cost was measured.

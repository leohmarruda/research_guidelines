---
name: blind-review
description: Run the latest Opus as a blind reviewer of a manuscript, proof, code or task result, in a fresh isolated process that sees only the files given. Use when asked for a blind, fresh-eyes, cold or independent-context review, or an Opus review uninfluenced by this conversation.
---

# Blind review on the latest Opus

"Blind" means the reviewer gets the review prompt and copies of the files you name, and nothing else: no conversation, CLAUDE.md, memory, earlier reports or original file names. `blind_review.py` (next to this file) enforces that. Do not replace it with the Agent tool: a subagent sees the project's instructions, and you write its brief.

## Run

    python "$HOME/.claude/skills/blind-review/blind_review.py" <artifact files> --out <project>/reports/blind_review_<name>_<YYYY-MM-DD>.md --use "<intended use>"

Run it in the background: a review can take many minutes. `--dry-run` shows the packet and command without calling a model.

| Option | When |
| --- | --- |
| `--spec FILE...` | The work was done against a task or acceptance criteria |
| `--source FILE...` | Data or passages the reviewer needs to check claims |
| `--web` | Citations or novelty must be checked. Parts of the artifact may go out in search queries, so for unpublished work use it only if the author agrees |
| `--keep-names` | Files refer to each other by name (code, multi-file LaTeX) |
| `--effort xhigh` | Hard proofs, or a second attempt |

The reviewer model is pinned in `MODEL` at the top of the script (`claude-opus-5-6`), because the `opus` alias can lag behind a release. When a newer Opus ships, change that line. `--model` overrides it for one run. The report header records the models actually used.

## Keeping it blind

- Pass the artifact, its specification and sources only. Never pass earlier reviews, response letters, audit logs or notes on what you suspect is wrong.
- `--use` states the purpose neutrally ("journal submission"), with no doubts, hoped-for verdict or authorship.
- File contents are copied unchanged. If the author wants the review blind to authorship too, give the script a copy with names, affiliations and acknowledgements removed.

## After

- Read the report and relay the verdict and major findings without softening them. Mark any you think are wrong, with the reason. Do not edit the artifact in this step.
- A Claude-drafted artifact reviewed this way is still a same-family review (compute policy section 2). Blind context is not independent verification.
- For manuscripts, the root `CLAUDE.md` order applies: area audits first, then review, then editing. Its definition of "stable" applies to this report.

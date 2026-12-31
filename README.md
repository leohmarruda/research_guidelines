# GUIDELINES

Research policies for the projects in `AI_research/`. This folder is their only home: projects point here and do not keep copies.

## Where this folder sits

    AI_research/
      CLAUDE.md          which guidelines govern each project, and rules common to all
      GUIDELINES/        this folder (its own git repository)
      SHARED/            tools used by more than one project
      ARCHIVE/           closed work
      <project>/         math_*, phil_*, comp_*, review_*; each with its own CLAUDE.md

`CLAUDE.md` and `SHARED/` are outside this repository, so a clone of it does not include them. A separate private repository at the `AI_research/` root versions them.
Local pre-edit copies under `archive/` are ignored by Git; the repository history retains the old guideline versions.

## Contents

| Folder | Governs |
| --- | --- |
| `math/` | mathematical research |
| `compsci/` | algorithmic research |
| `philosophy/` | analytic philosophy |
| `psychology/` | scientific psychology |
| `systematic_review/` | AI-assisted literature review, with the audit calculator, the integrity check, their tests and the source and tool catalogs |
| `ARTICLE_REVIEW/` | manuscript review prompt |
| `ARTICLE_EDITING/` | manuscript editing prompt |
| `operations/` | model and agent choice, computation location, the Codex addendum and the video format |
| `skills/` | copies of Claude Code skills; to install one, copy its folder to `~/.claude/skills/` |

A research area usually has a **prompt** (working rules, always loaded), a **strategy** (research decisions), a **file organization** document (where records live) and an optional **evaluation** document (for testing the policy itself). Precedence: strategy, then prompt, then file organization. `systematic_review/` adds a protocol flow and an audit validation module.

## Root instructions

Claude Code loads the root `CLAUDE.md` in the root and in every project under it. It holds:

- the map from projects to guideline files;
- the summary of the model and computation policy;
- the order for manuscripts: review until stable, then edit;
- how to get and read papers (`SHARED/paper_downloader`, `SHARED/pdf_text`).

Each project's `CLAUDE.md` imports the matching prompt and also tells the agent to read it, because an import from outside the project folder does not load without prior approval. Project-specific rules and approved protocols prevail over these documents.

For Codex, the root `AGENTS.md` points to the same project instructions and to `operations/codex_model_compute_policy_v1_1.md`. Codex reads each `@` import itself; the Codex addendum replaces Claude-specific model routing.

## `SHARED/`

| Folder | What it is |
| --- | --- |
| `cross-review/` | isolated model review or editorial plan of a handoff and materials |
| `local_llm/` | small local chat model |
| `paper_downloader/` | open-access papers by DOI, arXiv id or search |
| `pdf_text/` | PDF to text |
| `tex_shared/` | LaTeX build script and preamble |
| `lean_shared/` | Lean packages, linked into the Lean projects by directory junctions |
| `manim/` | Manim animations |
| `tts/` | local text to speech (Kokoro) |
| `overnight/` | queue of unattended tasks and its runner |

Each has its own README. Projects depend on these paths, so search for a name across `AI_research/` before renaming or moving it.

## Changing a guideline

1. Raise the version in the file name and in its header. Git keeps the old version.
2. Update every reference to the old name: the documents of that area, the root `CLAUDE.md` and `AGENTS.md`, shared-tool READMEs, and the project `CLAUDE.md` / `AGENTS.md` files. Leave historical reports and backups intact.
3. Keep research prompts under 8,000 characters.
4. In `systematic_review/`, run `python -B -m unittest test_audit_calculator` after changing the calculator.
5. Run `python GUIDELINES/check_guidelines.py`. It lists guideline file names that no longer exist, prompts over the limit and headers that disagree with their file name. Fix everything it reports before committing.

## Keeping guidelines current

- Log shortfalls in `PENDING.md` as they appear; do not edit guidelines ad hoc.
- `REVIEW_PROCEDURE.md` is the quarterly review (next due 2027-03-18). It produces a report in `reviews/` and proposes changes; the author approves them.

A new project gets a `CLAUDE.md` pointing to its area here. A new area gets a folder here and a row in the root table.

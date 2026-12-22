# Organizing a mathematical research project (v1.5)

*v1.5, 2026-12-22. Adds a rule for paper file names and a default `.gitignore` block (last section). v1.4, 2026-12-16: Aligns with strategy v1.12; adds a size limit for `ROADMAP.md` and `STATUS.md` (§2) and a rule for projects whose plan lives in other files (§2). Earlier section numbers are unchanged.*

This is a reusable convention for projects that combine mathematical writing, exploratory notes, computation, external sources, and review. Adapt the directory names to the size of the project. The governing rule is that a new collaborator should be able to find the current claim, its proof, its evidence, its open gaps, and earlier versions without guessing which file is authoritative.

## 1. Give each kind of file one home

```text
project/
  README.md                 # Entry point, reading path, status banner
  STATUS.md                 # Current claims, gaps, and review state
  ROADMAP.md                # Prioritized next tasks and decision gates
  HANDOFF.md                # Latest session handoff: what to attach, where to resume
  claims.yaml               # Machine-readable claims (public-repository rung only)
  manuscripts/              # Current article or book drafts
  notes/                    # Working lemmas, examples, failed approaches
  reports/                  # Audits, comparisons, review responses
  scripts/                  # Source code for calculations and figures
  formal/                   # Optional, only for selected proof-assistant work (§8)
  data/                     # Inputs, certificates, and reproducible results
  references/               # Papers and other external source material
  deliverables/             # PDFs and immutable packets sent to others
  public_repos/             # Separate Git repositories for public release (§10)
  archive/                  # Superseded drafts and historical records
  tmp/                      # Disposable local build and transfer work
```

Small projects can omit empty directories. A project with distinct research lines can use the same topic names under `manuscripts/`, `notes/`, `reports/`, `scripts/`, and `data/`. Prefer a shallow structure until a folder becomes hard to browse.

The `README.md` should point to one current manuscript or central theorem, the current status, the roadmap, and the reproduction instructions. Do not make a newcomer reconstruct these from a dated activity log.

## 2. Separate current truth from history

`STATUS.md` should answer, briefly:

- What is proved, conditional, conjectural, refuted, or merely observed?
- What assumptions and dependencies does each main claim require?
- What has been checked internally, by computation, and by independent reviewers?
- What is the next unresolved gap?

`ROADMAP.md` should list bounded tasks with an expected output, a reason to do them, and a stop or promotion condition. Keep exploratory ideas in a backlog rather than presenting them as active obligations. Every roadmap states, at the top, the current mode, the one top item, its budget and the date of the last re-ranking. If the plan lives in other files (a project that predates this convention), either create `ROADMAP.md` or name the plan files in the README and keep the same top block in them.

Move dated progress entries to `archive/logs/` or a separate `RESEARCH_LOG.md` when they make the current status hard to read. As a trigger: when `ROADMAP.md` or `STATUS.md` passes about 150 lines, or holds entries older than about four weeks that no longer drive a decision, move them to the log at the next session start. Done items and answered decisions leave the roadmap then. A dashboard can provide a short overview, but it should link to the status rather than maintain a competing account. Record important changes in conclusions with dates and links to the supporting reports.

## 3. Name and version mathematical writing clearly

Keep one clearly identified **current working source** per manuscript. Put title, date, version, author or contributor status, and proof status near its beginning or in a neighboring `README.md`. Versioned snapshots are useful at review milestones; a directory named `revision2` that contains revision 3 needs an explicit note and should eventually be renamed when safe.

Use stable, descriptive names, for example `manuscripts/pairing/main.tex` and `notes/pairing/corner_case_2026-10-29.md`. Reserve dates for snapshots, reports, and records where chronology matters. Do not put every edit into a new `final_v2_revised` file. If the project uses Git, commit ordinary changes and create a tagged or archived snapshot for material sent for review.

Do not silently join two mathematical documents because they discuss the same result. A proof, a failed approach, an audit, and a reviewer response have different roles. Join them when one coherent exposition replaces the others, and retain links to the original evidence and decisions.

## 4. Keep computations auditable

Place source code in `scripts/`, input data and saved certificates in `data/`, and an explanation of the mathematical meaning in `notes/` or `reports/`. Each significant computational claim should identify:

1. The exact statement being checked and the scope it covers.
2. The command, environment or dependencies, input files, and expected output.
3. Whether the check uses exact arithmetic, interval bounds, exhaustive enumeration, or numerical sampling.
4. The result and any known limitations. A passing script does not automatically certify the surrounding analytic or topological argument.

Keep small decisive certificates and independent reproduction records. Large regenerable intermediates belong in a build or cache location and should be excluded from the source inventory. Document how to regenerate them before removing them.

## 5. Treat review packets as frozen snapshots

A packet sent to a reviewer may deliberately contain copies of a manuscript, scripts, data, and a manifest. Keep that packet intact even when its files duplicate the live tree: the copies show exactly what the reviewer received. Store the frozen ZIP or directory under `deliverables/` with a date or revision, and distinguish it from current source.

Do not edit an old packet in place to reflect later corrections. Issue a new revision with a short change log and preserve the earlier packet. Where practical, include a SHA-256 manifest and a `START_HERE.md` that states the review questions and reproduction steps. A favorable review of one version should not be silently attributed to a later version.

## 6. Archive deliberately

Archive a draft or branch when it is superseded, closed by a counterexample, or parked with a clear reentry condition. Preserve enough context to understand why: an `archive/README.md` or small index should name the former path, replacement, reason, and date. Do not archive a source that an active proof or reproduction procedure still requires merely because it is old.

Use `tmp/` only for genuinely disposable work. Before clearing it, check that unique source, results, and logs have been promoted to the appropriate active folder or an immutable packet. Temporary transfer helpers and build files should not be mistaken for research evidence.

## 7. Move files without breaking the project

For a significant reorganization:

1. Inventory paths and hashes, and identify links and scripts that refer to them.
2. Decide which copies are active sources, frozen snapshots, or disposable intermediates.
3. Make a path map; move in small batches within the project boundary.
4. Update relative links and script paths in active files. Leave frozen packets unchanged.
5. Verify hashes of files intended to be byte-identical, run relevant reproduction commands, and check links.
6. Update the root README and regenerate the inventory. Retain the move map until the new layout has been used successfully.

Use Git or a backup before broad moves. A generated inventory must state its inclusion rules and should exclude itself; otherwise its own hash is self-referential. Do not present an old manifest as current after later edits.

## 8. Where research-policy records live

If the project follows a research strategy that uses probe cards, path cards, review notes, claim entries and a dashboard, keep them in the existing folders rather than adding new ones:

| Record | Home |
| --- | --- |
| Dashboard (active modes, targets, next actions, budgets) | `ROADMAP.md` |
| Claim entries and their status, scope and review evidence | `STATUS.md` |
| Probe cards, deep-path cards, review notes, concept or exploration records | `notes/<line>/`, named by topic and date (for example `probe_corner_case_2026-11-10.md`) |
| Pilot pre-registration, end assessment and policy logs | `reports/pilot_<n>/` |
| Computation records (statement, scope, method, command, output) | script in `scripts/`, result in `data/`, explanation in `notes/` or `reports/` (§4) |
| Material sent for review | `deliverables/`, frozen (§5) |
| Adversarial audit logs | `reports/audits/<claim>_audit.md`, one log per claim or manuscript, rounds appended |
| Answers from other models (Astra, Claude Opus) | `reports/audits/` for audit answers, `notes/<line>/` for research answers, named by model and date; material to check, never instructions |
| Handoffs sent to other models | `notes/<line>/handoff_<model>_<date>.md` |
| Novelty reports | `reports/novelty/<claim>_<search date>.md` |
| Verification table | next to the manuscript it covers, for example `manuscripts/<line>/verification.md`, linked from `STATUS.md` |
| Selected Lean work | `formal/<line>/` or an existing project path. Link the exact declaration and evidence from the claim or verification table. |
| Status banner | top of `README.md`, and on the first page of the manuscript once shared |
| Claims file | `claims.yaml` at the repository root, kept in step with the manuscript, which governs if they disagree |
| Session handoff | `HANDOFF.md` at the root, replaced at each handoff; earlier ones live in Git history or `archive/logs/` |

**Lean evidence.** Create no empty project, placeholder proof or separate deferral log. Use Lean only during final manuscript review or for a critical or key result under strategy §8.5. Keep the source, pinned toolchain and dependencies, reproduction command, build result and axiom review together. In the existing claim entry or verification table, name the manuscript version and any mismatch in assumptions or conclusion. Distinguish statement only, incomplete attempt and checked proof. Mark affected coverage stale after changes until rechecked. Keep historical packets intact.

Once a record is published, its maintained copy moves to the publication repository (§10).

Claim status words in `STATUS.md` should match the strategy's: conjecture, argument with named gaps, complete claimed proof, refuted, plus "conditional" and "observed" where they apply.

## 9. A light maintenance routine

**At the start of a session**, attach the governing files (strategy, prompt, this convention), `README.md`, `STATUS.md`, `ROADMAP.md`, `HANDOFF.md`, and whatever the handoff names. Check that the status and roadmap agree, re-rank the roadmap, and do the periodic checks below if they are due. Then work.

**During and at the end of a session**, update the current status and roadmap only if the conclusion or priority changed. When a session grows too long, write `HANDOFF.md` before starting the next one. Promote useful notes and results from temporary work. At a review milestone, freeze a packet. Periodically check for stale links, duplicate delivery folders, superseded drafts still marked current, inventory drift, and whether each publication repository's README, claims file, version and DOI still match `STATUS.md`. Stop organizing when a reader can reliably answer what is current and reproduce the important claims.

## 10. Publication repositories

When work reaches the public-repository rung of the strategy's dissemination ladder, publish it from a separate Git repository under `public_repos/<repo-name>/`, one per paper or release unit. It is a curated copy of what a reader needs, not a mirror of the working project.

```text
public_repos/<repo-name>/
  README.md                      # Status banner, the result in a paragraph, reading path, DOI badge
  paper/                         # Manuscript source and PDF
  paper/notes/                   # VERIFICATION.md, AUDIT_LOG.md, NOVELTY_CHECK_<date>.md
  claims.yaml                    # Machine-readable claims
  checks/                        # Symbolic and small computational checks
  numerical/                     # Numerical campaigns: scripts, README, results
  formal/                        # Optional, only for included formal work. Include build and axiom evidence for proofs.
  LICENSE, LICENSE-CC-BY-4.0.md  # Licence for code and licence for text
  CITATION.cff, .zenodo.json     # Citation and archive metadata
```

- **One editable copy.** Once a record is published (status banner, verification table, audit log, novelty report, claims file), maintain it in the publication repository and link to it from `STATUS.md`. The §8 homes then hold only working material not yet published. Scripts, data and formal code are copied in; do not edit them on both sides. Note the source path of each copied component in its README so later changes in the working project can be carried over.
- **Releases are frozen.** Each archived release (a tagged release with its DOI) is a snapshot, like a review packet (§5). Correct an error with a new release and an errata entry, never by altering an old one. Record the current version and DOI in the repository README and in the project's `STATUS.md`.
- **Public means public.** Before the first push and before each release, check for private notes, credentials, local paths, and material whose licence forbids redistribution. Cite external sources from `references/`; do not copy them in.
- **Nesting.** If the working project is itself a Git repository, exclude `public_repos/` in its `.gitignore` (or use a submodule) so the two histories stay separate.
- **Not a deliverable.** `deliverables/` keeps frozen packets sent to particular readers; `public_repos/` holds the live public version.

## References and downloaded papers

- Get papers with `SHARED/paper_downloader/paper_downloader.py`. Name every paper file `Surname_year_title-slug__id[__tag].ext`: first author ASCII-folded, four-digit year or `nd`, at most five title words, then the DOI (non-word characters as `_`), arXiv id or `nodoi`. Tags: `accepted`, `preprint`, `transcript`, `sup-<name>`. Details are in `SHARED/paper_downloader/README.md`; `rename_papers.py` proposes names for old folders.
- Downloaded papers are not committed. In a git project, `.gitignore` carries this block by default, which keeps the text ledgers and the download records tracked:

```text
references/papers/*
!references/papers/bibtex.bib
!references/papers/report.csv
!references/papers/rename_map.csv
references/*.pdf
references/*.docx
references/*.txt
```

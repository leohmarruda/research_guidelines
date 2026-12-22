# Organizing an analytic philosophy research project

Version 1.6 · 22 December 2026

*Version 1.6: adds paper file names and a default `.gitignore` block (last section). Version 1.5: version references updated.*

This convention supports the [research strategy](philosophy_research_strategy_v1_5.md). A new collaborator should be able to locate the exact thesis, argument, source evidence, strongest unresolved objection, current priority, and any draft already circulated. Use existing project names and omit unused folders.

## 1. Choose one home for each record

```text
project/
  README.md                   # Entry point and current reading path
  STATUS.md                   # Current claim, evidence and review state
  ROADMAP.md                  # Active increments, priorities and reentry triggers
  HANDOFF.md                  # Current resume point, when needed
  manuscripts/                # One current source per paper or survey
  notes/                      # Arguments, cases, debate maps and exploratory notes
  references/                 # Bibliography, source ledger and reading notes
  reports/                    # Novelty comparisons, audits and review responses
  deliverables/               # Frozen packets and released revisions
  archive/                    # Superseded records and dated activity history
```

A small project can begin with one manuscript, a source ledger, and a combined status and roadmap. Split when a reader needs a separate entry point. Add `claims.yaml`, `formal/`, `scripts/`, `data/`, or a separate public repository only if the work uses them. The prompt and policy evaluation live with the reusable research suite. Pilot records, when commissioned, belong under `reports/` for the project being studied.

## 2. Give current state an authoritative source

The manuscript governs the exact prose. The argument record governs claim dependencies and statuses. The source ledger governs what was inspected and what each passage can support. Status and roadmap point to these records. If two records disagree materially, reconcile them against the underlying argument and evidence before relying on either. Use stable claim IDs only for claims worth tracking across revisions.

The strategy's records have default homes:

| Record (Strategy §11) | Default location | Small-project alternative |
| --- | --- | --- |
| Probe and review | `notes/probes.md`, newest first | A section of the combined status and roadmap |
| Claim or argument record | `notes/<topic>/arguments.md`, or `claims.yaml` once IDs are tracked across revisions | The manuscript's working notes |
| Audit or novelty record | `reports/<date>_<question>.md` | A section of the argument note |
| Source ledger | `references/sources.md` | Same |

`STATUS.md` should state the current question and genre, strongest defended conclusion, its chief dependency, nearest overlap, and audit state. `ROADMAP.md` should give the next bounded action, expected artifact, completion criterion, effort, and what would alter the priority. Log earlier decisions separately once they obscure current state: when the roadmap passes about 150 lines, or holds answered decisions, finished items or entries older than about four weeks that no longer drive a decision, move them to the log at the next session start. A project with a numbered `current/` set may use a README status block in place of `ROADMAP.md` if the block gives the same fields and is kept current; otherwise create the roadmap. Use `HANDOFF.md` when there is a transfer or context reset. Include the exact next step and minimal files to resume.

## 3. Manage manuscripts, arguments, and cases

Use stable paths such as `manuscripts/authority/main.md` and `notes/authority/delegation_cases.md`. Put the version and date in fixed review snapshots, tags, or front matter. Track major changes to scope, concepts, premises, and the strongest objection. A revision that weakens a premise or conclusion may invalidate earlier citations, audits, or case comparisons.

Record case variations under a common case ID when they isolate one factor. Record the target principle, which facts are stipulated, the proposed verdict, rival descriptions, and what would survive if the verdict were disputed. When formal or empirical work matters, record the exact statement or question, assumptions, inputs, method, execution record, result, and relevance to the philosophical inference.

## 4. Maintain a source ledger

A Markdown table suffices for early work. If citation tooling is already in use, let a BibTeX or CSL database govern bibliographic metadata and keep interpretive notes separate. Store durable links and inspected locators, including the edition, translation, page, section, or conventional reference appropriate to the work. Use archived SEP links for substantive citations to SEP entries. Preserve differences between editions that affect the argument.

| Source key | Reading status | Locator and version | What it supports | Unresolved issue |
| --- | --- | --- | --- | --- |
| Author–year | Primary passage checked, secondary passage checked, abstract/metadata only, recalled/unverified, or original construction | Exact edition and page or section | Attribution, competing reading, or precursor, with claim ID if used | Missing passage, rival reading, or later version |

Give paraphrases, quotations, and interpretations separate labels in reading notes when confusion is possible. Link to external copies and include copies in shared packets only when distribution is authorized. Preview and abstract evidence can support access status and search leads. Record which central claims still require full-text inspection.

## 5. Freeze external packets

Use an identifying name such as `authority_argument_review_v1_2026-12-13.zip`. Include:

1. A short reading order, scope, exact review question, and point of greatest uncertainty.
2. The exact manuscript or argument version, necessary definitions, and dependency map where useful.
3. The closest-source comparison, audit findings, open objections, and author/AI-use disclosure as relevant to the audience and venue.
4. A SHA-256 manifest for distributed contents when exact-version identification matters. Hash the constituent files with relative paths, omitting the manifest itself. Check the manifest by extracting a fresh copy and recomputing the listed hashes. A ZIP checksum, if needed, is recorded alongside the ZIP. On a POSIX system with GNU coreutils, run the following from the packet's root folder:

```sh
# create
find . -type f ! -name MANIFEST.sha256 -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > MANIFEST.sha256
# verify, in a freshly extracted copy
sha256sum -c MANIFEST.sha256
```

Once circulated, preserve the packet. Give corrections a new revision and record which claim, argument, source, or version was affected. Store reviewer comments or correspondence privately according to access permissions. Tie every review verdict to its exact version, scope, and reviewer role.

## 6. Maintain and release proportionately

At a substantive checkpoint, reconcile the affected claim IDs, source records, manuscript passages, and roadmap entries. Archive superseded material when it becomes hard to navigate. When moving files, identify the authoritative version, repair references, check the reading path end to end, and leave frozen packets intact.

For public dissemination, select the venue with the researcher and check its current policies at the time of release. Label the revision and its review status, identify open qualifications that bear on the thesis, and give readers an ordinary correction route. A public project can carry machine-readable claim records when useful. Keep temporary notes, embargoed source material, and private reviews outside the public tree. Collect only the records needed to resume, audit, or reuse the work.

## 7. Trace a substantive revision

Use a short entry in the existing argument note for consequential changes. An example drawn from the constructed permission case in Strategy §5.1 follows.

| Record | Content |
| --- | --- |
| P1, original | Permission to send by some channel suffices for discretion between A and B |
| C1, counterexample | A permitted, B forbidden. The antecedent holds and the consequent fails under the stated definition |
| P1, disposition | Withdraw the universal. Preserve the counterexample with its scope |
| P2, successor | An unrestricted grant carries discretion between otherwise eligible means. Open. Clarify “unrestricted” independently of the conclusion |
| Affected work | Review the abstract and any application relying on P1. Carry over the case description. Reassess the inference and any novelty comparison for P2 |

When a premise changes, follow its dependent claims until the change ceases to matter. Retain earlier review evidence only for steps that still have the same statement, assumptions, and interpretation. Record the reason if the boundary is debatable.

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

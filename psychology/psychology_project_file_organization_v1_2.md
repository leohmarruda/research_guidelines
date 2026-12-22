# Organizing a scientific psychology research project

Version 1.2 · 22 December 2026

*Version 1.2: adds paper file names and a default `.gitignore` block (last section). Version 1.1: consistency corrections.*

This convention supports the [research strategy](psychology_research_strategy_v1_2.md). A collaborator should be able to identify the current research question, theory or claim, empirical support and limitations, methods, access authorization, next step, and the exact version reviewed. Use a small working tree and add records only when they serve a scientific, ethical or reproducibility purpose.

## 1. Give each kind of record one home

```text
project/
  README.md                  # Entry point, research question, reading path
  STATUS.md                  # Current claims, evidence, review and access state
  ROADMAP.md                 # Prioritized increments and reentry triggers
  HANDOFF.md                 # Resume point, when needed
  manuscripts/               # One current source per paper or review
  notes/                     # Phenomena, probes, theory and rival comparisons
  references/                # Bibliography, source and evidence ledger
  reports/                   # Audits, novelty, bias and replication records
  deliverables/              # Frozen permitted review and release artifacts
  archive/                   # Superseded records, dated history
```

Add the following only as needed; do not create empty folders. Paths are conventions, not mandated software architecture.

```text
  constructs/                # Construct definitions and validity records
  models/                    # Formal/computational theory specifications and code
  protocols/                 # Study plans, registrations, deviations
  instruments/               # Authorized measures, scoring and materials
  ethics/                    # Non-sensitive authorization and governance references
  data/                      # Authorized non-sensitive data or access pointers
    raw/                     # Immutable permitted source inputs
    processed/               # Regenerable derived inputs
    synthetic/               # Clearly marked artificial inputs
  analysis/                  # Versioned pipelines, environment and tests
  results/                   # Executed outputs, estimates, diagnostics, figures
  public_repos/               # Optional separate curated release repositories
  tmp/                       # Disposable non-sensitive work
```

A theory project can begin with one manuscript, a combined status/roadmap and source ledger. A study involving identifiable or restricted data requires appropriate governed storage outside the ordinary working or public tree; do not create a default `participants/` directory or store identifiers in Git. Actual storage and access rules are determined by the authorization, data controller, and applicable requirements.

## 2. Authoritative state and record map

The manuscript governs its exact prose; the claim/dependency record governs status and scope; the evidence ledger governs source inspection and extraction; the registered or approved protocol governs prospective commitments; authorized raw data and executed analysis artifacts govern observations and results. A plan cannot overwrite an earlier commitment, and a manuscript cannot override a result. Reconcile conflicts explicitly before relying on a record.

| Record (Strategy §12) | Default home | Lightweight alternative |
|---|---|---|
| Probe and review (§12.1) | `notes/probes.md` | STATUS/ROADMAP section |
| Claim, phenomenon and evidence (§12.2) | `notes/<topic>/claims.md`; `references/evidence_ledger.md` | Manuscript notes with linked source entries |
| Construct and theory (§12.3) | `constructs/<name>.md`, `notes/<topic>/theory.md`, model spec in `models/` | One theory note |
| Study or analysis contract (§12.4) | `protocols/<study>/` and `analysis/<study>/README.md` | One dated protocol note for design-only work |
| Audit or novelty (§12.5) | `reports/<date>_<question>.md` | Claim note section |
| Ethics and data access determination | Controlled record; non-sensitive pointer in `ethics/README.md` or STATUS | Explicit access status in protocol |
| Policy pilot (Evaluation §6) | `reports/pilot_<n>/` | One pilot report |

`STATUS.md` states the mode, strongest defensible claim, evidence scope, weakest dependency/rival, novelty and review status, and any blocker or access restriction. `ROADMAP.md` lists the next bounded work, expected artifact, criterion, effort and decision/reentry condition. `HANDOFF.md` identifies the exact current files and next action. Keep obsolete history separate. Use stable claim IDs where needed across versions; optional `claims.yaml` can mirror the authoritative records if maintained consistently.

## 3. Source and evidence ledger

Use a bibliography database if already in use; otherwise Markdown suffices. Store DOI or stable link, exact version and locators, source status, and what it supports. Distinguish author findings, direct quotation, researcher interpretation and speculation. A search snippet or model-generated reference is not a checked source. Track multiple reports of one dataset under linked study/dataset IDs.

```text
Source ID / citation / version / DOI / relevant locator:
Access (primary relevant sections / secondary / abstract or metadata only / recalled or unverified):
Study ID / dataset overlap / aim / design / population / recruitment / units:
Construct and instrument versions / procedure / comparison / analysis:
Effect estimate, uncertainty or qualitative finding / exact table or passage:
Bias, limitations, conflicting evidence / applicability / claim IDs:
Extraction checker and date / open items:
```

For systematic/scoping reviews keep query strings, databases actually used, dates, eligibility criteria, deduplication, screening decisions, extraction version, exclusion reasons where applicable, risk-of-bias assessments and synthesis code. Record prior protocol and deviations. Distinguish primary reports from reviews and avoid duplicate sampling. Preserve sufficient metadata to reproduce counts and inclusion decisions. Do not redistribute papers or proprietary instruments unless authorized.

## 4. Constructs, theories and models

Use stable paths such as `constructs/persistence.md`, `notes/motivation/theory.md`, and `models/motivation/v1/`. Define what each construct means, how it is measured or interpreted, evidence supporting the intended interpretation, comparability and limits. Version changes to definition, item set, scoring, or intended use. Link consequences and dependent claims rather than duplicating their status.

A theory note contains phenomena, evidence, rivals, mechanism, assumptions, derived consequences, what was used in construction, what remains untested, and revision conditions. Formal models include a specification, parameter definitions, links from latent to observed variables, executable code where applicable, and run commands. Identify whether results come from simulation, human data or derivation. Record model revisions and which fits, predictions and audits are stale. Preserve simpler baselines and rival models when useful.

## 5. Protocols and empirical analysis

Maintain immutable dated or tagged copies of approved/registered protocols and original analysis plans. Record prior data exposure, registration identifiers, approval scope/version and dates in the authorized record. Keep amendments separate with date, reason, approval status and whether outcomes were known. A working plan can evolve; it must not silently replace the prior commitment. Keep exploratory and confirmatory outputs distinguishable.

For authorized empirical work record the study/dataset version, sampling and units, measure materials and scoring, exclusions, missing-data handling, preprocessing, statistical or qualitative method, analysis deviations, assumptions and intended scope. Each significant executable result links to:

- Code revision, run command, software/environment and dependency versions, seed or randomness where relevant, input identifiers and checksums when appropriate.
- Data provenance, transformations and authorized access method; preserve the source input or a permitted stable pointer. Document transformations from raw to processed data and avoid manual unlogged edits.
- Actual executed output, diagnostic checks, uncertainty and limitations; distinguish failed runs, drafts and expected output from observed results.

Keep result tables and figures traceable to scripts; store regenerable intermediates in a cache, not as authoritative evidence. Use minimal synthetic fixtures to test code without exposing data. A synthetic dataset is never a substitute for observed human data; label it in filenames, metadata, outputs and manuscripts. For qualitative work preserve a protected audit trail appropriate to the methodology, not an automatically public transcript archive. Document how quotations and interpretation relate, with confidentiality controls.

## 6. Protect data and participants

Before access, document whether the dataset is public, licensed, restricted or identifiable, and the actual authorization/ethics determination, consent and purpose limits, approved processing environment, authorized personnel, retention, sharing and incident response. Record applicable constraints in a non-sensitive access inventory; store sensitive approvals or agreements only where allowed. An unknown status blocks affected processing or disclosure. Public visibility and pseudonymization do not alone establish safe reuse.

Separate direct identifiers from research data; restrict access according to necessity and policy. Protect secrets, linkage keys, contact details, raw free text, audio, transcripts, small cells and sensitive attributes. Use appropriate encryption, controlled access and approved transfer mechanisms. Do not commit restricted data or secrets to Git, sync them indiscriminately, send them to model services or include them in review ZIPs. Ignore rules help prevent accidents but are not access controls and do not erase Git history. If a leak occurs, follow the applicable incident procedure and do not assume deleting a local copy resolves it. Honor retention, withdrawal and deletion obligations; they take precedence over generic archival rules.

For releases, use authorized aggregates, safe synthetic fixtures, redacted outputs or a documented controlled-access path when appropriate. Evaluate reidentification and license restrictions; do not assert anonymization without support. If open reproduction is impossible, explain what can be checked, by whom and under which conditions. No fabricated consent, participant identifiers, data or approvals.

## 7. Freeze external review packets

Use an identifying name, e.g. `motivation_theory_review_v1_2026-12-16.zip`. Include only authorized material:

1. `START_HERE.md`: exact question, reading order, target claim, weakest dependency, intended audience, review scope and limits.
2. Exact manuscript/model/protocol and essential definitions; relevant claim, construct and evidence extracts, nearest-rival/novelty comparison.
3. Permitted analysis code, environment, reproduction commands and safe data or access instructions if required; actual outputs, deviations, bias and audit records, open issues.
4. Applicable author/AI disclosures and non-sensitive ethics/access statement; SHA-256 manifest of all packet contents except the manifest itself.

Example for a POSIX environment with GNU coreutils, executed from the packet root after privacy review:

```sh
find . -type f ! -path './MANIFEST.sha256' -print0 | LC_ALL=C sort -z | xargs -0 sha256sum > MANIFEST.sha256
sha256sum -c MANIFEST.sha256
```

Verify in a freshly extracted copy. The checksum of the ZIP itself, if needed, is recorded separately. A valid hash verifies bytes, not scientific correctness or privacy. Never silently update a circulated version: issue a new revision and log affected claims and stale audits. Keep packets only as allowed by governance and retention requirements. Store confidential reviewer correspondence in approved private storage. Record who actually reviewed which version and scope.

## 8. Maintenance, reproducibility and release

At a substantive checkpoint, reconcile affected claim IDs, evidence, construct definitions, protocol versions, code, outputs, manuscript and priorities. Check for stale links, duplicate authoritative sources and mismatched versions when needed, not as ritual. Use stable working paths and version-control commits; freeze snapshots at review milestones. Before reorganizing, inventory dependencies and paths; repair links, verify preserved file bytes and rerun relevant checks where authorized. Keep unique evidence and respect retention rules.

For public release, curate a separate release tree or repository with README, exact paper/version, claim/evidence qualifications, approved code/materials, reproduction instructions, data availability and license statements, citation metadata and correction route. Check actual venue reporting, ethics, AI and sharing policies before release. Avoid copying private records or nonredistributable sources. Keep one maintained copy of each public record and link it from STATUS. Archive releases immutably where lawful; issue corrections in a new version and mark superseded work. Do not equate publication with independent replication.

## 9. Trace a consequential revision

*Constructed illustration, not a study result.*

| Record | Revision |
|---|---|
| M1 | A competence rating predicts persistence in a hypothetical cross-sectional dataset |
| T1 | Proposed mechanism: perceived competence causes persistence through interest |
| Audit | Earlier success, reverse causation and measurement overlap remain plausible; no identification of the mediation path |
| Disposition | Retain M1 only as a hypothetical associational claim; T1 remains proposed and untested |
| Affected records | Revise abstract and theory note; label the example synthetic; update protocol to propose a discriminating design; do not represent the new protocol as executed |

When a definition, dataset, design, model, result or inference changes, trace downstream dependencies until no material effect remains. Retain old review evidence only for unchanged scope and assumptions. Explain why a prior check remains relevant if that is unclear.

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

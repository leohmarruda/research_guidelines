# Literature review project organization

Version 2.2 · 22 December 2026 · Modular convention for the E/I/G profiles.
Version 2.2: empirical units, codebook, verification fields, hash-staleness rule, integrity check (§2, §3, §4, §5). Version 2.1: English translation of v2.0

## 1. Minimum structure and extensions

```text
project/
  README.md                  # question, modality, profile, reading and reproduction
  STATUS.md                  # current state, limits and gate decisions
  ROADMAP.md                 # next increments, budget and triggers
  HANDOFF.md                 # handover when needed
  protocol/                  # protocol, validation plan, manual, amendments
  search/                    # strings, log, seed studies and permitted exports
  records/                   # IDs, deduplication, screening, links, open items
  evidence/                  # record sheets, permitted excerpts, extraction, critical appraisal
  analysis/                  # scripts, models, dependencies, results
  audit/                     # held-out test, sampling plan, batches, decisions
  manuscripts/               # current source per product
  references/                # bibliography and access ledger
  reports/                   # quality, sensitivity, updates, method evaluation
  deliverables/              # frozen snapshots
  archive/                   # superseded and history
```

In E, a question sheet, source ledger, notes and report may suffice. Do not create empty directories. Licensed or sensitive files are kept in separate authorized storage, with a non-revealing pointer; do not copy texts or personal data for convenience. Catalogs and strategy are reusable governing documents, not project evidence.

## 2. One authority per record

| Record | Suggested location | Minimum content |
|---|---|---|
| Scientific protocol | `protocol/protocol.md` | version, date, question, unit, criteria, sources, methods, synthesis, M decisions |
| Validation plan | `protocol/validation.md` | task, configuration, sets, reference, metrics, thresholds, alpha, cycles |
| Frozen manual | `protocol/manual.md` | prompts, tools, exceptions and A decision |
| Amendments | `protocol/amendments.md` | previous/new, reason, date, exposure to data, impact |
| Search log | `search/log.csv` | search_id, interface, string/file, filters, date/time, count, export, person responsible |
| Records | `records/records.csv` | record_id, search_id, metadata, duplicate_of, report_id, state |
| Screening | `records/decisions.csv` | ID, stage, batch, version, reviewer/type, decision, reason, date, adjudication |
| Links | `records/links.csv` | report_id, study_id, source of the link, confidence, open item |
| Extraction | `evidence/extraction.csv` | study_id, report_id, unit_id, field, original value, locator, denominator, derived value, verifier, quantitative (yes/no), coded (yes/no: directional variable) |
| Risk of bias | `evidence/appraisal.csv` | study/outcome_id, instrument/version, domain, judgment, justification, locator, review |
| Audit | `audit/batches.csv` | stage/unit, batch, configuration, N,n,x,K, alpha, s, M_U, rule, recovered findings, decision |
| Source/claim | `references/sources.md` | source_id, version, access, locator, claim_id, support, limitations, doi, duplicate_of (source_id of the record it duplicates), file (local path), verification_state, check_scope, verifier, check_date, label (status asserted by any document, for example audited or P1), conflict_status |
| Empirical units | `evidence/units.csv` | unit_id, study_id, report_id, sample, independence (I0–I3), shares_with (other unit_ids), note |
| Codebook | `evidence/codebook.csv` | variable, direction, source (table or passage), coder, date |
| Synthesis | `analysis/README.md` | data/versions, commands, environment, parameters and results |
| Cumulative record | `reports/decisions.md` | gate, evidence, person responsible, date, cause, affected batches, next action |

The protocol governs prospective decisions; the manual governs execution; raw data govern what was observed; adjudication governs current decisions; the executed analysis governs numbers; the manuscript governs prose. Divergences are reconciled, not resolved by choosing the most convenient version. Stable IDs and many-to-many relations when necessary; do not confuse bibliographic deduplication with grouping of studies. Preserve adjudication versions. IDs are never recycled: a later version may change a row's content but not give its ID to another finding. A cited file must be present and in the manifest; a cited but missing file is recorded as missing.

## 3. Reproducibility and protection

Record available model version, provider, date, parameters, prompt, combination policy, parser/OCR, code, input and output, failures, cost, license and retention. If a remote model cannot be pinned, declare it; keep permitted outputs and reference cases. Separate the held-out test from development by access and IDs; block use of held-out labels in tuning. Keep the frozen list of exclusions, sampling method, algorithm, random seed and sampled IDs; the random seed alone does not guarantee re-execution if the order/list changes. Do not let the AI choose the sample by convenience.

Immutable raw data, transformation by scripts and recorded environment. Unreported/missing/ambiguous data have distinct codes. Keep dataset version, date and hashes when permitted. A review, audit or re-check report records the file hashes it examined; when a reviewed file later changes, its new hash and a note go into the manifest and the report is marked as covering the earlier version. A change to reviewed content requires a version bump. Limit access by role; secrets, keys, participant data and non-redistributable texts do not go into public logs. Do not present anonymization as a guarantee if reidentification is possible. Removals and retention follow the pertinent permissions and standards.

## 4. Review and publication package

Freeze a package with START_HERE (question, version, scope and order), protocol and amendments, method, authorized evidence and results, code/commands, gate decisions, citation audit, limitations and SHA-256 manifest. Include only material whose distribution has been authorized. The manifest omits itself, uses relative paths and has a `note` column for post-review changes (rebuilt, edited after review, version); verify after extracting into a clean directory. A correction creates a new version and erratum; it does not alter the previous package. A report from an audited model is not an independent review report. Check the venue's current requirements before submitting.

## 5. Maintenance and resumption

At the start, check STATUS, ROADMAP, protocol and decisions. Update only changes. STATUS contains question, profile, phase, current conclusions and limits, open items, counts per unit, gate status and last search. ROADMAP contains task, product, criterion, effort, dependencies and return trigger. HANDOFF indicates minimum files, configuration, last decision, budget and next increment. Revalidate dependencies after a change of criterion, model, source version or analysis. Do not erase history to make counts match; reconcile with exports and adjudications.

## 6. Integrity checks

`integrity_check.py` (same folder as the audit calculator; standard library only; tests in `test_integrity_check.py`) reads `references/sources.md` (markdown table), `evidence/extraction.csv`, `evidence/units.csv`, `evidence/codebook.csv` and `manifest.csv` (file, sha256, note), with the column names of §2, and raises blocking codes. Absent files are skipped. It certifies nothing: it prevents a pendency from being declared resolved, or a synthesis from being called validated, while a code is open. Run it before F9 and again at gate C; a clean run is required for C. Errors do not change a scientific verdict.

| Code | Raised when |
|---|---|
| `LABEL_WITHOUT_RECORD` | a source row carries a `label` while its state is below *full text audited*, or its locator, verifier or check scope is empty |
| `STATUS_CONFLICT` | two records give different verification states for the same source or claim |
| `DENOMINATOR_MISSING` | an extraction row marked `quantitative` has no denominator or locator |
| `DUPLICATE_POSSIBLE` | the same DOI under different source_ids without `duplicate_of`, or two units with the same sample and no `shares_with` link |
| `UNIT_UNLINKED` | an extraction row has no `unit_id` or one absent from `units.csv`, or a unit has no study |
| `FILE_MISSING` | a file in `sources.md` or the manifest is absent from the project |
| `HASH_STALE` | a manifest hash differs from the file's current hash and the `note` is empty |
| `DIRECTION_UNSTATED` | an extraction row marked `coded` has no codebook entry with direction and source |

Unknown values never fill a blank.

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

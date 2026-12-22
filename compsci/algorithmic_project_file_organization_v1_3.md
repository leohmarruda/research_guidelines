# Organizing an algorithmic research project

*v1.3, 2026-12-22. Adds paper file names and a default `.gitignore` block (last section). v1.2, 2026-12-18: Adapted from Mathematical Project File Organization v1.3; aligns with Algorithmic Research Strategy v1.2. STRATEGY references refer to that strategy. Version references updated; see the strategy for the substantive change.*

The governing rule: a new collaborator should find the exact current task, candidate, guarantees, implementation, evidence, open gaps and historical versions without guessing which copy is authoritative. Use a small layout for small projects; this is a research convention, not a mandatory software architecture.

## 1. One home per kind of artifact

```text
project/
  README.md                 # Entry, status, contract and reproduction paths
  STATUS.md                 # Current claims, candidates, gaps, evidence
  ROADMAP.md                # Prioritized next increments and decision gates
  HANDOFF.md                # Latest session handoff
  claims.yaml               # Machine-readable claims (at public rung)
  algorithms.yaml           # Candidate registry when needed; public comparisons
  specifications/           # Problem contracts, input/output/model assumptions
  algorithms/               # Mechanisms, pseudocode, invariants, versioned specs
  src/                      # Maintained executable implementations
  prototypes/               # Experimental code, not assumed production-ready
  baselines/                # Reference solvers and comparison implementations
  tests/                    # Correctness, adversarial, regression, checker tests
  benchmarks/               # Protocols, harnesses and benchmark configs
  instances/                # Input instances/generators/splits and provenance
  results/                  # Raw and derived results, certificates, manifests
  proofs/                   # Correctness, termination and complexity arguments
  formal/                   # Optional selected machine-checked artifacts
  manuscripts/              # Current papers and research reports
  notes/                    # Probe cards, exploration, failed approaches
  reports/                  # Audits, novelty, campaign analyses, policy pilots
  references/               # External sources and pointers
  deliverables/             # Frozen packets sent to reviewers
  public_repos/             # Separate public release repositories
  archive/                  # Superseded/closed material and history
  tmp/                      # Disposable build/cache/transfer files
```

Omit empty folders, keep existing equivalent layouts, and avoid restructuring just to match this tree. Use `scripts/` for isolated exploratory calculations if that is already the project's convention; maintained algorithm code belongs with `src/` or the equivalent package. Keep generator code under `instances/` (or the project's executable package with a link), and test harnesses separate from raw results. Put proofs in one authoritative place; a manuscript can itself be the proof source instead of duplicating it in `proofs/`.

README points to the authoritative contract, leading candidates, STATUS, ROADMAP, and one reproduction entry point. State what is theoretical-only, experimental, executable or certified. No required implementation folder for a theoretical-only project.

## 2. Current truth versus history

`STATUS.md` answers: which contract(s) are active; which candidate mechanisms and implementation revisions exist; what each guarantees (or does not); what is conjectural, proved with stated review scope, conditional, observed, tested, refuted or stale; what assumptions and evidence support each claim; what comparisons remain unresolved; what is the next decisive uncertainty. Link proof, code, tests and results rather than duplicate them.

`ROADMAP.md` lists approved deep path, bounded probe queue, modes, targets, expected artifacts, criteria, budgets, alternatives and reentry triggers. Record B4 decisions and B1/B2 counts only when applicable. Do not treat backlog as active obligations. State at the top the current mode, the one top item, its budget and the date of the last re-ranking. When the roadmap or status passes about 150 lines, or holds finished items, answered decisions or entries older than about four weeks that no longer drive a decision, move them to a log at the next session start. Keep dated history in Git, `archive/logs/`, or a compact `RESEARCH_LOG.md` rather than continually append to current status. A dashboard links records, not a competing authoritative summary.

## 3. Version task, algorithm and evidence separately

Use stable descriptive paths such as `specifications/task.md`, `algorithms/pruned_search.md`, `src/pruned_search.py`, `proofs/pruned_search_correctness.md`. Give stable contract/candidate/claim IDs and link exact versions. Distinguish algorithm spec revision from code revision; a faster implementation need not change the algorithm. Contract, code, dependency, benchmark configuration and instance changes may invalidate different claims. Mark affected evidence stale until assessed and rechecked. Never transfer benchmark or proof coverage automatically.

Use Git commits/tags when available; otherwise immutable versioned snapshots and hashes. Include date, author/contributor status, review state and exact version in reports and release records. Do not create `final_v2_final` files for ordinary edits. Use dates/revisions for milestone snapshots and reports. Keep one maintained source per artifact; if a report copies a proof or code for a frozen review, that copy is historical.

## 4. Make computations and benchmarks auditable

### 4.1 Minimal execution record

Every significant computational claim links to: exact statement/contract and scope; candidate/code and checker versions; input data or generator and parameters/seeds; command, environment/dependencies and arithmetic method; actual output and limitations. Identify whether exact, interval, exhaustive, sampled or empirical. Preserve unexecuted script label if no execution occurred. State where raw outputs live. A passing check does not automatically prove the algorithm or analytic bridge.

### 4.2 Correctness, baselines and certificates

Use `tests/` for known answers, boundary/adversarial instances, small exhaustive checks, differential tests and regressions. Document oracle/reference scope, independence limits and tolerances. Keep minimized failing inputs with their expected outcome and issue/claim ID. Reference solvers may be slow; retain them when they supply independent small-case answers. Keep external baselines pinned by source/version/license, not unlicensed copied code. If a reference is not executable, record the theoretical comparison separately.

Certificates in `results/` link to their checker, input hash, claimed statement and verification output. A checker may belong in `src/`, `baselines/` or `tests/` according to its role; one authoritative path. Distinguish generated from verified certificates; document trusted arithmetic and any missing coverage.

### 4.3 Benchmark campaigns

Use a campaign ID; keep protocol/config in `benchmarks/<campaign>/` and output in `results/<campaign>/` (or an equivalent existing structure). An example:

```text
benchmarks/campaign_01/
  protocol.md              # Development/confirmatory; claims, scope and rules
  config.yaml              # Candidate versions, budgets, metrics and parameters
  run.py                   # Or link to shared harness
instances/suite_01/
  README.md                # Source/license/generation/split/hash manifest
results/campaign_01/
  environment.txt          # Machine, software, flags, dependencies as relevant
  raw.jsonl                # Each run: instance/config/seed/status/time/quality/etc.
  summary.csv              # Generated summaries with aggregation script link
  README.md                # Command, deviations, exclusions and evidence scope
reports/campaign_01.md      # Interpretation and decisions (only if warranted)
```

Save enough to reproduce comparisons: exact input IDs or deterministic generation; candidate and baseline versions/tuning; quality constraints; timing boundaries, repetitions, cache/warmup, hardware and parallel settings as relevant; raw runs including failure/timeout/wrong-answer status; processing commands. Preserve raw output; derived summaries are regenerable. Record protocol deviations, do not overwrite confirmatory protocol to accommodate outcomes. If held-out inputs inform revisions, record loss of held-out status. Distinguish wall-clock, operation counts, memory and other metrics. For quick probes, one short record plus necessary raw evidence suffices.

### 4.4 Environment and storage

Pin dependencies/toolchain and provide one reproduction command or short sequence when possible; do not add elaborate containers/CI without need. Record the actual environment, not an invented one. Use deterministic seeds when relevant, without claiming all hardware/numerical behavior is deterministic. Keep small decisive data and certificates; large regenerable outputs belong in ignored caches with instructions. For irreplaceable data use versioned manifests, secure backups and access/license notes; never erase them merely because large. No secrets or personal data in public artifacts.

## 5. Frozen packets and releases

A packet sent for review is an immutable snapshot, even if copies duplicate live sources. Under `deliverables/<topic>_<date>_<revision>/` or ZIP, include `START_HERE.md` (one question, scope, reading order, reproduction commands), exact contract/claims/spec, relevant code/proofs and evidence, limitations, and SHA-256 manifest where practical. Include benchmark protocol/config and raw results if auditing performance. A focused proof packet need not include irrelevant code. Distinguish copies from live sources and include original paths/revisions. Never edit old packet in place. New revision gets a change log and new manifest; review of one revision does not automatically cover another.

## 6. Archive deliberately

Park or archive superseded paths, closed candidates and old drafts with index: previous ID/path, replacement, reason, date and reentry trigger if any. Retain reference solvers, certificates, negative cases and distinctive algorithms if they remain useful. Do not archive a dependency needed by active work or delete a benchmark failure to make results look better. Preserve exact evidence supporting external claims. Before clearing `tmp/`, promote unique findings, code and logs. C7 applies to removal decisions.

## 7. Move safely

Before broad moves use Git/backup. Inventory hashes and dependencies, classify active/frozen/disposable, create path map, move in small batches, repair references/imports/commands, keep frozen packets unchanged, verify byte-identical hashes and run relevant reproduction/checks. Update README, inventory and current records; retain path map until new layout succeeds. State manifest inclusion/exclusion rules; exclude manifest itself. Do not present stale inventories as current.

## 8. Where policy and evidence records live

| Record | Home |
| --- | --- |
| Dashboard, paths, next actions, budgets | `ROADMAP.md` |
| Current claims/candidate status | `STATUS.md`, link registries if used |
| Contract and changes | `specifications/<task>.md` |
| Algorithm descriptions | `algorithms/<candidate>.md` |
| Probe/deep-path/review notes, theory/exploration | `notes/<line>/` or existing concise research log |
| Proofs and complexity analyses | `proofs/` or authoritative manuscript |
| Source, prototype, reference code | `src/`, `prototypes/`, `baselines/` respectively |
| Tests and failure cases | `tests/`, `instances/` if shared |
| Benchmark protocol/config; results | `benchmarks/`; `results/`; interpretation in `reports/` when needed |
| Audit logs and external model audit outputs | `reports/audits/<claim>_audit.md` (rounds append); research model outputs in `notes/` |
| Escalation handoffs | `notes/<line>/handoff_<model>_<date>.md` |
| Novelty/comparison reports | `reports/novelty/<claim>_<date>.md` |
| Verification table | beside proof/manuscript or `reports/verification.md`, linked from STATUS |
| Formal tool evidence | `formal/<line>/` or existing path |
| Policy pilot | `reports/pilot_<n>/` |
| Frozen review packet | `deliverables/` |
| Claims and candidates registry | root `claims.yaml`, `algorithms.yaml` when warranted |
| Session handoff | root `HANDOFF.md`, history in Git or `archive/logs/` |

**Formal evidence:** no empty project, placeholder proof or routine deferral log. Apply STRATEGY §8.5: final stable review or key consequential result only. Record exact statement, matched contract, code/model revision, source, pinned toolchain/dependencies, command/build output, trusted axioms/components and remaining scope. Distinguish statement only, incomplete proof, bounded check and complete checked result. Mark affected evidence stale on changes.

Machine-readable registries follow STRATEGY §11.11; maintained specifications and evidence govern conflicts. Use them when multi-candidate comparisons or public research justify them; a small private project may keep links in STATUS instead. No competing registry per report.

## 9. Light maintenance

At session start attach governing files, README, STATUS, ROADMAP, HANDOFF and exact active artifacts named there. Check consistency, versions, priorities and due maintenance; then work. At closing points update changed claims, paths and evidence only. Promote useful outputs from temporary paths, keep failing cases and reproducibility instructions. At long-session stop write HANDOFF with exact resume increment, versions, assumptions and escalations. Freeze packets only at meaningful review milestones. Periodically check stale claims, links, superseded artifacts, reproducibility and public version/identifier match. Stop organizing when current truth and key reproducibility are clear. Administrative overhead target roughly <10%; scientific evidence is not optional paperwork.

## 10. Public release repositories

Only with author consent and STRATEGY §8.6. Use one curated separate Git repository per release unit, under `public_repos/<name>/`, or an existing public repo. It is not a mirror of private work. Example adaptable layout:

```text
README.md               # Scope, status/AI use, limitations, reproduction, DOI
specifications/         # Released task contract
algorithms/             # Algorithm specifications
src/                    # Released implementation, if applicable
baselines/ tests/       # Reproducible comparison/checks if licensed
benchmarks/ instances/  # Protocols/configs and permitted data/generators
results/                # Decisive evidence, manifests, reproduction records
paper/                  # Manuscript and proof source if applicable
paper/notes/            # Verification/audit/novelty reports (or reports/)
formal/                 # Optional included formal evidence
claims.yaml
algorithms.yaml         # If maintained candidates are part of the release
LICENSE                 # Code license chosen by author
LICENSE-TEXT.md         # If text has distinct license
CITATION.cff            # Citation metadata where useful
.zenodo.json            # Optional archive metadata
```

State exact version, evidence scope, AI involvement, known gaps and missing components. Do not claim full reproducibility if inputs or dependencies are unavailable. Review licenses, privacy, local paths, credentials and author/venue constraints before push. Choose licenses with author; don't silently license third-party content. Archived/tagged releases immutable; correct via new version and errata. Maintain one editable publication copy of status/claims/verification/novelty/audits and link from private STATUS; record source provenance of copied code and data, do not edit both independently. Exclude nested public repos from outer Git or use a submodule. `deliverables/` remains frozen reviewer material, not the live public source.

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

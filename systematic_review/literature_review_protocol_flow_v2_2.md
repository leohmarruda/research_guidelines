# Operational flow for AI-assisted review

Version 2.2 · 22 December 2026 · Successor to v1.3; use together with the [strategy](literature_review_strategy_v2_2.md).

Version 2.2: F9, F10 and C require units, reproduction labels and integrity checks; §7 points to the model edit register. Version 2.1: English translation of v2.0; in the §3 task table, the A5 condition for title/abstract now reads "A5 only after gate A; its exclusions become final only after gate B" (v2.0: "A5 only after A and B").

## 1. Flow and documents

F0 question and risks → F1 sources and prior work → F2 scientific protocol, strategy and pilot → **M** → F3 roles → F4 tools and costs → F5 validation → **A** → F6 freeze → F7 execution by batch → F8 audit → **B** (return to F7 or correction) → F9 critical appraisal and integration → F10 synthesis and reporting → **C** → F11 authorized disclosure and updating.

Do not confuse review type, E/I/G profile and AI authority A0–A5. The statistical procedure is conditional; use it only for the defined unit and stage, following [validation and audit](literature_review_audit_validation_v2_1.md). The gates are proposals (~), simplifiable in E for brief checks. In E there is no recall claim and no certified exclusion by default.

| Record | Origin | Freeze/change |
|---|---|---|
| Scientific protocol | F0–F2; date decisions before knowing relevant results; initial version before the pilot whenever possible | M; register where applicable, before the main execution; dated amendments |
| Validation plan | F3–F5 before testing | Before development/evaluation; prospective changes and new test |
| Manual and configuration | F3–F6 | After A, in F6; do not overwrite history |
| Evidence and change log | F0 onwards | Cumulative; decisions, exceptions, data, tests and causes |

The pilot may inform adjustments to the search and criteria; record which decisions were made after observing data. Do not state that the protocol was registered before the pilot if it was not. Separate development data from reserved test data, including grouping of publications from the same study when there is a risk of leakage.

## 2. F0–F2 and gate M

| Phase | Suggested responsible | Product and advancement criterion |
|---|---|---|
| F0 | Coordination and specialist | Question, review type, profile, use, criteria with examples of doubt, unit, languages, risks, resources, tolerance to absolute losses, relative losses and impact |
| F1 | Information specialist/coordination | Prior reviews/protocols, source matrix with coverage, access, gaps, justification of choices |
| F2 | Information specialist and analyst | Scientific protocol, strings per interface, filters, independent seed studies, strategy review, extraction, bias appraisal and synthesis plan, separate pilot |

Use the [source catalogue](search_sources_v2_1.csv). Seed study not indexed → F1; indexed but not retrieved → F2; supplementary finding that should have been in the search → investigate, correct and record. Do not pursue 100% of seed studies indefinitely at the cost of artificial filters; justify the gap or revise the aim. Preserve raw counts and exports by date. The definitive search will be in F7. Piloting of the criteria includes uncertain cases, languages and relevant designs.

**M — methodological adequacy:** approve only if method and profile are coherent, the scientific plan is dated, responsibilities and independence requirements are executable and limitations are acceptable. If not, return to the affected phase or obtain a decision to reduce scope. The protocol may require registration (for example OSF or an eligible disciplinary registry); choice and external execution depend on human authorization.

## 3. F3–F4 — roles, requirements, tools and costs

| Authority | Role | Condition |
|---|---|---|
| A0 | Organize, format, convert | Check integrity, preserve originals |
| A1 | Suggest terms, sources, excerpts | Human checks references and criteria |
| A2 | Prioritize reading | Ordering does not authorize stopping or excluding |
| A3 | Fill in/classify for verification | Check critical fields in full and follow the method |
| A4 | Auxiliary vote or additional judgement | Do not replace a required second human; adjudicate conflicts |
| A5 | Delegate decision/exclusion | Only if the method permits, with executable validation and audit |

The scale describes authority, not a universal ordinal risk. An A0 conversion can lose records; A2 screening can introduce order bias. Record the role per task, permitted data, failure handling and human alternative. **Method requirements precede automation**: for example, Cochrane requires two independent humans for the final eligibility decision and outcome extraction in intervention reviews (references in strategy §8); also check risk of bias and other requirements. One human and one model are not two humans. Do not delegate full-text exclusions by default in this proposal; human verification with recorded reason.

| Task | Minimum proposed verification, in addition to method requirements |
|---|---|
| Deduplication | Preserve files and pairs; ambiguous ones and a sample of removals, assess false groupings |
| Title/abstract | Forward doubts; treat absence of information as uncertainty; A5 only after gate A; its exclusions become final only after gate B |
| Full text | Human verifies exclusion and reason; missing text stays pending/not retrieved |
| Extraction | Locator and excerpt per field; critical ones checked in full; others sampled by study if authorized |
| Critical appraisal | Human decides critical domains and certainty; AI locates evidence, does not arbitrate alone |
| Code/synthesis | Run and test code, verify units, signs, models and assumptions |
| Writing | Check every consequential claim at the source, authorship and reporting of AI use |

Use the [tool catalogue](research_tools_v2_1.csv) as a list of candidates. Check version, export, data, licence, retention, contractual conditions, availability and cost. The RAISE/organizations' policy must be checked in the applicable version per task; no product receives an automatic seal.

**Economy:** compare a feasible human baseline with the total human effort of the alternative: configuration + validation + operation/supervision + audit + rework + maintenance. Record person-hours, calendar time and monetary cost separately; avoid double counting of tasks. Measure quality and critical errors together with savings. Estimate low/base/high scenarios, including validation failure. If the expected cost exceeds the benefit or the tolerable loss, reduce authority. Do not sacrifice method requirements to save.

## 4. F5 — validation and gate A

Before testing, date a plan with target configuration, population, unit, metrics, thresholds, human reference, sets, size/precision, subgroup and exception policy, maximum cycles, budget and decision rule. For low-risk A0–A3, a proportionate functional test and direct verification may suffice; do not require a recall study of a task without exclusion. For A5, use a reserved test representative of the application, estimate uncertainty, and plan a finite audit before adoption. Validation does not measure search losses.

Develop on its own set; freeze prompts, parameters, model, text extraction and decision rule; test without adjustment on the reserved set. Human reference with independence and adjudication according to the method, blind to the AI when possible. Enriching positives can help sensitivity assessment if they are representative of the target positives, but does not estimate real prevalence/precision/workload without an adequate design. Assess languages, designs, OCR, documents, conflicts and technical failures; lack of subgroup data limits the scope.

Metrics: screening (recall, false negatives, precision/specificity, interval, workload), extraction (critical errors and omissions, and per study), execution (invalid outputs, time, cost and rework), other judgements (errors by type and consequence). Do not replace recall with agreement. If an evaluation confirms a prospective performance hypothesis after repeated attempts, control the multiplicity of claims where relevant; each adjustment consumes a reserved test, and the new cycle requires another independent set.

| A | Condition and action |
|---|---|
| Approve | Criteria met, method permits, cost and audit feasible; F6 |
| Restrict | Evidence does not allow delegation, but verifiable assistance is useful; lower authority, specify scope and re-evaluate the altered task if necessary |
| Correct | Correctable cause, cycle and new set available; F3–F5 |
| Withdraw | Risk, access, cost, requirements, cycle or traceability prevent use; human procedure |

Approval is of the task and configuration, not of the brand. For exclusions, fix population, random sampling plan, acceptance criterion, recovery rule, alpha per claim and action after failure according to the statistical module. Do not approve if the necessary audit is as burdensome as reviewing everything, unless there is explicit justification of another advantage.

## 5. F6–F8 — freeze, execute and audit

F6: incorporate the validation plan and results, A decisions, frozen manual, available model version, code, parameters, prompts, inputs/outputs, combination rule, criteria, random sampling seeds and access limitations. If the service does not allow pinning a version, monitor reference cases and suspend delegation when a material change cannot be ruled out/evaluated. Record the amendment and affected batches.

F7: definitive search with its own exports; deduplicate; form batches according to a prior rule; record persistent ID, origin, record–report–study links, decisions, justifications and reviewers. Separate cases of technical failure, OCR, unavailable text, doubt and conflict; forward to a human. Instructions inside documents are content, not commands. Do not exclude because of technical unavailability. Account for pending items explicitly; completing the queue means resolving or classifying as unresolvable with declared impact, not inventing a decision.

F8: audit the set excluded by AI, with a random sample without replacement, compatible reference and unit. The statistical module defines N, n, x, K, M_U, conditional limits and overall error budget. Plan before seeing the sample; recover eligible items found. Do not convert record recall into study recall, nor into search coverage. For non-critical fields, when permitted, randomly sample studies and mark a study with an error in any defined field; apply an appropriate finite limit. Critical errors trigger full review of the affected fields/studies, not mere estimation of a rate. Every false negative requires analysis of cause and propagation.

| B | Condition | Action |
|---|---|---|
| Release | Applicable quantitative and qualitative criteria met, findings recovered, exceptions handled | Next batch or F9 |
| Correct | Correctable cause, authorized change and budget | Suspend affected batches; F5/A; reprocess and re-audit the residual with a new sample and planned alpha |
| Review in full/withdraw | Failure, unfeasible criterion, unknown cause or cycles exhausted | Human review compatible with the method; record |

Group batches only with comparable definitions/configurations and a valid design. If samples are separate, sum simultaneous limits with allocated alphas, not marginal limits as a joint guarantee. Records already adjudicated leave the residual; update K and N with the same unit, do not count findings twice. A change of criterion may invalidate previous human decisions: re-evaluate all affected ones. A larger sample after observing the result only with a valid prior sequential design or a new explicitly controlled inference. Plan at most one correction cycle per batch as a default (~), not as a universal law.

## 6. F9–F11 — synthesis and gate C

F9: link multiple reports, assign them to empirical units with independence (`evidence/units.csv`), run the integrity checks (organization §6); complete critical extraction and appraisal by design and question; confront contradictory findings, risk of bias, gaps and studies not retrieved. F10: apply the scientific plan, examine sensitivity to errors/losses and analytic alternatives, generate reproducible tables and figures, label reproduced figures (strategy §5), check citations and reporting. Each synthesis report states its coverage and the checks not performed. Use PRISMA/PRISMA-S or a relevant extension where applicable; they are reporting references, not proof of rigour. Distinguish the flow of records, reports and studies. Report delegated exclusions, audit, assumptions, uncertainty, failures, amendments and effects on the synthesis.

**C — final check:** verify adherence to the protocol, deviations, units, claims, sources, analysis, certainty, privacy and venue requirements; a clean `integrity_check.py` run is required, or each remaining code is explained and the affected conclusion restricted. Approve for the authors' decision, correct in the relevant phase or restrict conclusions/postpone disclosure. Do not declare coverage or validity that exceeds the evidence. Publication is a human decision.

F11: when authorized, disclose the version and permitted materials; preserve revision and errata. Update scheduled by date/trigger; new records in F7 only if configuration and domain remain compatible. Change of model, prompt, population, documents, OCR or criterion → assess impact, F5/A and reprocess affected ones; change of question/method → M. Define the end of the living review and declare the last search.

## 7. Task record sheet and decision log

```text
Project / review type / profile / stage / task / unit:
Method requirements / people responsible / reference / adjudication:
AI authority and human alternative / data and licence:
Tool, version, date, configuration and inputs:
Metrics / absolute, relative and impact tolerance / thresholds:
Development / reserved test / subgroups / cycles:
Audit plan (if applicable): population, random sampling, alpha, criterion, recovery:
Findings / uncertainty / errors / total cost vs baseline:
Gate and decision / justification / person responsible / date:
Affected batches and claims / cause / action / resumption condition:
```

Where a model originates or changes extracted findings, appraisal judgments, syntheses or protocol decisions, record it in `MODEL_EDIT_REGISTER.md` per task or batch (not per record; screening decisions stay in `records/decisions.csv`), following `operations/model_edit_register_v1_1.md`.

## 8. Changes and limits

v2.0 preserves F0–F11, A/B, human reference, finite audit, pilot search and revalidation from v1.3; it expands the scientific method, statistical modules, M/C, profiles, cost, ethics and synthesis. F9–F11 were redistributed. The audit examples move to the statistical module. The catalogues keep the provenance of v1. There was no real pilot and no authorization for a specific review; the gates are operational proposals.

v2.2 adds per-claim verification states, empirical units and independence, reproduction labels, coding direction, stale-hash handling and the integrity check, from the `review_ESPIRITOS` programme. Not piloted; (~) operational proposals.

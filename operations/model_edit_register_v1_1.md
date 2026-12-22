# Model edit register

Version 1.1 · 22 December 2026 (v1.1: covers literature-review projects). Applies to every project that has audited or shareable claims. It records who originated and who changed each claim, so that the same-family rule (compute policy §2) can be applied and AI-use statements can be supported. It records contribution, not correctness; audit logs and `STATUS.md` still decide status. Private. The file is `MODEL_EDIT_REGISTER.md` in the project root. Keep it short: an entry that takes more than a minute to write means the rule is being over-applied.

## 1. What to record

Record an event when a model or the author originates or changes a **claim** that is or will be audited or shared: a theorem or lemma, an argument, an algorithmic or experimental result, an extracted finding, a protocol decision. The unit is the claim, not the manuscript. Do not record typo fixes, formatting or routine bookkeeping.

| Role | Meaning | Resets audit credit? |
| --- | --- | --- |
| S | Substantive: changes a statement, hypothesis, definition, step, dependency, scope, method or result | Yes, for the affected claim and its dependants |
| E | Editorial: wording, layout, notation, no change in meaning. If in doubt, S | No |
| I | Integration: unchanged passage copied into another artifact; inherits its provenance | No, while the passage is unchanged in substance |
| R | Review only: link the audit log, do not copy findings. Not an authorship event | No |
| U | Unknown legacy provenance | n/a. Blocks family-based closure for that claim |

An adopted repair proposed by a reviewer is a separate S event. A model that only typed another model's proof is not thereby its originator.

## 2. Entry format

One line per event, append-only:

    ID | date | claim/scope | role | originator (family) | implementer (model or human, family) | evidence | confidence | hash before → after (S and I only)

- **Originator** produced the substantive content; **implementer** put it in the file. Keep both. Where unclear, list every known contributor and mark the entry unknown or pending. Never manufacture independence.
- **Model identity:** the exact ID if the harness exposes it, otherwise the displayed name. Do not rely on a model's statement about its own identity.
- **Confidence:** `confirmed` (first-hand event or author confirmation), `documented` (transcript, log or other explicit record), `inferred` (state the grounds; never audit-qualifying), `unknown`.
- **Hash:** SHA-256 of the exact scoped passage or file, for S and I events on audited material. Under git, a commit id plus path may replace it. A hash identifies bytes, not who wrote them.
- **Do not backfill guesses.** A file's date, host, copier or reviewer is not evidence of the drafter. Unknown stays unknown until a transcript, version history or author confirmation exists. If the family is unknown, favourable reviews remain evidence but do not count as cross-family.
- Frozen packets are never edited. Audit credit does not transfer to a changed or unverified passage.

## 3. Provenance index (optional outside math)

One row per audited claim: last substantive originator and family, confidence, and what that means for the two-family requirement. Update only on evidence. The event log is the history; the index is its current reading.

## 4. Who writes entries

The agent that makes an S or I edit appends the entry in the same step, using the model the harness reports. The author adds entries for work done outside the agent (for example a chat session in another interface) and confirms family and model where needed.

## 5. Using it for an AI-use statement

The register is evidence, not the statement. When a manuscript leaves private status, derive the disclosure from it: which models originated or edited which parts, which only reviewed, and which provenance is unknown. Do not publish the register itself unless the author decides to.

## 6. Scope

In literature-review projects (`systematic_review/`) the unit is the task or batch, not the record: record an event where a model originates or changes extracted findings, appraisal judgments, syntheses or protocol decisions, naming the task record sheet or batch. Screening decisions stay in `records/decisions.csv`, and the audit module and the integrity checks still decide audit status. Existing registers keep their entries; a project with a longer register (`math_Gaussian_geometry`) may keep its extra fields.

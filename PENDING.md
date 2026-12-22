# Pending observations

One line per observation about a guideline that fell short in practice. Do not edit the guideline on the spot; log it here. The quarterly review (`REVIEW_PROCEDURE.md`) turns accumulated entries into proposed changes.

Log when: a reviewer finds a recurring flaw the guidelines should have prevented; a rule was skipped because it was impractical; something was improvised that a guideline should have covered; two documents contradict; an outside fact (model name, price, tool behaviour, reporting standard) has gone stale.

Entry format (append to **Open**, newest last):

    - YYYY-MM-DD | project | file (with version) | what happened | proposed fix (optional) | severity: low/med/high

A `high` entry (a rule that would produce wrong research results or unsafe actions) justifies an immediate version bump without waiting for the review.

## Open

- 2026-12-16 | comp_psy_AI_psychology | psychology strategy v1_2 §9 | the rule that the author's ratings of AI outputs are researcher judgments, not participant data, is new and untested | author to confirm | severity: low
- 2026-12-22 | systematic_review | strategy v2_2 §4, §5 | no extraction-error taxonomy, no dual-extraction reconciliation form, no effect-size or pooling-model guidance | separate design with a worked review | severity: med

## Resolved

Addressed in the approved revision of 2026-12-22 (systematic_review v2.2, model edit register v1.1):

- Review labels without records, rows counted as independent units, reproduction of a published meta-analysis, coding direction, stale hashes after review (from `review_ESPIRITOS`): strategy §4–§5, organization §2–§6 (with `integrity_check.py` and tests), flow F9, F10, C, prompt. Still open: extraction-error taxonomy, dual-extraction reconciliation form, effect-size and pooling-model guidance (logged below).
- Model edit register v1.1 covers `review_*` projects at task or batch level.

Addressed in the approved revision of 2026-12-22:

- Model edit register: new `operations/model_edit_register` (v1.0, since v1.1); compute policy v1_4 §2 requires recording the drafter and treats an unknown drafter as not cross-family reviewed; root `CLAUDE.md` section added. Area file-organization documents were not bumped; the root section applies to all projects instead. `systematic_review/` excluded.

Addressed in the approved guideline revision of 2026-12-18:

- Human-rater benchmarking: algorithmic strategy and prompt v1_2 now point to construct validity, rater procedures and the psychology strategy when people rate outputs. The evidence still comes from one project; no new area was created.
- RTX 3050 memory: `nvidia-smi` reported 4,096 MiB on this laptop on 2026-12-18. Compute policy v1_3 and the overnight README now say 4 GB for this machine; other GPUs require recorded host, memory and authorization. `SHARED/local_llm/README.md` already said 4 GB.

Addressed in the guideline revision of 2026-12-16 (math strategy and evaluation v1_12, math prompt v1_9, math file organization v1_4, compute policy v1_2, psychology strategy, prompt and evaluation v1_2, philosophy strategy, prompt, evaluation and file organization v1_4, compsci file organization v1_1, root `CLAUDE.md`, README, `check_guidelines.py`):

- Math prompt and file organization cited strategy v1.10; now v1.12, and `check_guidelines.py` guards version drift.
- Article-review order vs area audits: stated in the root `CLAUDE.md`, math §8.5/§8.6, psychology §10 and philosophy §8; a public repository now needs the stable review first.
- "Different family" relative to the drafter, and relabelling of earlier rounds: compute policy §2 and the area documents.
- Queue preconditions: compute policy §4. Handoff batching and the exception for OpenAI models as the object of study: policy §3.
- Pruning rule and top block for ROADMAP/STATUS: math v1_4, philosophy v1_4, compsci v1_1. Plan-in-other-files and README status block: math v1_4, philosophy v1_4.
- "Substantive change", outreach drafts held, transition for older Lean pilots: math strategy §8.5/§8.6.
- "Sol by default" removed from the math prompt; routing now follows the compute policy.
- Phrase-to-verdict mapping (psychology §5.3); three readiness notions related (psychology §10).
- "Leaving private status" includes sending a draft to one outside reader; metadata-only source status; pointer for computational studies in a philosophy project (philosophy v1_4).
- compsci file organization header said strategy v1.0 (v1_1).

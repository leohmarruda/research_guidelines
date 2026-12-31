# Evaluating the mathematical research strategy

*Companion to `math_research_strategy_v1_13.md` (the core strategy). Version 1.12, 2026-12-16. Optional: this file is needed only to evaluate or tune the strategy itself, not to do mathematics. Section numbers match the core file; references such as §7.5, §8.3 or §9.3 point to the core file, and §10.3 to §10.4, §11.5, §11.6, §12 and Appendix A are here.*

*Version 1.12: version-history rows added; policy version in the pre-registration block is now a placeholder.*

## 10. Harvest and assess the policy itself (continued)

### 10.3 Bounded prospective pilot

**Optional policy evaluation, not a prerequisite for mathematical research.** This pilot evaluates the accountable profile. Prior rules are not automatically validated by the theory and exploration additions. To test them, predeclare the research modes and applicable markers below; assess modes separately rather than combining heterogeneous outcomes into one success rate.

The pilot's goal is **failure-mode discovery and rule exercise**, not validation of effectiveness. The policy, evaluation criteria, research modes, and applicable marker set are frozen before starting, except for logged protocol deviations (see **During the pilot**).

**Window (long-horizon program).** Measured in deep-path reviews. (~) Defaults, fixed before starting: the pilot ends at the earliest of **8 deep-path reviews**, budget exhaustion, or a **16-week** ceiling. Probe reviews are logged separately (cap: 12 by default). With fewer than 4 deep-path reviews at the ceiling, the pilot is **inconclusive** for B1–B2; review the cadence before rerunning.

Set the cadence from the grain of the work (§7.4). **Do not choose expectations to make B2 fire**; honest forecasts are part of what is tested.

**Roles.**

- **Operator:** runs the policy and writes the cards and notes.
- **Pilot reviewer:** at least one non-operator; process competence suffices. Performs a **start check** (§11.5 complete, markers set), a **mid-pilot audit** after deep-path review 3–4 (logging completeness, ambiguity events, overhead; corrects logging, never rules), and an **end assessment**, scoring each applicable failure mode *before* seeing the operator's scoring. Unresolved disagreements make that item inconclusive.
- **F3 judge:** a named domain-competent person (may be a reviewer) who judges milestone difficulty. Without one, F3 is **unassessable**, which blocks "retain unchanged".
- **Mathematical reviewer** (may coincide): used under B2's third-miss rule and §8, not for the pilot assessment.

**Before starting**, complete §11.5: freeze the policy and window; choose one long-horizon program and a small probe queue, recording dependencies and unresolved novelty; set research, verification, protected-work and documentation budgets; write a marker for each failure mode (the threshold for "occurred materially", qualitative allowed); obtain reviewer sign-off.

**Pre-registered failure modes and decision mapping:**

| ID | Failure mode | Evidence logged | If it materially occurs → |
| --- | --- | --- | --- |
| F1 | Documentation overhead exceeds its allowance | Effort log | Simplify: cut fields or tiers |
| F2 | Policy steps fragment protected deep work | Operator and reviewer notes; interrupted sessions | Simplify cadence or review form |
| F3 | Expectations systematically trivial (milestone gaming) | B1 targets versus actual difficulty; F3 judge | Amend B1 |
| F4 | Forecasts miscalibrated and not updated | Forecast versus outcome log | Amend B1 forecasting guidance |
| F5 | B2 fired, but reassessment produced no new information or plan change | Review notes | Amend or simplify B2 |
| F6 | B2 defaults overridden without recorded rationale | Departure log | Amend B2 recording requirement |
| F7 | B3 led only to relabeling, with no budget change | Review notes | Simplify or drop B3 |
| F8 | B4 answers uniform ("yes" every time) or unreasoned | B4 log | Amend or drop B4 |
| F9 | Operator could not determine what a rule required (ambiguity event) | Ambiguity log | Amend the named rule |
| F10 | A rule never fired | Rule-firing log | That rule is **inconclusive**, not passed |
| F11 | "Not attempted" or "stopped on evidence" used to avoid misses | Share of deep-path checkpoints in these classes; their timing relative to emerging difficulty; quality of named evidence; reviewer judgement | Amend B1 (tighten the classes, or count them toward B2) |
| F12 | A theorem or binary verdict was forced onto genuine discovery | Predeclared mode, criteria, artifacts, and review rationale | Amend mode choice or §6.1 criteria |
| F13 | Formalism or example volume passed as capability without demonstrated content | Theory contract, examples, consequences, and claimed progress | Amend payoff and generalization checks |
| F14 | Process completion or mode changes concealed absent learning or erased unfavorable records | Before/after records, profile changes, findings, and resource decisions | Amend completion/finding separation or transition rules |
| F15 | An autonomous run continued past a stop condition, or its closing-point reviews did not re-rank the roadmap when evidence warranted (§9.4) | Run reports; closing-point review records; roadmap history | Amend §9.4 stop conditions or review requirement |
| F16 | Premature or excessive formalization, or overstated formal coverage | Compare the target, decision at stake, cheaper check, effort cap and actual evidence with §8.5 | Amend §8.5 or its application in the operating prompt |

**Scoring F16.** Apply when proof-assistant work is proposed, performed or cited. Count starting outside either permitted case, continuing after a material change without reassessment, treating an optional proof as a release blocker, or claiming coverage beyond the checked statement. Set the materiality threshold before the pilot. Use existing records. A justified attempt that finds a flaw or ends at its cap is legitimate. A changing draft checked on paper alone needs no deferral record. If no decision or evidence arose, mark this optional rule unexercised and exclude it from the applicable set.

**End decision**, applied mechanically to the reviewer-scored table (F1–F11 plus applicable F12–F16):

- **Retain unchanged** only if no applicable marker was crossed, F3 was assessable, and B1–B4 each fired. Any unexercised theory or exploration mode rule (added in v1.6) remains inconclusive for that mode. Any inconclusive or unassessable applicable item, including an unresolved reviewer–operator disagreement, also blocks this outcome.
- **Simplify** if F1, F2 or F7 crossed.
- **Amend a named rule** if F3–F6, F8, F9, F11, or applicable F12–F16 crossed; state the change.
- **Rerun** if no amendment or simplification applies and a required assessment remains inconclusive or unassessable. Adjust the cadence, program or judge within the rerun cap. Leave unexercised optional rules explicitly untested.
- **Rerun cap:** at most three pilots in total. Afterwards, record still-unexercised rules as untested and keep them as labeled (~) defaults or remove them.

Simplify and amend may combine (e.g. simplify and amend B2); rerun never combines with either, and simplify or amend takes precedence over rerun.

**During the pilot**, revise mathematical plans freely but log policy amendments for the end. Fix a real logical error or intolerable operational problem immediately, preserving the old rule and logging a protocol deviation. Score a rule changed mid-pilot as inconclusive for the period after the change, since those data no longer test the frozen policy.

**At the end**, review all decisions, including parked and abandoned work, and whether documentation helped. Do not assign the strategy an overall success probability, or turn historical examples into another tuning loop.

### 10.4 Rule register

The basis of the main rules, and what would count against each in the pilot. Rules not listed here (§3, §4.3, §7.2, §7.4, §7.6, §9.1, §9.2) have no separate register entry; treat their basis as (~) Design unless the section says otherwise.

| Rule | Basis | Pilot observation counting against it |
| --- | --- | --- |
| Three distinctions (§0) | (+) Logical | None expected; a logical counterexample would require correction |
| Obstruction taxonomy, partial-order map (§2) | (+) Logical, plus [S1] for attention to limitations | F9 ambiguity events in classifying obstructions |
| Staged novelty verdicts (§4) | (~) Design: avoids overclaiming originality | Late subsumption despite completed screen |
| Scenario model, conditional decomposition (§5) | (+) Identity; (~) usefulness | Unused, or produced false precision without changing choices |
| Probe structure, toy and computational discipline (§6) | (+) For the logical transfer rules; (~) for the format | F1, F2 |
| B1 | (~) Design: makes forecasts and misses assessable | F3, F4, F9, F11 |
| B2 | (~) Design: forces comparison after repeated misses | F5, F6, F10 |
| B3 | (~) Design: surfaces drift into constant-tuning | F7, F10 |
| B4 | (~) Design: sunk-cost guard; standard decision logic | F8, F10 |
| Claim dimensions, verification by dependency (§8) | (+) For separating correctness from publication; [S3] for computation in proof; (~) for prioritization | Invalid critical claims reached downstream work unflagged |
| Documentation profiles and allowance (§9.3) | (~) Design | F1, F2, F14 |
| Modes and theory/exploration contracts (§1.1–1.3) | (~) Design; (+) distinction between definitions, examples, and general claims | F12, F13, F14 |
| Completion/finding separation and generalization checkpoint (§6.1) | (~) Design; (+) protocol completion does not imply a mathematical conclusion | F12, F13, F14 |
| Working premise on expert attention (Scope) | (~) Adopted from direct experience; not measured | A §8.6 request answered on its merits, or a venue channel for AI-assisted work, triggers revisiting the premise (not a pilot failure) |
| Self-verification ladder (§8.5) | (~) Design; (+) formal statements must match the intended theorem [S3] | F1; F16; F13 (audits or formalization of safe steps reported as verification); a critical error later found by a reader in a step the verification table marked as checked |
| Dissemination ladder and review triggers (§8.6) | (~) Design under the working premise | Review requested without a trigger; a result meeting a trigger left unrequested without a recorded reason; F1 |
| Machine-readable records (§8.6) | (~) Design | Claims file out of step with the manuscript; a published claim cited as settled despite its recorded status; F1 |
| Autonomous runs (§9.4) | (~) Design: fewer approval interruptions while keeping a recorded review at each closing point | F8; F15; a claim later found invalid that a run built on without a recorded self-check |

## 11. Templates (continued)

### 11.5 Pilot pre-registration block

```markdown
## Pilot pre-registration
- Policy version frozen: <strategy version>; start date; pilot number in sequence (maximum 3):
- Operator; pilot reviewer(s); mathematical reviewer(s), if different:
- F3 judge (domain-competent), or "none — F3 unassessable":
- Program (long-horizon); research modes and scored target types; probe queue:
- Applicable markers F12–F14 by mode, F15 for autonomous runs and F16 for formalization decisions or coverage claims. Specify the scope for each.
- Window: deep-path review limit <8>; probe review cap <12>; calendar ceiling <16 weeks>; minimum deep-path reviews for B1–B2 conclusions <4>
- Checkpoint cadence and its justification:
- Budgets: research; verification; protected-work allowance; documentation allowance (<~10%>):
- Failure-mode markers (what counts as "material"):
  - F1:
  - F2:
  - F3:
  - F4:
  - F5:
  - F6:
  - F7:
  - F8:
  - F9:
  - F10 (which rules count as exercised, so a rule that never fires is recorded as inconclusive):
  - F11:
  - F12 (if applicable):
  - F13 (if applicable):
  - F14 (if applicable):
  - F15 (if applicable):
  - F16 (if applicable, define material wasted effort and misleading coverage):
- Logs kept: effort; forecasts and outcomes (all five classes, with decision dates and named evidence); rule-firing; departures; ambiguity events
- Reviewer sign-off; date:
```

### 11.6 Pilot end assessment

```markdown
## Pilot end assessment
- Deep-path reviews completed; probe reviews; end trigger (reviews / budget / ceiling):
- Protocol deviations (with preserved previous rules):
- Reviewer scoring (made before seeing the operator's scoring), F1–F11 and applicable F12–F16: occurred / not / inconclusive / unassessable, with evidence
- F3 judge and their scoring (or "unassessable"):
- Operator scoring, F1–F11 and applicable F12–F16:
- Disagreements and resolution (unresolved → inconclusive):
- Rules fired: B1 <n>, B2 <n>, B3 <n>, B4 <n>; decisions changed by each:
- Decision mapping applied: retain / simplify / amend <rule> / rerun — and why
- What remains unknown:
```

## 12. Version history

### Changes

| Version | Main changes |
| --- | --- |
| v1.13 (2026-12-31) | §8.5: audit rounds, the manuscript review and the edit plan run through `SHARED/cross-review` (root `CLAUDE.md`). |
| v1.12 (2026-12-16) | §8.5: "substantive change" defined; model family counted relative to the drafter; relation to the manuscript review stated; transition for older Lean pilots. §8.6: public repository needs the stable review first; outreach drafts held until a trigger. Use prompt v1.9, file convention v1.4 and compute policy v1.2. |
| v1.11 (2026-12-16) | Consistency corrections and updated cross-references. |
| v1.10 (2026-12-13) | Limited Lean to final manuscript review or key results (§8.5). Clarified evidence and autonomous decisions. Added pilot marker F16. Use prompt v1.7, file convention v1.3 and evaluation v1.10. |
| v1.9 (2026-12-11) | Autonomous runs added to the core file (§9.4), with session-start review, stop conditions S1–S8 and session handoffs. Failure mode F15 added to the pilot table, pre-registration block and end decision. Rule register: one entry added. |
| v1.8.1 (2026-12-09) | Machine-readable records added to §8.6: claims file required at the public-repository rung, formal statements contributed to shared registries where feasible, negative results, status on every claim. Template §11.11. Rule register: one entry added. |
| v1.8 (2026-12-09) | Working premise that expert review attention is saturated by AI-assisted claims, with consequences and a revisit condition (Scope). Checklist step 9. Value screen and novelty report (§4.1–§4.2). Review-evidence and dissemination entries expanded (§8.1); review packet extended (§8.4). New §8.5 self-produced verification ladder (statement audit, adversarial audit with stop rule, computational checks, risk-first formalization with verification table, author vouching gate) and §8.6 dissemination ladder with review triggers, status discipline and corrections. Adversarial-auditor contract (§9.2). Templates §11.8–§11.10. Existing section numbers unchanged. Rule register: three entries added. |
| v1.7 (2026-11-10) | Split into a core file (§0–§9, working templates, sources) and an evaluation file (pilot, rule register, pilot templates, version history, Appendix A); section numbers unchanged, stubs left in the core. Rule clarifications: probe card has six setup fields plus completion fields; revise keeps the miss count on the same path, and only a material change of method family or target starts a new path (§7.3, B1); rerun never combines with simplify or amend, which take precedence; pilot freeze allows logged deviations, and inconclusive items block "retain unchanged"; F10 marker added to pre-registration; rule register scope stated; unavailable backtest files flagged in A.6; probe-review cap default stated; A.7 cases relabelled and one computation-heavy case added; "A1–A7" replaced by a pointer to the v1.1 row; glossary added to §0. |
| v1.6 (2026-10-29) | Broadened purpose and checklist to problem solving, theory building, and exploration. Added mode transitions, theory/exploration contracts, concept maps, novelty screening for evolving questions, completion/finding separation, generalization checkpoints, and framework maturity review. Lightweight documentation is now the default; B1–B2 forecast/count machinery is an explicitly selected accountable profile, and the pilot is optional policy evaluation. Added mode-specific verification, AI contracts, templates, and pilot failure modes F12–F14. Sources and historical appendix retained without new verification; no claim that this policy is validated. |
| v1.5.1 | Exhaustive checkpoint classes ("stopped on evidence" added; "not attempted" must be pre-dated; "missed" residual). F11 added. Named domain-competent F3 judge. B3 aligned with F10. At most three pilots. The condensed edition itself only shortened wording; the changes above are the rule changes. |
| v1.5 | Defined miss count. Artifact-based capability milestones. Procedural rationale for B1–B4. Documentation tiers and overhead allowance. Rule register. Pilot counted in deep-path reviews, with non-operator reviewer, pre-registered failure modes and a mechanical end mapping. |
| v1.4 | Confidence, effort and completion criteria in forecasts. Two misses trigger reassessment rather than presumptive parking. B3 broadened to learning. B4 retains assets and excludes sunk expenditure. Appendix A separates justification from outcome. B2 historical scoring gated on milestone evidence. Determinacy quotas and outcome-based "vindication" removed. Frozen prospective pilot added. |
| v1.3.1 | Appendix A (backtest protocol) added; no rule changes. |
| v1.3 | B1–B4 introduced. At that stage B1 was "binding" and B2 was a burden-shift with written override; both were softened in v1.4. Motivated by Run 2, which is unverified. |
| v1.2 | Contribution-specific evidence replaced the universal ranking. Partial order replaced the lattice model. Conditional-probability scenario model. Evidence-sensitive stopping. Inconclusive probe outcomes. Computational proof recognized. Separate claim dimensions. Dependency-based verification. Protected long-horizon work. Operating checklist. |
| v1.1 | Seven amendments: substantive sharpening, patience, reconsidering familiar tools, trigger-based reentry, cheap probes, explicit reductions, method/program separation. Retained since v1.2 as conditional rather than universal rules. |

## Appendix A. Retrospective review protocol

This protocol examines historical decisions as a source of possible defects, not as a reliable performance benchmark. Design choices are (~), unsourced. Case facts require dated sources; this revision does not verify the previously reported runs or candidate histories.

### A.1 Separate three questions

1. **Policy behavior:** what would the frozen rule require, recommend, permit or leave unresolved?
2. **Contemporaneous justification:** was that behavior justified by evidence and feasible alternatives available at the decision date?
3. **Outcome compatibility:** was it compatible with the route that eventually succeeded or failed?

(+) These questions are distinct. Eventual success does not establish that an earlier continuation was justified, and failure does not establish that a risky attempt was unjustified. A sound allocation decision can have an unfortunate outcome.

A retrospective case can expose a logical defect when a rule contradicts established information available at the time. It may also reveal ambiguity or practical burden. It cannot directly observe what would have happened under an unchosen policy.

### A.2 Case selection and comparison sets

Use successes, stalled or abandoned routes, barriers and disputed claims as **comparison cases**, not as experimental controls with a known optimal action.

Freeze selection reasons before scoring. Include short and long efforts, conceptual and computational work, and decisions without decisive evidence. Favor dated records of actual options, resources and uncertainty.

A held-out historical case can reduce direct tuning to that case, but it is not blinded when reconstructors know its outcome. Record prior familiarity. Do not call a case an untouched holdout if it motivated a rule or was previously scored.

If the historical researcher's budget, objective or alternatives differ from the intended user, record that limitation. Do not assume the same allocation policy should apply unchanged.

### A.3 Reconstruct the knowledge state before judging it

For each decision date, record dated evidence for:

- known results, barriers, tools and proof status;
- actual feasible actions, objectives, resources and constraints;
- relevant failed attempts and their scope;
- checkpoint expectations, criteria, effort and confidence, when recorded;
- information that became available only later.

Keep subsequent outcomes in a separate field. Where feasible, have the initial assessment made without the outcome summary, while acknowledging prior familiarity.

**B2 assessability gate:** B2 can be assessed only with contemporaneous expectations, completion criteria, effort and chronology sufficient to classify checkpoints under the B1 counting rule.

- A documented proxy may support a qualified assessment if its limitations are explicit.
- Missing confidence limits interpretation of the misses.
- Missing evidence of expectations or effort can make B2 entirely unassessable.

Never manufacture two milestones after learning the outcome. Mark **not assessable** when evidence is insufficient. A hypothetical scenario using invented checkpoints may test internal consistency, but it is not a historical backtest result.

### A.4 Scoring without outcome-defined correctness

Score generation, allocation, novelty and verification separately when relevant.

| Axis | Allowed entries |
| --- | --- |
| Policy behavior | Requires / recommends by default / permits / silent / conflicting rules |
| Assessability | Adequate / qualified proxy / insufficient |
| Contemporaneous justification | Supported / contradicted / indeterminate |
| Eventual outcome compatibility | Compatible / incompatible / mixed / unknown |
| Confidence | High / moderate / low, with reasons |
| Default departure | Supported / contradicted / indeterminate / not applicable |

Use "contradicted" only when available evidence establishes a conflict, such as relying on a refuted required lemma; allocation quality will often be indeterminate. Score the default and a justified departure separately, cite the exact rule, and report rule conflicts rather than choosing a favorable reading. A heuristic that could accommodate a known winning idea does not show a researcher would have generated it.

**Report:** assessable and unassessable counts with reasons; supported, contradicted and indeterminate judgments by decision type; logical conflicts and unsupported directives; directive frequency (no quota); outcome incompatibilities, separately from decision defects; missing information and sensitivity to reconstruction. "False stop" or "false continuation" labels need an evidential standard stronger than the outcome.

**Review criteria:** investigate every contradiction, justify strong directives from contemporary evidence, compare old and new rules on the same evidence, and separate rule changes from scoring changes. More determinacy is not inherently better; there is no minimum directive rate.

### A.5 Procedure

1. Freeze the policy and case list.
2. Build sourced case cards, keeping contemporary information separate from later outcomes.
3. Apply the assessability gate, especially for B2.
4. Record policy behavior and justification before comparing eventual outcomes.
5. Examine contradictions, ambiguity and sensitivity to uncertain reconstruction.
6. Propose only targeted corrections, and check whether they create new problems elsewhere.
7. Record what remains unknown. Prefer the bounded prospective pilot over repeated historical tuning.

Where feasible, a second scorer who did not build the case cards scores independently, as in the pilot (§10.3).

The absence of detected contradictions is not validation. A benign outcome cannot rescue a logically invalid rule, and an unfortunate outcome cannot by itself discredit a justified decision.

### A.6 Prior run reports (unverified historical record)

**Run 1 (v1.1; `strategy_backtest_solved_problems.md`, not in this repository; its claims cannot be checked here).** 12 success cases: cap set, sensitivity, Poincaré, Fermat, bounded prime gaps, sphere packing (dim. 8), Hirsch counterexample, Erdős discrepancy, Kahn–Kalai, union-closed sets, Kepler, Kakeya in ℝ³. Compatibility scoring; no controls or holdout; unsourced. Reported 4 false stops on long programs (sensitivity, Poincaré, Fermat, Kakeya); motivated the seven v1.1 amendments (§12) without a holdout.

**Run 2 (v1.2; `strategy_backtest_v1_2.md`, not in this repository; its claims cannot be checked here).** The same 12 plus 7 controls (P vs NP barriers, sieve parity, Lamé, Whitehead's false proof, de Branges on RH, post-Kummer Fermat, Collatz) and 2 verification controls (Jacobian conjecture, abc/IUT). Directive scoring; same reconstructor; unsourced. Reported zero D✗, hard-evidence controls D✓, soft-middle allocation mostly P or I. Motivated B1–B4, so no version from v1.3 on has been tested by this protocol.

**Run 3 (v1.3 holdout): not run.** Its outcome-based scoring is superseded; do not translate old D✓/D✗ scores into justification judgments. Priority goes to the pilot.

### A.7 Candidate holdout cases (not yet reconstructed or scored)

These candidates are unsourced and drawn from general knowledge. (~) Details must be checked against dated sources while writing case cards. Inclusion is not a scoring commitment; freeze the final list first (A.2).

**Success candidates**

| Case | Type | Tests |
| --- | --- | --- |
| Hadwiger–Nelson lower bound 5 (de Grey, 2018; Polymath16) | Computation-heavy construction, outsider | Probe budget; computation in proof (§8.3) |
| Duffin–Schaeffer conjecture (Koukoulopoulos–Maynard, 2019) | Long program, new structural input | Long-horizon expectations (B1/B2) |
| Kelley–Meka bounds for 3-term progressions (2023) | Sudden improvement over a stalled Fourier program | Soft-middle allocation; revisiting a method |
| Erdős–Faber–Lovász for large n (2021) (~) | Absorption / nibble methods in a mature area | Transplant and fast-follow |
| Ringel's conjecture (2020) (~) | Long-open combinatorics, new embedding techniques | Generation moves |
| Bieberbach conjecture (de Branges, 1985) | Outsider-style proof, verified by others | Verification of an unexpected claim; contrast with control de Branges/RH |
| Mordell conjecture (Faltings, 1983) | Long program, decisive new tools | Long-horizon allocation |
| Boolean Pythagorean triples (Heule–Kullmann–Marek, 2016) (~) | Computation-heavy proof by SAT solving, with a checkable certificate | Computation in proof (§8.3); scope of a computational claim |

**Stall, barrier and disputed-claim candidates**

| Case | Type | Tests |
| --- | --- | --- |
| Tao's averaged Navier–Stokes blowup (2014) as a barrier | Proved barrier for a method class | Barrier handling outside number theory and complexity |
| Binary Goldbach via the circle method (minor-arc obstruction) | Soft-evidence case: stall with a known structural reason | Soft-middle redirection |
| Lonely runner conjecture: case-by-case progress (~) | Soft-evidence case: examples without a general mechanism | Drift prompt (B3) |
| A contested or retracted claimed proof in a new field (select with sources) | Soft-evidence case: verification | Claim-management robustness |

**Balance check before freezing:** at least 3 soft-evidence cases (the three so labelled above), 2 outsider cases (de Grey, de Branges), 2 computation-heavy cases and 2 long programs that succeeded.

### A.8 Templates

**A.8.1 Case card**

```markdown
## Case: <name>
- Selection reason; decision date(s); policy version:
- Objective, resources and feasible alternatives at that date:
- Contemporary knowledge and dated primary sources:
- Actual expectations, criteria, confidence and effort records:
- Proxy assumptions; missing evidence; B2 assessable under the B1 counting rule? why:
- Decision type: generation / allocation / novelty / verification
- Hindsight leakage risks and prior familiarity:
- Later outcome (kept separate from decision assessment):
```

**A.8.2 Scoring sheet**

```markdown
## Assessment: <policy version> × <case>
- Decision and exact rule:
- Policy behavior:
- Assessability and missing information:
- Contemporaneous justification: supported / contradicted / indeterminate
- Evidence and confidence:
- Default departure: assessment and reason
- Eventual outcome compatibility (separate):
- Sensitivity to reasonable alternative reconstructions:
- Second scorer (if any) and disagreements:
```

**A.8.3 Run record**

```markdown
## Run: <name>
- Date, scorer(s), frozen policy and case list:
- Prior exposure; held-out status and its limitations:
- Sources and protocol deviations:
- Assessable / qualified / insufficient counts:
- Justification judgments by decision type:
- Logical defects, unsupported directives and ambiguity:
- Outcome compatibility (not decision-quality scores):
- Corrections proposed; evidence still needed:
```

### A.9 Threats to validity

| Threat | Effect | Mitigation |
| --- | --- | --- |
| Outcome bias | Success is mistaken for a justified earlier choice | Separate justification and outcome axes |
| Hindsight | Winning ideas or milestone expectations are reconstructed as obvious | Dated records; explicit missingness; assessability gate |
| Selection | Continued paths have observed outcomes while parked paths often do not | Record missing outcomes; avoid threshold inference from continuation success |
| Overfitting | Rules are repeatedly adjusted to familiar cases | Freeze rules; document prior exposure; prospective pilot |
| Shared judgment | One reconstructor or operator repeats the same assumptions | Independent second scorer; non-operator pilot reviewer scoring blind-first |
| Unsourced history | Inaccurate chronology produces confident scores | Require primary sources for consequential judgments |
| Metric gaming | More directives or easier milestones appear to improve performance | No determinacy quota; F3 (domain-competent judge) and F11 in the pilot; review utility, difficulty and effort |
| Unexercised rules | A rule appears to pass because it never fired | F10: treat as inconclusive; rerun with adjusted cadence or program |
| Unobserved alternatives | Chosen-path success is mistaken for superiority | Record alternatives and acknowledge unknown counterfactuals |

Prior runs are retained for provenance. Their reported findings require reassessment under this protocol before being treated as decision-quality evidence.

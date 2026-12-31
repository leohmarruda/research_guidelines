# Evaluating the algorithmic research strategy

*Version 1.2, 2026-12-18. Optional companion to `algorithmic_research_strategy_v1_3.md` (STRATEGY). Adapted from Mathematical Research Strategy Evaluation v1.10. Section numbers preserve corresponding references. This file is not required for ordinary research.*

*Version 1.2: version references updated; see the strategy for the substantive change.*

## 10.3 Bounded prospective pilot

**Purpose:** discover policy failure modes, ambiguity, overhead and whether rules change decisions. This is not a causal test of research productivity or algorithm quality. Successful research does not validate the strategy; failed research does not refute it. All procedural thresholds below are (~), unsourced defaults, to be frozen before the pilot. Do not score a rule's absence of opportunity as a pass.

### Design and roles

Select the accountable profile for this pilot. Choose one coherent deep path and a bounded probe queue. Specify modes (STRATEGY §1.1), task contract, primary contribution, comparison, budgets, checkpoints and criteria before starting. Score theoretical, empirical, discovery and verification targets separately. Do not require a full implementation or benchmark for theoretical work. Scope applicable markers in advance and add project-specific ones only if observable.

**Window:** earliest of eight deep-path reviews, resource budget exhaustion, or 12 weeks; separate probe cap of 12. These are starting defaults, not evidence for optimal cadence. Set cadence by natural work grain; a pilot with fewer than four deep-path reviews is inconclusive for B1/B2. If shorter empirical cycles dominate, a shorter predeclared calendar ceiling is permissible, but preserve the minimum reviews and independent assessment. Do not manufacture trivial checkpoints. Record compute budget, protected research effort and policy overhead.

Roles: operator; at least one non-operator policy reviewer; named domain-competent milestone difficulty judge (may be reviewer); domain reviewer/benchmark or code auditor as appropriate. Reviewer checks preregistration, audits after reviews 3–4, and scores before seeing operator's scores. Mid-pilot audit corrects missing logging but not rules; record changes to policy as deviations. Without a competent difficulty judge F3 is unassessable, blocking retain unchanged. Disagreements unresolved after evidence comparison are inconclusive. Model audits may supplement but must not be counted as independent human review; if reviewer roles cannot be filled, call it an informal self-evaluation rather than a completed accountable pilot.

Freeze policy, marker thresholds, applicable mode set, scope and evaluation window before starting. Budget for research, verification, benchmarking, protected work and administration separately. Use existing records whenever possible. Avoid redesigning tests in response to results. A real logical or safety defect should be corrected immediately with versioned deviation; affected rule evidence after change is inconclusive for the frozen policy. Mathematical/algorithmic research plans may evolve normally under the policy; do not confuse them with policy amendments.

### Pre-registered failure modes

For each applicable marker, define what counts as material, the source of evidence and judge. F1–F11 are inherited governance risks; F12–F16 extend the original mode, autonomy and formalization concerns; F17–F26 are algorithm-specific. Mark inapplicable only by the predeclared scope, not because a bad result appeared.

| ID | Failure mode | Evidence and interpretation | If material → |
| --- | --- | --- | --- |
| F1 | Administrative overhead exceeds allowance | Time/effort log; distinguish necessary science/test work | Simplify records or tiers |
| F2 | Protected work fragmented | Operator/reviewer notes; avoid arbitrary test-level reviews | Simplify cadence |
| F3 | Trivial milestones selected to avoid misses | Forecasts and difficulty judge; compare actual challenge | Amend B1 |
| F4 | Miscalibrated forecasts ignored | Forecast versus outcome by target kind, update history | Amend B1 guidance |
| F5 | B2 reassessment changes no information or plan | Reassessment notes, feasible alternatives | Amend/simplify B2 |
| F6 | B2 defaults overridden without reason | Departure log | Amend B2 recording |
| F7 | B3 only relabels drift | Subsequent resource allocation and decision | Simplify/drop B3 |
| F8 | B4 uniform yes or unreasoned | Actual comparison/alternative notes | Amend/drop B4 |
| F9 | Rule ambiguity prevents decision | Ambiguity event, exact wording and context | Amend named rule |
| F10 | Applicable rule never exercised | Rule-firing and opportunities log | Inconclusive, not passed |
| F11 | Not-attempted or stopped-on-evidence used to evade misses | Timing, evidence, criteria and B1 classes | Amend B1 |
| F12 | Positive result forced on genuine discovery | Mode, protocol, expectation vs finding | Amend §§1,6.1 |
| F13 | Formalism, code or example volume presented as capability | Contract/payoff, actual artifacts/claims | Amend §§1,6,7.1 |
| F14 | Completion or mode change conceals failure | Earlier criteria, records, revision identity | Amend transition/completion rules |
| F15 | Autonomy exceeds stops or skips meaningful reprioritization | Run logs, scope and roadmap changes | Amend §9.4 |
| F16 | Premature formalization or overstated coverage | Decision at stake, cheaper check, cap, exact statement/model vs result | Amend §8.5 |
| F17 | Specification drift | Version history, input/access, output guarantees and baseline comparison; silent weakening or hidden stronger assumptions | Amend §1.2, C1/C6 |
| F18 | Weak or mismatched baseline | Competence/configuration, same model or quality/resource conditions; missing alternative that materially changes claim | Amend C1, §6.4 |
| F19 | Premature optimization or overinvestment in infrastructure | Cost diagnosis, effort, alternatives, B3/B4 | Amend C2/C3, §6.2 |
| F20 | Hidden cost or invalid complexity comparison | Input encoding, bit growth, preprocessing, output, queries, memory, model | Amend C6, §6.5 |
| F21 | Benchmark leakage, selection or overfitting | Development/held-out split, protocol changes, excluded runs, fresh regime results; not simply failure to generalize | Amend C5, §6.4 |
| F22 | Verification mismatch or shared-error blindness | Proof vs code/contract, independent checker rationale, evidence invalidation; incorrect outputs claimed certified | Amend C4, §§8.1–8.3 |
| F23 | Irreproducible empirical evidence | Exact versions, inputs, commands, raw results, environment, rerun scope; distinguish nondeterminism from missing evidence | Amend §§6.3–6.4 or FILES §4 |
| F24 | Prototype accumulation or loss of useful references | Candidate inventory, role, maintenance cost, reference/negative artifacts | Amend C3/C7, §9.1 |
| F25 | Performance objective crowds out consequential theory | Mode/target, protected budget, rejected alternatives, unsupported insistence on prototype or benchmark | Amend §§1,5,6.2,7.4 |
| F26 | Claim scope distorted by uncertainty or failures | Timeout/censoring, quality mismatch, invalid extrapolation, statistical/model assumptions | Amend §§6.4–6.5, C5/C6 |

**Scoring guidance:**

- F16 applies if formal verification is proposed, performed or cited. Count material effort outside either eligible case, continuing after material change without reassessment, treating optional formal proof as a release blocker, or claiming more coverage than checked. A justified attempt ending at cap or revealing error is legitimate. Ordinary exploratory solver use is not automatically formal verification.
- F17 applies to contract changes and claims about represented or accessible inputs. A new explicitly scoped contract can be valid research; silently presenting it as the original target is the defect.
- F18/F20 apply to material comparative or resource claims, including theoretical-only claims; do not require executable baselines for theoretical contributions. F21/F23/F26 apply to relevant empirical work, with F26 also applying to invalid theoretical extrapolations. A held-out failure honestly scoped is informative, not itself a policy failure. An already known public suite is not blind. Where data reuse is unavoidable, label it and restrict conclusions.
- F22 applies to consequential code, certificate and algorithm claims. A newly found bug does not prove defective policy; assess whether the policy let a known risk or unverified dependency propagate as established or failed to invalidate affected claims. Independent implementation is valuable only where feasible and relevant; shared assumptions are visible.
- F25 guards against bias toward easy benchmark wins. Judge relative to the declared contribution and alternatives, not a universal hierarchy of proof and experimentation.
- C1–C7 gate opportunities and exercise are logged separately. C7 does not require retaining every abandoned prototype. A correctly scoped departure is not a defect merely because a default was not followed.

### End decision

Each reviewer scores applicable markers occurred / not occurred / inconclusive / unassessable, with evidence. Operator scores separately. Use this mechanical decision mapping (adapted from source):

- **Simplify** if F1, F2 or F7 materially crossed.
- **Amend named rule(s)** if F3–F6, F8, F9, F11, or applicable F12–F26 materially crossed. If an individual table row offers simplification, record specific action under amend or simplify as appropriate.
- **Retain unchanged for the assessed scope only** if no applicable marker crossed, F3 was assessable, B1–B4 were exercised, and all applicable required marker assessments and C-rule opportunities are conclusive. Unexercised applicable rules remain inconclusive; genuinely inapplicable mode-specific rules remain untested, never validated.
- **Rerun** if no amendment/simplification applies but required assessment remains inconclusive or unassessable; adjust program, cadence or reviewer within cap. At most three pilots in total for the same policy evaluation program; afterwards preserve untested rules as (~) defaults or remove them. A materially amended policy is a new version, not retrospective validation.

Simplify and amend may combine; they take precedence over rerun. No aggregate success probability, no claim of causal improvement. Report reviewer disagreements, scope, opportunities, effort, actual decisions changed and remaining unknowns. Review parked/abandoned paths and whether evidence or documentation helped. A pilot can reveal a defect even if most work succeeds.

## 10.4 Rule register

| Rule/group | Basis | Evidence against application or design |
| --- | --- | --- |
| Distinctions (§0), separate evidence (§8.1) | (+) logical distinctions | Conflation of proof, implementation, finite checks, publication or performance |
| Task contract (§1.2) | (+) need for defined task/model to state guarantees; (~) proposed fields | F17, F20; unnecessary overhead F1 |
| Modes and theory/exploration (§1) | (~) design; (+) observation vs general claim | F12–F14, F25 |
| Coverage/dependency and partial order (§2) | (+) scoped comparisons and logical dependencies; (~) table usefulness | F9, F18, F22, F24 |
| Candidate menu (§3) | (~) idea-generation design | Mechanical use, repeated uninformative candidates, F24 |
| Novelty/value screen (§4) | (~) staged screen design; (+) correctness ≠ novelty | Late avoidable subsumption; weak comparison despite completed screen |
| Scenario model (§5) | (+) conditional-probability identity; (~) decision usefulness | False precision or no decision value |
| Probe and theory–implementation loop (§6.1–6.2) | (+) completion ≠ finding; (~) process | F1–F2, F12–F14, F19, F25 |
| Tests, benchmarks and cost analysis (§6.3–6.5) | (+) finite scope, resource model and guarantee distinctions; (~) protocol defaults | F17–F18, F20–F23, F26 |
| B1 | (~) assessable forecasts | F3, F4, F9, F11 |
| B2 | (~) forced comparison after misses | F5, F6, F10 |
| B3 | (~) drift prompt | F7, F10 |
| B4 | (~) fresh allocation comparison | F8, F10 |
| C1 baseline | (~) practical decision gate; (+) improvement requires meaningful comparator | F18, F17 |
| C2 diagnose | (~) optimization allocation | F19 |
| C3 structural alternative | (~) counter to local tuning | F19, F24 |
| C4 independent validation | (~) risk-based choice; (+) scope distinctions | F22 |
| C5 generalization | (~) testing design; (+) bounded evidence | F21, F26 |
| C6 full cost | (+) bound depends on model/measure; (~) review gate | F20, F26 |
| C7 preserve assets | (~) asset retention policy | F24 or overhead F1 |
| Verification by dependency, audits (§8.2–8.5) | (+) exact scope and dependencies; (~) risk-prioritization and model rounds | F16, F22, F23, critical missed flaw |
| Dissemination (§8.6) | (~) expert-attention premise and staged gates; (+) status not validity | Review sought without trigger, missing status, F1 |
| AI contract, profiles, autonomy (§9) | (~) design | F1–F2, F8, F14–F15; claims relying on invented execution |
| File convention | (~) layout choices; (+) version attribution | F1, F17, F22–F24, stale evidence carried forward |

Rules not listed separately inherit (~) design status unless a logical distinction is specified. No algorithmic-specific source or historical case was verified for this v1.0; do not treat adaptation from mathematics as validation. Review expert-attention premise when access to specialist channels changes; this is a revisit trigger, not an adverse pilot outcome by itself.

## 11.5 Pilot preregistration template

```text
Policy version/hash; pilot number; start date:
Operator; policy reviewer(s); domain difficulty judge; domain auditor:
Program / deep path / primary contribution / contract version:
Modes and scored target types; probe queue; baselines; unresolved novelty:
Window: deep reviews <8>, probes <12>, calendar <12 weeks>, min <4 reviews>:
Cadence and justification; protected-work cap; research/compute/verification caps:
Administrative overhead allowance (<~10% default):
Benchmark/correctness scope; policy rules applicable to each mode:
For F1–F26: applicable Y/N + reason; materiality marker; evidence and judge:
B1–B4, C1–C7: expected opportunities and exercise criteria:
Logs: effort, forecasts, five outcomes, decision dates, departures, ambiguity,
contract revisions, executed checks, benchmark deviations, rule firing:
Midpoint audit timing; reviewer sign-off/date:
```

## 11.6 Pilot end assessment template

```text
Version/pilot; actual window and end trigger; deep reviews and probes:
Effort by category; planned vs actual; scope and deviations:
Reviewer scores (before seeing operator): F1–F26 applicable / occurred /
not occurred / inconclusive / unassessable, evidence and materiality:
Domain judge assessment (F3) and limitations:
Operator scores, same format; disagreements and resolution:
B1–B4 and applicable C1–C7: opportunities, fires, decisions changed:
B1 forecasts/outcomes by target type; calibration limits; B2 reviews:
Not exercised/unassessed rules; theoretical vs empirical outcome summaries:
Decision mapping: simplify / amend / retain in assessed scope / rerun;
exact changes and justification; unknowns; preserved evidence paths:
```

## 12. Revision notes

v1.0: preserves prospective failure-mode discovery, B1–B4 assessment, independent scoring, freeze/deviation discipline, limited reruns and distinction between policy and outcome. Adds computational modes, C1–C7 register, contract/baseline/benchmark/cost/implementation risks (F17–F26), explicit theory-bias check, shorter adjustable pilot ceiling and computational provenance. The original mathematics-specific retrospective narratives are not evidence for algorithm research and are not copied. No prospective or retrospective pilot was conducted for this version.

## Appendix A. Retrospective policy review

This protocol is optional. Its purpose is to discover contradictions, ambiguity or burden, not infer how often unchosen strategies would succeed. Keep decision evidence dated and outcomes separate. Historical case selection and familiarity can bias judgment.

### A.1 Distinguish three questions

1. What would the frozen policy require, recommend, permit, forbid or leave unresolved at that time?
2. Was the action justified by contemporaneous evidence, resources and actual feasible alternatives?
3. Was it compatible with the eventual research outcome?

(+) These are distinct; a later successful algorithm does not establish that its earlier continuation was optimal. No evidence from later benchmark wins or newly available tools may be inserted into earlier knowledge.

### A.2 Case selection and knowledge state

Select and freeze cases for diversity before scoring: theoretical breakthroughs and barriers, failed mechanisms, practical wins and weak baselines, numerical/implementation errors, abandoned variants, generalization failures and genuine inconclusive investigations. Prefer dated records of decision alternatives, task contracts, models, candidate versions, baseline availability, data access, forecasts, effort, constraints and evidence. Include difficult long-horizon work and short probes. Record prior familiarity, selection rationale and difference between historical researcher resources and intended user. Do not call a known-outcome case blind or an untouched holdout. Historical examples are comparison cases, not experimental controls.

Reconstruct each decision date: available literature, known model assumptions/guarantees, hardware/tools, existing code and test status, actual feasible options, failed attempts and their scope, milestone expectations and actual effort where recorded. Record information arriving later separately. Where feasible have first assessment made without outcome narrative; acknowledge prior knowledge.

### A.3 Assessability gates

B2 requires contemporaneous expectations, criteria, planned/actual effort and chronology sufficient to classify B1 outcomes. Missing confidence limits calibration; missing milestones/effort may make B2 wholly unassessable. Never invent two misses afterwards. A documented proxy permits qualified analysis only with limitations. C1/C6 require evidence about model, contracts and available comparisons; C4 requires what was checked and how; C5 requires original input selection, prior access and claim scope; C2/C3 require what was known about bottlenecks and alternatives. If logs are absent, mark unassessable rather than assume compliance/failure. A hypothetical scenario with invented values tests internal consistency, not historical behavior.

### A.4 Scoring

| Axis | Allowed assessment |
| --- | --- |
| Policy behavior | requires / recommends by default / permits / forbids / silent / conflict |
| Assessability | adequate / qualified proxy / insufficient |
| Contemporaneous justification | supported / contradicted / indeterminate |
| Eventual outcome compatibility | compatible / incompatible / mixed / unknown |
| Confidence | high / moderate / low, with reason |
| Default departure | supported / contradicted / indeterminate / not applicable |

Separate generation, allocation, novelty, correctness, resource analysis, empirical measurement and verification as relevant. Use contradicted only when evidence available at the time establishes a conflict (e.g., required correctness guarantee already refuted). Often allocation is indeterminate. A rule that could accommodate the eventual successful idea does not show it would generate it. Score justified departures separately. Compare old and amended rules on the same evidence; do not silently change scoring to favor a revision.

### A.5 Procedure and output

Freeze case list and version. Build case cards with dated sources. Apply assessability gates. Score behavior and contemporaneous justification before eventual compatibility. Investigate contradictions and ambiguity, record sensitivity to uncertain reconstruction. Propose targeted changes only, test for conflicts elsewhere. Report counts and reasons for assessable/unassessable, supported/contradicted/indeterminate by decision type, rule conflicts, unsupported directives and scope. Outcome incompatibility is separate from decision defect. No directive-rate quota or optimal B2 threshold inferred from historical successes. No causal claim from a retrospective comparison.

### A.6 Illustrative synthetic stress cases (not historical evidence)

| Hypothetical case | Question to test in the policy |
| --- | --- |
| A real-RAM procedure assumes exact arbitrary-real equality; target has computable approximations only | Does §1.2 detect changed access model before complexity claims? |
| Pruning passes all small tests but loses a valid boundary solution | Do C4 and §8.2 invalidate dependent completeness claims without closing every related mechanism? |
| Fast approximate solver compared with exact solver at different output quality | Do C1/C6 require matched quality or report tradeoff? |
| Repeated tuning on one public suite yields improvement; fresh inputs fail | Does C5 prevent broad generalization while preserving the valid scoped observation? |
| Slow exhaustive solver remains reliable on small cases after a new heuristic wins | Does C7 preserve its distinct reference role? |
| Important theoretical path yields a reduction but no executable code | Does the policy accept the contribution without requiring a benchmark? |
| Stable critical invariant blocks multiple guarantees and cheaper tests cannot decide it | Does §8.5 allow narrowly scoped early formalization, without requiring it? |
| Two B1 misses on an ambitious protected path with new useful structural evidence | Does B2 require genuine reassessment while allowing justified renewal within cap? |

These are test prompts, not scored historical cases or validation results. Use case cards if performing an actual synthetic rule-consistency review.

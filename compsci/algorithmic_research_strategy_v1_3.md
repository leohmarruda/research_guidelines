# A general strategy for algorithmic research

*Version 1.3, 2026-12-31. Adapted from Mathematical Research Strategy v1.10 (2026-12-13). Companion documents: `algorithmic_research_prompt_v1_2.md`, `algorithmic_project_file_organization_v1_3.md` and the optional `algorithmic_research_strategy_evaluation_v1_2.md`.*

*Version 1.3: audit rounds, the manuscript review and the edit plan run through `SHARED/cross-review` (§11.8).*

*Version 1.2: adds a conditional human-rating validity check to benchmarking (§6.4).*

*Version 1.1: consistency corrections and updated cross-references.*

**Purpose.** Discover, understand, improve and validate computational mechanisms: algorithms, data structures, reductions, approximation methods, numerical procedures, search strategies and reusable algorithmic principles. Seek consequential, checkable progress rather than a large codebase or a large number of positive results.

**Scope.** A researcher or small AI-assisted team conducting theoretical or experimental algorithm research, including practical optimization. This is not a general software delivery methodology. Production engineering, deployment, security and interface work belong here only insofar as they bear on the research question. An algorithm can be a valuable theoretical contribution without a full implementation; an empirical improvement can be valuable without a better asymptotic bound. Neither should be reported as the other.

**Evidence convention:** (+) logically supported or supported by inspected evidence; (~) plausible design recommendation, uncertain effectiveness; (-) untested conjecture. All budgets, policy defaults and procedural rules below are (~), unsourced design choices unless stated otherwise. This policy has not been validated. Definitions and templates are conventions. The evaluation companion specifies how to investigate policy defects rather than assuming effectiveness.

**Expert attention.** Retain the mathematical strategy's working premise (~), based on experience rather than measurement: specialist review is scarce. Own the initial comparison and verification; ask for external review only on the triggers in §8.6, with a small, reproducible packet. Revisit this premise when useful review channels or collaborations become available. Do not mistake an AI audit for independent human review.

## 0. Operating checklist

Use this checklist in ordinary work; consult the detailed sections when a decision requires them. Start with lightweight governance (§9.3).

1. **Name the objective and mode** (§1): the computational task, intended contribution, closest comparison, principal uncertainty and effort available. Establish the minimum relevant problem contract (§1.2). Do not silently choose an easier problem.
2. **Locate the bottleneck:** specification, computability, structural insight, correctness, completeness, termination, complexity, numerical reliability, implementation, measurement, generalization, or novelty. Identify which uncertainty matters for the next decision.
3. **Map only enough to act** (§2): existing mechanisms, input regimes, dependencies, relevant lower bounds and practical baselines. Screen novelty and value before substantial investment (§4).
4. **Choose a portfolio:** normally one deep path, a small queue of probes and sufficient verification capacity. Retain a simple reference method when it serves a distinct purpose.
5. **Choose a discriminating increment** (§§5–6): proof, analysis, minimal prototype, experiment, literature comparison, or learning. Name the expected change, artifact, completion criterion, failure interpretation and effort cap. Do not mandate code or proof when the other is a cheaper decisive test.
6. **Perform the work:** use suitable tools, retain exact evidence, protect uninterrupted discovery time. Check critical claims before building substantial downstream work on them. Label what has actually run.
7. **At each closing point** (§§7,9.4), separate completion from finding; compare with the baseline and alternatives; apply B4, and B3 if drifting. Apply B1–B2 only in the accountable profile. Continue, revise, park, close or consolidate. In an authorized autonomous run, start the selected increment without waiting for approval unless a stop applies.
8. **Record changes only:** maintain the contract, candidate and evidence records, `STATUS.md` and `ROADMAP.md`. Keep research-policy overhead below roughly 10%; necessary implementation, scientific tests and verification are substantive research work, not administrative overhead.
9. **Verify and disseminate proportionately** (§8): separate algorithm properties, implementation fidelity, empirical results, novelty and release status. Use formal tools selectively. Freeze the exact artifacts supporting external claims and require author approval before external action.

**Non-negotiable distinctions (+):**

- A correct mathematical algorithm need not have a correct implementation; a passing implementation test need not prove an algorithm correct.
- A finite test establishes at most the tested scope unless a sound argument extends it. A benchmark demonstrates measured behavior, not an asymptotic theorem or deployment-wide superiority.
- A failed prototype is not a lower bound or impossibility result. An applicable lower bound must match the model, task and assumptions.
- Termination, soundness, completeness and accuracy are different guarantees. A sound exclusion rule need not give finite completion.
- Novelty, correctness, usefulness and reproducibility are separate. A fast known algorithm may be the right engineering choice even when it is not a research contribution.

**Terms.** A *deep path* is a sustained route to a specified contribution. A *candidate* is a versioned algorithm or mechanism; multiple versions can belong to one path. A *baseline* is a named comparison with a matching contract or declared mismatch. A *reference solver* supplies expected answers within a stated domain; it need not be competitive. A *certificate* is a witness checked by a specified procedure, with a justified relation to the claim. *Verification debt* is unresolved evidence on claims used downstream. A *reentry trigger* is a named result, resource, or event warranting renewed work.

## 1. Define success and the computational task

Choose a primary contribution and acceptable secondary outcomes. No universal ranking applies.

| Contribution | Evidence needed for the claimed advance |
| --- | --- |
| New exact algorithm or data structure | Precise specification, construction, correctness and relevant resource analysis; comparison with known methods |
| Complexity improvement | Matched model and input/output contract, proved bounds, a nonempty regime of improvement, and known tradeoffs |
| Approximation or randomized method | Error/failure guarantee and quantifiers, cost, randomness and assumptions; comparison against appropriate guarantees |
| Broader computability or applicability | New domain or access model, demonstrated noncoverage relative to comparisons, guarantees on the new domain |
| Practical speed, memory or robustness | Controlled and reproducible comparisons at matched solution quality, reported limits and meaningful improvement |
| Reduction or structural mechanism | Exact transformation, preservation of required properties and all relevant overhead; demonstrated capability |
| Lower bound or limitation | Precisely delimited problem, model, algorithm class and assumptions; proof of limitation |
| Numerical or certified procedure | Arithmetic model, error control, certificate semantics, sound checker and scope of termination/completeness |
| Useful partial or exploratory result | Reproducible finding with stated scope, limitations and a plausible downstream use |

A small constant factor can be consequential if it crosses a real resource threshold. A theoretical improvement in a practically inaccessible regime can still be valuable if the theoretical target is explicit. Never treat either as automatically superior.

### 1.1 Research modes and transitions

| Mode | Commitment | Evidence of progress |
| --- | --- | --- |
| Problem characterization | Bounded task or unresolved contract | Equivalent formulations, structure, access requirements, tractable regimes, barriers |
| Algorithm discovery | Target capability or credible mechanism | Construction, invariant, pseudocode, minimal prototype, useful reduction |
| Algorithm optimization | Existing candidate and named bottleneck | Better bounds, fewer operations, controlled empirical gain, improved tradeoff |
| Algorithm generalization | Existing mechanism and target domain | Weaker hypotheses, broader input model, revised guarantees or scoped obstruction |
| Computational experimentation | Bounded uncertainty and protocol | Reproducible pattern, falsified hypothesis, measured bottleneck, discriminating comparison |
| Algorithmic theory building | Recurring structures or computational phenomena | General method, representation, correspondence, consequences and limits |
| Verification and certification | Stable claim or critical dependency | Proof, checked certificate, independent test, repaired argument or implementation |

Modes describe the next increment, not the entire project. Change modes when the uncertainty materially changes, not to erase a missed milestone. Preserve earlier criteria, results and costs. A material change of the deep path's target requires author approval (§9.4); a routine mode transition within the approved target does not.

### 1.2 The algorithmic problem contract

Before substantial commitment, record the following fields to the extent relevant. Mark undecided fields and their consequences; early discovery may compare candidate contracts rather than fix all choices.

- **Task and domain:** formal relation between valid inputs and acceptable outputs; promise conditions; treatment of invalid inputs; parameter ranges; empty, degenerate and nonunique cases.
- **Representation and access:** encoding, input length and parameters; explicit, succinct, streaming, oracle or sampled access; precision, regularity and any computability assumptions. Distinguish mathematical objects from their available representations.
- **Output:** decision, witness, optimum, enumeration, approximate solution, sampled distribution, or certified enclosure. For infinite sets specify a finite representation, approximation notion or enumeration semantics; do not promise a finite list of infinitely many outputs.
- **Computational model:** bit, word-RAM (word size and allowed operations), real-RAM, arithmetic, oracle, external-memory, parallel or other appropriate model; resource accounting and assumptions. Abstract operation counts and actual machine time are separate.
- **Guarantees:** correctness (soundness), completeness when required, termination or anytime semantics, optimality/approximation, error metric, failure probability and relevant quantifiers. State whether guarantees are deterministic, expected, high probability, almost sure, conditional or empirical; specify how randomness and adversaries interact.
- **Resources and operating regimes:** time, space, output length, precision, queries, preprocessing, amortization, parallel work/depth or communication where relevant. Include the cost of obtaining inputs and checking outputs if the claim covers those costs.
- **Comparison and target:** named existing approaches and their guarantees; intended improvement, meaningful threshold or tradeoff; what need not improve.

An unavailable oracle, unbounded-precision unit operation, exact equality on arbitrary reals or unspecified representation can invalidate the computational formulation even if the mathematical construction is valid. Test access and decidability early for continuous, implicit or infinite objects. Distinguish noncomputability, impossibility in a chosen oracle model and merely unknown algorithms.

Version material contract changes. Identify affected claims and benchmarks, and carry comparisons forward only when justified. Do not pool results for different output qualities or guarantees. If investigating a weaker task is useful, label it separately and state the bridge back (if any).

### 1.3 Contracts for theory and exploration

For theory building, state: phenomena; existing descriptions; candidate primitives, equivalence and scope; a payoff (e.g., transport an algorithm, derive a new reduction, simplify proof or expose a limit); contrasting, boundary and rival examples; revision trigger. Test nonvacuity, role of assumptions, actual uniform construction or distinction, and payoff beyond new notation. A useful framework need not immediately improve a benchmark.

For exploration, state a bounded terrain, reason to investigate, generation or search protocol, artifact and effort cap. Separate observation, mechanism hypothesis and theorem. Disclose substantial variant selection; challenge patterns with cases not used to invent them where possible. Record when no discriminating finding emerges. Do not force a predetermined theorem or performance win onto genuine discovery.

## 2. Map mechanisms, regimes and dependencies

### 2.1 Minimum useful atlas

For each important known or proposed algorithm record: problem contract/version; core mechanism; source and whether inspected; guarantees with quantifiers and hypotheses; cost model and bounds; actual implementation and empirical evidence if available; input regimes and limitations; relation to the target; open uncertainty. Record inaccessible or recalled sources as unverified, not as established facts.

For obstructions distinguish:

| Entry | What it establishes | Response |
| --- | --- | --- |
| Verified counterexample | A specified claim fails on a valid input | Suspend the affected claim; repair or close dependent route |
| Implementation defect | A code revision violates a specified contract | Fix, reduce to regression test; do not infer algorithm failure without evidence |
| Proved lower bound/barrier | A task or method family is limited in a specified model | Check applicability; consider escaping assumptions or changing objective explicitly |
| Subsumption | Existing work supplies the claimed contribution | Close that novelty claim; preserve other uses |
| Performance failure | Measured target not met in a stated regime | Diagnose mechanism vs implementation and measurement; do not generalize to all inputs |
| Technical gap | A specific proof, representation or implementation obligation remains | Isolate, test, repair or bypass |
| Reformulation/reduction | A justified transformation changes available operations | Include all overhead and guarantee transfer |

### 2.2 Compare by partial order

Use a compact candidate table, not a single score. Compare matching correctness/accuracy, scope, worst-case and expected costs, memory, preprocessing, output costs, empirical regimes, robustness, certifiability and implementation burden as relevant. Mark unknown dimensions. A candidate is dominated only relative to specified dimensions, requirements and regimes, with evidence that another is no worse on all and better on at least one. A measured frontier is provisional, not a universal Pareto theorem. Keep reference solvers, complementary candidates and paths that may yield structural insights even if they are slower.

### 2.3 Two core maps and a comparison table

- **Coverage map:** contracts and input regimes with known guarantees, bounds or impossibility results; state unknown inclusions.
- **Dependency map:** claims, assumptions, algorithms, subroutines, code revisions, data and checks. Mark AND dependencies and alternative sufficient OR routes. Distinguish necessary conditions from requirements of one design.
- **Candidate comparison table:** current candidate IDs, contract versions, main mechanism, guarantees, meaningful comparisons, evidence and next decisive uncertainty. Link records rather than repeat results.

For exploratory or theory work add a compact concept/instance map if needed. A mechanisms × input regimes table generates questions, not evidence that blank cells are unexplored in the literature.

## 3. Generate candidates with a reason to try them

Broaden candidate generation beyond the active portfolio. Use the following menu selectively; do not exhaust it mechanically.

| Move | Discriminating question |
| --- | --- |
| Analyze a simple or known algorithm | Which structural operation or resource dominates, and why? |
| Change representation | Does it expose useful locality, order, sparsity, symmetry or algebraic structure? What does conversion cost? |
| Decompose or factor | Which dependencies permit independent subproblems, reusable states or separators? |
| Prune or propagate constraints | Which invariant safely excludes regions or states? Can bounds be computed cheaply enough? |
| Relax or approximate | Which guarantee is preserved, what error is introduced, and does the relaxation give a usable bound? |
| Reuse work | Can memoization, incremental updates, amortization or preprocessing eliminate repetition? |
| Parameterize | Which parameter governs difficulty? Are relevant instances small in that parameter? |
| Generate solutions directly | Can constructive or inverse representations avoid enumerating failures? |
| Transform or reduce | Does another task have a useful method? Are conversion and output recovery affordable? |
| Randomize or sample | What is the probability guarantee and cost, under which adversary/input model? |
| Combine complementary algorithms | What justifies switching, and what is the overhead or worst-case failure? |
| Parallelize or reorganize data | Is there real independent work, and how do synchronization, memory and communication scale? |
| Certify or bound | Can exact checks, interval enclosures, dual witnesses or certificates make results reliable? |
| Construct hard instances | Which required property or performance claim is being challenged? |

Technique families include dynamic programming, divide-and-conquer, greedy rules, graph methods, algebraic transforms, branch-and-bound, constraint/SAT/SMT solving, numerical methods, approximation, randomized and parameterized methods. Select by available structure and obligations, not names. A failed attempt can motivate a different mechanism only when its failure is understood within scope.

Reserve bounded learning time for acquiring a needed technique, replicating a baseline or investigating an unfamiliar model. Name the capability and demonstration artifact. A discovery probe need not know the final mechanism beforehand.

## 4. Novelty and contribution value

### 4.1 Staged screen

Before substantial investment search by problem, representation, output guarantees, complexity and mechanism, including equivalent formulations and terminology from nearby fields. Inspect closest primary results, algorithm descriptions, lower bounds, relevant implementations, benchmark protocols and forward citations as applicable. Check combinations of known methods, not just individual papers. Search code repositories when relevant; absence of code is not evidence of algorithmic novelty. Cite only inspected sources for verified claims.

Use exactly these verdicts:

- **No overlap found within the recorded search scope.**
- **Partial overlap; the proposed difference is stated.**
- **Subsumed for the claimed contribution.**
- **Unresolved; a specific source or implication is missing.**

State the contribution dimension: mechanism, guarantee, bound, input regime, practical performance, verification, implementation, or educational/expository value. A new implementation of a known method is not a new algorithm by that fact alone. An existing algorithm can still leave a meaningful empirical or theoretical improvement open. A finite search never certifies originality.

Value screen: identify a named computational problem, scientific/application user, dependent project, meaningful resource threshold or general reusable capability. Learning and exploration remain legitimate when no external beneficiary is known; do not manufacture demand. If none is identified, publish only with status labels and do not request external review unless another trigger in this section holds. For release prepare the scoped novelty/comparison report (§11.9).

### 4.2 Invest in proportion to uncertainty

A missing source or unresolved comparison does not forbid a cheap probe if it may remain useful even if subsumed. Before expensive development, resolve the material uncertainty or record why the risk is worth taking. If the main contribution is practical performance, compare realistic, competent implementations and document access limitations; if it is theoretical, do not make executable benchmarks a prerequisite when irrelevant.

### 4.3 Refresh selectively

Track close results and tools that could reopen parked paths. Refresh when a contract, guarantee, claim or mechanism stabilizes; before major investment or dissemination; or when a relevant result appears. Avoid repeated broad scans without a decision at stake. Compare new evidence with the affected target only.

## 5. Allocate effort by the next increment

Compare proof, prototype, measurement, theory, learning, verification, consolidation and stopping as feasible alternatives. Evaluate contribution value if valid; chance of obtaining useful evidence within the increment; unresolved novelty; reusable learning; reduction of consequential uncertainty; research/compute/verification costs; and shared dependencies.

Optional scenario model:

`U(a) = Σ_o P(o | a,I) [V_o + L_o] − C_a`

where outcomes are mutually exclusive, `I` is current information, `V_o` contribution value, `L_o` additional reusable learning, and `C_a` full incremental cost in comparable units. Include invalid, failed, inconclusive and subsumed outcomes; avoid double-counting. The identity `P(valid and novel)=P(valid) P(novel | valid)` does not assume independence. Use qualitative or low/base/high comparisons; no invented decimal precision. This is a decision aid, not a validated optimization model for research.

Choose a test that can change an actual choice where feasible. Discovery can create unanticipated questions, so a credible bounded learning rationale is enough. Compare the cost of building a baseline with the uncertainty it resolves; a simple exact method or published bound can suffice. Do not treat sunk coding effort as an argument to continue.

## 6. Probe and develop the mechanism

### 6.1 Six-field probe

Record target; current reason; test and scope; interpretation of positive/negative/inconclusive outcomes; artifact and completion criterion plus hoped-for finding; effort cap and next decision. In accountable use, include a rough forecast and any pre-stated minimum criterion. A completed protocol is not the hoped-for result. Record both separately. A discovery probe may forecast completion without predicting a positive finding. Do not retrospectively switch the scored target.

Toy tests require a bridge to the full task. A valid counterexample to a required guarantee is decisive; a failure on inputs outside the contract is not. A toy speedup does not establish general scalability. Prefer the cheapest uncertain prerequisite capable of changing the path.

### 6.2 Theory–implementation loop (nonmandatory order)

1. Specify the relevant contract and identify comparison/reference methods.
2. Propose a concrete mechanism, its key invariant or plausible reason for improvement, and anticipated limitations.
3. Choose the cheapest decisive test: derivation, counterexample, complexity argument, minimal prototype or small experiment. Use a minimal viable algorithm only when execution adds information. It may be intentionally slow or restricted if labeled.
4. Check correctness with appropriate proof or tests; compare small cases to an independently reasoned reference where feasible. Diagnose disagreements rather than assume the reference is infallible.
5. Measure or analyze the dominant cost when performance matters; distinguish intrinsic operations from implementation artifacts and instrumentation overhead.
6. Reassess: refine, generalize, change mechanism, prove the remaining guarantee, or preserve a useful partial result. Compare against alternatives (§7).

Avoid both proof debt and prototype debt. No production polish, generic framework, language port, GPU implementation or elaborate infrastructure unless it addresses a named research uncertainty or deliverable. When the contribution is theoretical, pseudocode and proof may be sufficient. When it is empirical, executable evidence is essential.

### 6.3 Correctness experimentation

Select tests according to the contract: boundary/degenerate cases, known solutions, small exhaustive spaces, adversarial inputs, typical structured cases, random cases, metamorphic relations (proved or explicitly assumed), and regression cases from failures. Test malformed inputs only if their handling is claimed. Use appropriate independent reference solvers, exact arithmetic, certificates or interval enclosures where feasible. For stochastic methods, distinguish individual seeds, distributional claims and probabilistic guarantees; repeated runs do not prove a tail bound.

Define what counts as failure, including tolerances, exceptional values, timeouts and partial results. For exhaustive checks justify the enumeration's coverage and checker soundness; label finite scope. Record inputs or generation rules, seeds, commands, code revisions, dependencies, arithmetic and actual output. A shared bug in reference and candidate is possible. Preserve minimized failures as regressions when feasible. If execution is unavailable, label the script and expected result unexecuted.

### 6.4 Benchmarking and empirical claims

A benchmark claim needs a comparison protocol proportionate to its importance. For a quick exploratory measurement use a compact record; for external or consequential claims use a frozen protocol and artifacts.

**Before a confirmatory campaign:** specify the contract, candidates and baselines with versions, quality/accuracy requirements, workload and regimes, metrics and units, instance generation/selection, tuning budget, resource limits, repetition and summary rules, failure handling and decision threshold. Record justified deviations. Development experiments may be adaptive; do not relabel them as confirmatory afterwards.

**Fair comparison:** use the same task, input/precision, output requirements and appropriate resource budget. Configure baselines competently; disclose hardware, software, versions, flags, parallelism, preprocessing, caching, warmup and timing boundaries as relevant. If comparing implementations rather than mechanisms, say so. Where access or tuning differs, report the limitation. Compare exact/approximate methods only at matched quality or show the tradeoff; do not ignore failed outputs. Account separately for wall-clock time and operation counts; report end-to-end costs when claimed.

**Instance discipline:** keep development/tuning separate from held-out evaluation where possible; include relevant difficult and typical cases and parameter regimes. A held-out set becomes development evidence once used to guide changes; create a new one for subsequent confirmatory evaluation or disclose its reuse. Avoid cherry-picking sizes, seeds, instances, configurations or metrics. For fixed public suites with known results, report familiarity rather than claiming blindness.

**Measurement:** repeat when variability matters; record seeds, order, environment and raw results. Use appropriate summaries and uncertainty, not just the best run. Report denominator, excluded data, timeouts, crashes, wrong answers and censoring. Do not compute a speedup across mismatched success sets without explaining conditioning. For memory, specify peak and measurement scope. Record quality and cost together where needed. Distinguish practical significance from sampling variability; do not demand a statistical test for deterministic exhaustive counts. Claims about a population require justified sampling and analysis assumptions. No extrapolation to unmeasured regimes without an explicit model and caveat.

**Human ratings:** when a benchmark uses people to label or judge outputs, define the target construct and intended use, document rater selection, instructions and blinding where feasible, and check repeatability and disagreement. An automated judge is not an independent human rater. Apply the relevant measurement and human-data rules in the psychology strategy §§4 and 9, alongside the project's approved protocol; do not infer general validity from one rater's consistency.

**Generalization checkpoint:** before expanding the campaign ask which mechanism, tradeoff or regime the results support, which input family challenges it, and which uncertainty remains. If more tests cannot plausibly change the decision, consolidate. Do not equate benchmark wins with asymptotic improvements or broad generality.

### 6.5 Theoretical resource analysis

State the input measure, model, regimes and quantifiers for each bound. Include preprocessing, representation conversion, precision/bit growth, subroutine and oracle costs, output size, memory and relevant amortization/parallel overhead. If counting a subset of costs, name it. Separate upper/lower bounds, expected/worst-case and empirical scaling. State hidden parameter dependencies, assumptions about arithmetic and word size, and probability space. Check that reductions preserve the claimed resource bound. Use output-sensitive or parameterized measures when appropriate; do not claim polynomial time in an abstract dimension if encoding length or required precision is the true input measure. A fitted slope is an observation, not a complexity proof.

## 7. Review progress, deepen and stop at the right scope

### 7.1 Capability and evidence

Compare before and after: a usable invariant or reduction; reference solver; counterexample; narrowed contract; proof of a guarantee; bound in a useful regime; certified output; independently reproduced result; identified bottleneck; meaningful performance/quality improvement; broader domain; or reusable technique. Name the evidence and scope. A code diff, number of experiments or completion of infrastructure is not alone progress on the research target.

### 7.2 Evidence and default actions

| Finding | Default action |
| --- | --- |
| Valid counterexample to a necessary guarantee | Suspend dependent claims; repair or close that route |
| Unsound pruning, rounding, or termination assumption | Stop using affected outputs as certified; identify all dependent results |
| Applicable model-specific lower bound | Close the covered target or change the mechanism/contract explicitly |
| Implementation bug | Minimize case, fix or isolate; invalidate affected results and rerun as needed |
| Invalid or mismatched benchmark | Withdraw affected comparisons, fix protocol, retest only relevant claims |
| Novelty subsumed | Close that novelty claim; reassess remaining value |
| Two counted misses | B2 reassessment |
| Two consecutive not-attempted checkpoints | B4 on whether path remains chosen |
| Repeated tuning, rewrites or tests without useful change | B3; compare a structural alternative or consolidation |
| New assumptions or excluded difficult inputs | Reassess contract, coverage and value; do not silently weaken target |
| Verification debt high on critical path | Check or make downstream work explicitly conditional |
| Cap reached | New allocation decision; no automatic extension |

Distinguish evidence against one implementation, mechanism, contract, and entire problem. One counterexample can refute a universal claim; multiple correlated failures are not independent evidence of a barrier. A lack of speedup in one regime may leave a valuable other regime.

### 7.3 Outcomes and path identity

Continue: name increment, budget, criterion and reason. Revise: change mechanism, code, hypotheses or target explicitly, preserve prior evidence and mark invalidated comparisons. A revision within the same path retains the B1 count; a material change of method family or target, with a recorded reason and old path parked/closed, starts a new count. Park: specify a concrete reentry trigger. Close: state exactly what and why. Consolidate: make evidence, code or result reliable and reusable. Preserve a reference solver or complementary method when its distinct value justifies maintenance. Deep-path opening/closure and target changes require researcher decision (§9.4); routine probe choices do not.

### 7.4 Protected work and cadence

Give important coherent paths bounded protected research periods and cumulative budget/funding checkpoints. Choose cadence to match the work, not short arbitrary cycles. Milestones can be a proved invariant, a reproducible reference answer, diagnosis of a cost, a candidate representation with stress tests, or a matched complexity comparison. Require a demonstration artifact and assessability; do not demand a benchmark win at every checkpoint. Renew on current evidence, remaining obstacles, alternatives and resources, not absence of a known impossibility. Include compute and reviewer costs in the budget.

### 7.5 B1–B4: allocation under uncertainty

B1–B2 apply only in accountable use; B3–B4 apply qualitatively in lightweight use. These are unvalidated defaults, not statistical tests.

**B1 — Assessable expectation.** Before continuing record expected capability or finding, completion criterion, checkpoint, optional pre-stated minimum criterion, planned effort and rough probability/range of satisfying the criterion within effort. State whether the scored target is protocol completion or research finding; name the artifact and judge. Record actual effort. A successful process forecast does not imply a successful algorithm forecast.

| Outcome | Definition | Consecutive miss count |
| --- | --- | --- |
| Met | Pre-stated completion criterion satisfied | Reset to 0 |
| Minimum met | Only pre-stated minimum criterion satisfied | Reset to 0 |
| Stopped on evidence | Stopped early because a named result made expected change implausible or unnecessary | Unchanged; B4 on next action |
| Not attempted | Decision before checkpoint moved effort elsewhere for reasons other than evidence against this path | Unchanged; log separately |
| Missed | All other unsatisfied criteria | +1 |

A late decision cannot convert a miss to not attempted. Slow progress is not stopped on evidence. Do not change criteria after observing results. A routine revision, code rewrite or schedule change does not reset count; see §7.3. Forecasts are not promises; low-probability valuable work can be justified.

**B2 — Reassessment.** After two consecutive counted misses reassess route, credible mechanism, milestone difficulty and forecast calibration, actual vs planned effort and best alternative. Default to revising the plan; not necessarily abandoning mechanism. Parking is favored when no credible advantage remains. Continued protected work is allowed within its cap if rationale survives and is recorded; merely lowering targets is insufficient. Third counted miss prompts a non-operator perspective with path card and evidence. If unavailable use a structured fresh review, mark the limitation and stay within budget. Additional resources need a new allocation decision.

**B3 — Drift.** When consecutive increments only tune constants, parameters, data sets, implementation details, examples or formalism, ask which guarantee, decision, mechanism, capability or meaningful resource threshold the next increment could change. Name output and link to contribution. If none is credible, classify as bounded consolidation/maintenance or park. A practical constant-factor gain is not drift if the target justifies it; do not bias toward asymptotics alone.

**B4 — Fresh-proposal test.** Given current evidence, retained assets, remaining and switching costs, would the next increment beat the best feasible alternative including consolidation, parking or closing? Record yes/no/uncertain and reason. Ignore sunk expenditure but retain useful knowledge, proofs and code. Under uncertainty choose a discriminating probe or justified protected period rather than force yes. Uniform yes answers warrant scrutiny.

### 7.6 C1–C7: algorithm-specific decision gates

Apply when relevant; use existing records, not a parallel checklist at every turn.

| Rule | Trigger and required decision |
| --- | --- |
| C1 Baseline | Before a material improvement claim or costly comparative optimization, identify a competent matched baseline (theoretical or executable as appropriate); if absent, scope claim and justify probe |
| C2 Diagnose | Before substantial performance tuning, identify the dominant cost by analysis, measurement or a discriminating test; compare alternative diagnoses |
| C3 Structural alternative | After repeated local tuning without credible value, compare a different mechanism or a new justified structural probe; apply B3/B4 |
| C4 Independent validation | For consequential executable correctness claims, prefer independently reasoned reference/checker, adversarial tests or justified alternative; disclose shared assumptions and limitations |
| C5 Generalization | Before claiming broader behavior, challenge with new input regimes, held-out data or a proof; otherwise bound the claim to observed scope |
| C6 Full cost | Before complexity or performance claims, check model, input size, output, precision, preprocessing, queries, resources and guarantee matching (§§1.2,6.4–6.5) |
| C7 Preserve assets | Before deleting or replacing a candidate, assess its reference, complementary, certificate or reproduction value; retain only useful artifacts or archive |

These rules are design defaults, not prerequisites to exploratory sketches. Scope and justify departures. C1 and C6 do not require an implementation for a purely theoretical contribution; C4 does not imply test results can replace a proof.

## 8. Verification and claim management

### 8.1 Separate evidence dimensions

Track significant claims at exact versions, not a single algorithm-wide grade.

| Dimension | Examples |
| --- | --- |
| Specification | Provisional/fixed contract; assumptions and model |
| Mathematical status | Conjecture; argument with named gaps; complete claimed proof; refuted; conditional on named claim |
| Implementation | Pseudocode; prototype; executable revision; tested scope; known defects; implementation fidelity proof if available |
| Experiment | Not run; sampled observation; exhaustive bounded check; controlled measurement; independent reproduction; certified result |
| Review | Self-check; statement/contract audit; adversarial model audit (family, scope); independent human review; exact formally checked scope |
| Novelty | Four verdicts §4.1; unsearched if not yet screened |
| Dissemination | Private, public, archived, preprint, submitted, published; separate from validity |

Use `[proved here]` only after re-deriving each nontrivial step, checking hypotheses and at least one boundary case; this is self-check, not independent verification. Other labels: `[argument with gaps: ...]`, `[conjecture]`, `[refuted: ...]`, `[cited: source, exact location, argument inspected Y/N]`, `[recalled, unverified]`, `[observation: scope]`, `[executed: revision, scope, result]`, `[not executed]`. Add conditions explicitly. Tests are observations or bounded checks, not proof unless the exhaustive coverage and checker relationship justify the stated proposition. Formal proof of abstract pseudocode is not verification of executable behavior unless the refinement link is established.

Further status words: `tested` (sampled or bounded check at a named revision; an observation, not proof), `stale` (evidence invalidated by a later change) and `proposed` (registry entry for a candidate not yet implemented or checked). `claims.yaml` carries a vocabulary block defining every status it uses.

### 8.2 Prioritize by dependency and consequence

Map dependencies from contract through lemmas, algorithm, implementation, data, checker and measurement to each claim. Prioritize central assumptions, silent wrong-answer risks and fragile cost claims over isolated safe steps. Name likely failure and cheapest credible check. Avoid long unconditional chains on unverified dependencies; conditional probes are acceptable with scope and budget. If a dependency, contract, code, benchmark protocol or data change affects evidence, mark affected claims stale or withdraw them until rechecked. Preserve historical versions. A repeated reading or another AI family is not automatically independent verification.

### 8.3 Evidence and certification

Use evidence types, not a linear hierarchy: pseudocode; executable feasibility; unit/boundary tests; differential tests; exhaustive finite checks; controlled benchmarks; mathematical proofs; formal checks. They answer different questions. An exact finite check can support a proof if the reduction to a finite domain, enumeration coverage and checker are justified. Certified computation must specify certificate statement, checker, trusted arithmetic and how the witness implies the claimed result. Interval methods require justified outward bounds; floating-point agreement alone does not certify an exact result. If certificates are produced but not checked, distinguish generation from verification. Record commands and actual output; a drafted test is not an executed test. Track the cost of generating and checking certificates when relevant.

### 8.4 Review packet

Freeze a small packet containing `START_HERE.md` with one precise audit question and reproduction commands; contract and claim IDs; algorithm/pseudocode and proof dependencies; relevant code, inputs, outputs, seeds/config/environment; known defects, mismatches, uncertainty and benchmark protocol if relevant; novelty comparison; manifest with SHA-256 where practical. Do not include irrelevant entire repositories or persuasive framing. For proof review include full proof and dependencies; for implementation review identify exact revision and task. Reviewer must be able to tell what was and was not run. Never edit a frozen packet; issue a new one with change log.

### 8.5 Risk-first self-verification and formal tools

Before a substantive external research claim, complete the statement and adversarial audits; apply the computational and formal checks as appropriate to the claim type, with explicit gaps if a check is unavailable. During development apply the smallest decisive checks first.

1. **Statement/contract audit:** quantifiers, encoding, model, guarantees, edge cases, costs, baseline match and exact claim-to-evidence link.
2. **Adversarial audit:** identify likely failure point; try concrete counterexamples or conflicting inputs, prove or test the risk. Fix the stop rule before the first round; default for claims intended for external sharing: two consecutive clean rounds after the last substantive change, by reviewers from at least two model families. Give exact artifacts and dependencies, log rounds and stop on unresolved substantive gap (repair/revise, or narrow and label claim). If models are unavailable, record missing rounds rather than manufacture them. No gap found within scope is acceptable, not independent verification. Reaudit affected steps after changes.
3. **Computational checks:** for relevant executable or certificate claims, run independently reasoned tests/checks and verify reproducibility to the stated scope. For empirical improvements, audit benchmark protocol and rerun decisive comparisons where feasible. A purely theoretical claim need not have a prototype.
4. **Selective formal verification:** default to informal proof, targeted tests, exact/interval arithmetic or independent checker in development. Consider Lean or another appropriate formal tool only during final review of a stable manuscript/algorithm release, or for a precisely stated critical result whose failure would alter the main mechanism, guarantee or investment. Examples: stable pruning invariant, sound checker, critical termination lemma or refinement link. Model checking, bounded symbolic tools and proof assistants differ in scope; ordinary testing and use of a solver to explore are not automatically full formal verification. Compare cheaper checks and rewrite cost; formalization is optional even when eligible. Name smallest decisive target, effort cap and decision at stake. Stop on resolution, cap or material specification change and reassess. Never create placeholders or require routine early formalization.
5. **Author gate:** before external action, present exact claims, evidence, open risks, AI involvement and what the author would be vouching for. The author explains the core mechanism and the weakest step, or the work is labelled “not vouched for”. Do not imply approval or submission; stop S2. A verified counterexample or unresolved critical contradiction blocks the affected positive claim; a provisional release may report the gap explicitly, with author consent.

**Verification table:** each main claim/step: contract/version, relevant code/data revision, dependency, kind of evidence and scope, result, remaining uncertainty, evidence path. For formal claims, link exact checked declaration or model, toolchain/dependencies, command/build result, axiom/trusted-base review and comparison to intended specification. Incomplete proof, statement only, bounded model check and full proof are distinct. If no formal verification, one entry “none” suffices. Do not count safe formalized steps as coverage of the risky part. An implementation change requires checking whether the earlier result actually depended on that code.

### 8.6 Dissemination and external review

Private work is default. Rungs below are proportional; a theoretical paper and a software artifact may use different release units. Do not force a publication or release if the contribution does not justify it.

| Rung | Requirements |
| --- | --- |
| Private | Honest labels and enough evidence for decisions |
| Public research repository | Author consent; status and AI-use statement; problem/algorithm specification; evidence and known limits; reproduction instructions for computational claims; novelty report; claims registry and relevant candidate registry; verification table (§8.5); licenses, issues/contact route where suitable |
| Archived release | Frozen version/tag with manifest and long-term citable identifier (DOI where appropriate); artifact and report correspond |
| Preprint or research report | Exact contribution, evidence, limitations and AI-use status; check applicable venue policies before release |
| Formal review request | Author consent, reproducible packet, prior relevant release rungs completed when permitted by venue, and significance trigger below |

Request specialist review only if the result solves a named externally posed problem or important case, serves a recorded dependency/real scientific user, or meets a predeclared significance criterion supported by the novelty/comparison report. Prefer roles/channels where reviewing is expected, not unsolicited mass contact. For anonymous or artifact-restricted venues, do not prepublish contrary to rules; record exception and keep a frozen private packet. Ordinary prototype development does not trigger external review. A user-approved private AI audit is not external dissemination; sharing with an outside service/person requires the user's decision.

Each external claim carries its actual status. Report “unrefereed” for claims presented as settling an open problem until specialist review exists. For empirical results state scope and quality; do not imply theoretical superiority. Publish source and runnable checks when material and licensing/privacy permit; disclose any unavailable component and its consequence. Do not claim reproducibility that others cannot achieve from the available evidence. Machine-readable `claims.yaml` and, when comparing maintained candidates, `algorithms.yaml` (§11.11) should link versions, dependencies, guarantees, evidence and limitations. Correct errors by new releases/errata, never alter archived versions. Publish negative results only when their scope and value warrant it.

## 9. Work allocation and AI collaboration

### 9.1 Allocate to the bottleneck

Default one deep path, limited probes and verification capacity. If proof debt dominates, check the critical invariant; if measurement is misleading, repair protocol; if prototypes proliferate, consolidate; if ideas stall, investigate structural alternatives or learn a tool; if a stable mechanism works, protect depth. Do not equate number of active candidates with exploration quality. Include compute/time/memory and opportunity cost in decisions. Preserve distinct comparison assets without maintaining dead code unnecessarily.

### 9.2 AI task and tool contract

For substantial tasks give mode, exact target/contract, allowed assumptions, candidate versions, known comparisons, scope, budget, artifact and completion criterion. For audits give complete relevant proof/code and dependencies, not a selective persuasive summary. Ask for most likely failure and concrete counterexample/test; accept blocked, subsumed, inconclusive and no gap found within scope. For theory give payoff and stress test; for exploration give bounded protocol; for benchmarking give frozen comparison requirements. The agent must distinguish invented, inspected, executed and reproduced work, record actual commands/output, avoid fake citations or metrics, and not silently fix away failing cases. Preserve meaningful negative results.

Use the currently available default model for routine work. Escalate selectively to stronger reasoning (same-family, not independent) or a distinct-family auditor (not independent human verification): A1 no credible mechanism at open frontier after bounded exploration; A2 two missed/uninformative checkpoints with conceptual bottleneck; A3 critical gap after one serious repair; A4 newly self-checked consequential dependency or planned external claim; A5 explicit user request. A4 favors distinct-family audit as well, especially before release (§8.5). Escalate once per path/checkpoint unless new evidence warrants it; difficulty alone is not a trigger. Write handoff (§11.8), park with reentry trigger if the next step requires the answer, continue independent work; never claim an unavailable model or tool ran. No escalation is required to make routine progress. Do not disclose private data/code to external services without authorization.

### 9.3 Governance profiles and documentation

- **Lightweight (default):** short probe notes, critical evidence, roadmap/status changes only; B3–B4. Use engineering/scientific rigor relevant to the claim, not optional allocation logs for every test.
- **Accountable (explicit choice):** add B1 forecasts, outcome classes, consecutive misses, B2 reassessment and actual effort. Preserve prior records when changing profile, prospectively only.
- **Policy evaluation:** optional frozen pilot, extra reviewer roles and logs (evaluation companion). Not needed for research.

Use one dashboard (`ROADMAP.md` normally) with mode, target, bottleneck, next actions, budget and criteria. `STATUS.md` links current contract, candidates, claims, evidence and limitations. Short probe record at closing points; deep-path card when scope/budget warrants; full claim/evidence entry only for dependencies or sharing. Use existing files or version control, not duplicate logs. Target administrative overhead below roughly 10% of research effort; if exceeded simplify. Reproducibility, proof, tests and benchmark integrity are substantive work and must not be cut merely to meet the paperwork allowance.

### 9.4 Autonomous runs

The operating prompt that applies this strategy must stay under 8,000 characters.

A substantive research request starts a run unless restricted (plan only, one step, budget). Work within available tools and current authorized scope. Never claim ongoing/background work unless actual capability is used and authorized.

**Session start:** check current `STATUS.md`, `ROADMAP.md`, `HANDOFF.md`, contract and candidate/claim revisions for consistency if records exist. Apply B4 to current top priority; repair misleading status or flag conflicts. Use file convention §9 for due maintenance only. If missing, use available task context and initialize minimal records where authorized; do not fabricate old records.

**Loop:** work to a natural closing point (criterion/cap, decisive result, changed claim status, stable test result, completed search or meaningful break). Self-check and record new evidence; update affected records only; re-rank priorities against alternatives (B4), B3 if drift, B1/B2 if accountable, C1–C7 as triggered. Check stops; select next bounded increment with artifact, criterion and cap and start without approval unless stopped. Do not split every test into its own review or postpone a real decision to preserve momentum.

**Stops:**

- S1 No basis: target/mode/contract cannot be inferred enough to act safely or meaningfully; ask only for decisive missing information.
- S2 External action/author gate: publication, review request/contact, transfer of private artifacts, or author vouching; obtain approval. Also stop for consequential external side effects outside granted scope.
- S3 Researcher decision: change deep-path target/primary contribution, open/close deep path, change profile, exceed authorized resources, or material change of contract that changes target. Recommend with alternatives. Routine candidate and probe revisions within scope need no approval.
- S4 No worthwhile increment: no further research action beats park/close/consolidate, after doing any justified bounded consolidation within scope; propose closure as needed under S3.
- S5 Run budget: authorized effort/compute spent. Without explicit cap, use recorded path limits and S7/S8; do not spend paid compute or expand resources without permission.
- S6 Blocked: required inaccessible source, tool, input, review or irreconcilable governing-document conflict; no independent increment remains.
- S7 Output/tool limit: stop at last completed closing point and provide exact resume increment; state partial/unrun work.
- S8 Session too long: context reliability degrading (e.g., repeated missing definitions/revisions or roughly eight cycles as a heuristic); at closing point update records and write `HANDOFF.md` with files, versions, resume increment, open risks and escalations; recommend fresh session.

Park blocked paths with reentry trigger and work on independent authorized items; stop only when applicable. Run report: completed increments, changed claims/candidates/files, unexecuted items, assumptions, stop and exact resume point. If a decision is needed, ask the one decisive question. If no tool access, do not claim file changes: provide exact paths and paste-ready changes where feasible.

**Strongest objection:** process may reward short, easily benchmarked wins and suppress deep theoretical insight; autonomous work may generate correlated tests and unchecked complexity. Countermeasures: protected periods, theoretical contributions not requiring code, discovery targets, dependency checks, matched evidence, B4 and lightweight records. These safeguards remain unvalidated; evaluation companion assesses failure modes.

## 10. Preserve results and evaluate the policy

### 10.1 Proportionate outputs

Keep exact algorithm or theorem and comparison for valid results; reproducible implementation/benchmark artifacts for empirical claims; minimized valid counterexample with refuted claim; model-specific lower bound with proof; useful reference solver with its limits; scoped negative or inconclusive finding and reentry trigger; framework with demonstrated consequences; measured bottleneck and conditions. A failed experiment is not automatically a publishable negative result. Archive superseded artifacts when meaningful; avoid mandatory reports for routine changes.

### 10.2 Decisions versus outcomes

Record evidence and alternatives available at decision time, planned/actual effort and finding. Do not infer a policy's effectiveness from successful outputs; unchosen alternatives are counterfactual. In accountable use keep forecast/outcome counts separate by target type, and assess calibration without pooling heterogeneous milestones. Review novelty, verified gains per effort, late bugs, weak comparisons, hidden costs and overhead. Do not infer optimal stopping rules from observed successes. The policy's causal benefit remains untested (-).

### 10.3 Optional prospective pilot

See `algorithmic_research_strategy_evaluation_v1_2.md` §10.3. Not a prerequisite for research.

### 10.4 Rule register

See the evaluation companion §10.4 for rule bases and evidence against them.

## 11. Templates (use only relevant fields)

### 11.1 Probe card

```text
Probe / path / mode / contract revision:
Target; reason:
Test / scope / baseline:
Positive, negative, inconclusive interpretations:
Artifact; completion criterion; hoped-for finding:
Effort cap; next decision; accountable forecast/minimum if selected:
At completion: actual effort; artifact/version; what ran; finding/scope;
claim changes; limitations; B1 outcome if applicable; B4 and next action:
```

### 11.2 Deep-path card

```text
Path / authorized objective / primary contribution / mode:
Contract and candidate IDs; comparisons; novelty verdict:
Mechanism; critical dependencies and bottleneck; alternatives:
Protected effort/compute cap and review cadence; verification allocation:
Next expected capability; artifact; criterion; judge; effort; checkpoint:
Accountable: forecast/minimum; actual outcomes and consecutive count:
Reentry or closure condition; owner decisions:
```

### 11.3 Review note

```text
Date / path / checkpoint / exact revisions:
Planned vs actual effort; completion vs finding; changed evidence:
New risks, dependencies, comparisons; B1/B2 if accountable:
B3 drift if applicable; relevant C1–C7 gates:
Top alternatives including consolidation or park; B4 yes/no/uncertain + reason:
Continue/revise/park/close/consolidate; next artifact/cap or stop:
```

### 11.4 Claim and candidate entry

```text
Claim ID / exact statement / contract version / dependencies:
Type: correctness | completeness | termination | complexity | accuracy |
      empirical performance | implementation | observation | other
Status and conditions; proof/evidence path and scope; code/data revisions:
Review evidence and trusted assumptions; novelty verdict; open issues:
Affected downstream claims; dissemination/version:
Candidate ID / mechanism / spec path / implementation path+revision:
Applicable regimes; guarantee claim IDs; comparison evidence; limitations:
Role: active | reference | complementary | parked | retired; next uncertainty:
```

### 11.5–11.6 Pilot templates

See evaluation companion §§11.5–11.6.

### 11.7 Problem and experiment records

Contract: use §1.2 fields and revision history. For theory/exploration use §1.3 fields. Benchmark record:

```text
Campaign ID / development or confirmatory / contract version:
Question and predeclared decision threshold; quality and cost metrics:
Candidate and baseline versions/configs; tuning budget; input generation,
instance split/hashes/seeds; sizes/regimes; failures and censoring rules:
Environment; hardware; dependencies; command; warmup/cache/parallelism;
timing boundary; repeat/order/aggregation; raw output path:
Actual runs, exclusions, deviations, uncertainty, results and limitations:
Affected claim IDs; next decision; independent reproduction if any:
```

### 11.8 Audit and escalation handoff

```text
HANDOFF — date — requested model/reviewer — trigger A1–A5 or audit gate
Mode/profile; exact target and contract; one question:
Claim/candidate versions; definitions, proofs, code and dependencies:
Closest inspected comparisons; known weaknesses; prior attempts:
Audit: identify most likely failure and attempt concrete disproof/test;
no gap found within scope is valid. For research: propose a discriminating move.
Constraints and cap; expected artifact; files/commands; permitted data:
Return status-labeled claims, named gaps, actual executions and limits.
Audit log: stop rule, family/role, artifact hashes, round, finding, disposition, open risks.
```

Run audit rounds that count toward the stop rule with `SHARED/cross-review`, using the handoff above and a zip of the exact artifacts; see the root `CLAUDE.md`, "Isolated reviews and editorial plans". A manuscript meant to leave private status follows the root order: review until stable, then the edit plan (`--editorial`).

### 11.9 Novelty and comparison report

Exact claim, contract and contribution dimension; search date/terms/sources, version and inspected sections; per-source relationship, matching assumptions/guarantees and cost models; baselines and gaps; overall four-verdict wording §4.1; limits of search; identified users/problem or significance criterion. Keep short but sufficient to reconstruct the comparison.

### 11.10 Status banner

```text
Status: private/provisional/unrefereed/etc.; version/date.
Claimed scope and contribution: ...
Evidence: exact proof/check/benchmark/review scope; AI assistance: ...
Known gaps and conditions: ...; independent verification: ...
Reproduction and correction links: ...
```

### 11.11 Machine-readable records

Use YAML or equivalent existing format. `claims.yaml` records unique ID, exact statement, contract version, claim type, status, conditions, dependency IDs, evidence (kind/scope/path/revision), review, novelty, open issues, dissemination. `algorithms.yaml` records candidate ID, specification path/version, implementation path/commit or null, contract ID, mechanism, guarantee claim IDs, empirical claim IDs, role/status and limitations. Link authoritative text; do not repeat every benchmark datum. Example (illustrative, not a finding):

```yaml
schema_version: 1
algorithms:
  - id: ALG-01
    contract: TASK-v1
    specification: algorithms/reference.md
    implementation: {path: baselines/reference.py, revision: null}
    mechanism: exhaustive enumeration
    guarantee_claims: [C-01]
    empirical_claims: []
    role: reference
    status: proposed
    limitations: [finite input domain only, implementation not yet executed]
```

The maintained specification and evidence govern if a registry disagrees; repair the inconsistency before relying on it. Every claim carries its status.

## 12. Revision and provenance

v1.0: adapted from the four supplied mathematical research documents (strategy v1.10, prompt v1.7, file organization v1.3, evaluation v1.10). Retains the governance structure, B rules, autonomy, novelty/verification discipline and limited formalization; adds seven computational modes, explicit problem contracts, mechanism generation, theory–implementation loop, benchmarking and resource accounting, C1–C7 and algorithm artifact evidence. No external literature review or empirical policy test was conducted for this adaptation. Mathematical strategy's retrospective case histories and references are not imported as algorithmic validation. See evaluation companion for prospective and retrospective policy assessment.

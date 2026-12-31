# A general strategy for mathematical research

*Version 1.13, 2026-12-31. Covers problem solving, theory building, and exploratory research. A research operating policy, not a validated predictor of mathematical breakthroughs. Changes are listed in §12. Pilot, rule register, pilot templates, version history and Appendix A are in `math_research_strategy_evaluation_v1_12.md`.*

*Version 1.13: audit rounds, the manuscript review and the edit plan run through `SHARED/cross-review` (§8.5).*

*Version 1.12: model family defined relative to the drafter, "substantive change" defined, relation to the manuscript review stated (§8.5, §8.6), outreach drafts and older Lean pilots handled.*

**Purpose:** spend limited research effort on consequential, checkable mathematical progress: solving problems, developing useful concepts and theories, and discovering which questions and structures deserve further work. Preserve room for difficult, unconventional ideas and for exploration whose conclusions cannot be predicted in advance.

**Evidence convention:**

- (+) logically supported, or supported by the cited source;
- (~) a plausible recommendation with uncertain effectiveness;
- (-) an untested conjecture.

All operating defaults, budgets and decision rules are **(~), unsourced design choices** unless stated otherwise: not shown false, but not shown effective. Definitions and templates are conventions. §10.4 lists each rule's basis and what would count against it.

**Scope:** one researcher or a small team, possibly using AI and computation. Lack of a reviewer does not prohibit exploration, but remains visible in review status. The optional formal policy pilot (§10.3) has additional reviewer requirements. Adjust the policy to expertise, resources, research mode, and goals.

**Working premise on expert attention (v1.8):** (~) Experts' review attention is currently saturated by AI-assisted claims, so an unsolicited request for review, or for a judgment on whether a result is known, will usually be declined whatever the result's merit. The premise is adopted from direct experience, not measured; fields and venues differ. Consequences used throughout this version:

- the researcher owns the novelty screen (§4) and the first layers of verification (§8.5); experts are not asked to perform either;
- external review is a scarce resource, requested only when a §8.6 trigger holds, through channels where reviewing is someone's role, with a packet that keeps the reviewer's effort small;
- checked results are disseminated without waiting for review, labeled with their actual review evidence (§8.6).

Revisit the premise when a target field or venue opens a channel for AI-assisted work, when formal proofs become accepted evidence there, or when a §8.6 request is answered on its merits.

## 0. The operating checklist

Use this section during work. Consult later sections when a decision needs more detail. Start with the lightweight profile (§9.3); use forecast and miss-count machinery only when explicitly selected.

1. **Name the objective and research mode (§1.1).** State:
   - the question, candidate structure, or bounded area of uncertainty;
   - the intended contribution or capability to develop;
   - the closest comparison;
   - the available effort.
2. **Locate the uncertainty.** Is the immediate obstacle truth, proof, novelty, definition choice, the right question, the applicability of a tool, or insufficient understanding?
3. **Map only enough to choose the next action.** Record relevant results, candidate definitions, contrasting examples, reductions, observations, and known failures. Mark provisional entries. Before substantial commitment, run the novelty and value screen (§4.1).
4. **Choose a small portfolio.** Normally:
   - one deep path;
   - a bounded probe queue;
   - enough verification capacity for the claims being produced.
5. **Specify the next probe and its expected change.**
   - State what will be examined, within what scope and effort, and how different findings could affect the next choice.
   - Record the intended artifact and completion criterion. A discovery probe may commit to a search or comparison without predicting its conclusion (§6.1).
6. **Do the mathematical work.** Protect uninterrupted time for proving, constructing, experimenting and learning.
7. **Review the change in knowledge or capability.** Separate whether the planned work was completed from what it established. Compare the next increment with the best feasible alternative. Then decide: continue, revise, park, close, consolidate, or change research mode.
   - Ask the fresh-proposal question (B4).
   - In the accountable profile, classify checkpoints under B1 and apply B2 after two consecutive counted misses.
   - Use B3 when examples, vocabulary, axioms, or formalism grow without a corresponding gain in understanding or capability.
   - In an autonomous run (§9.4), steps 7–8 run at every closing point, and the selected increment starts without waiting for approval unless a stop condition holds.
8. **Keep a compact record.**
   - Save the mathematical finding, its scope, its uncertainty and the next action.
   - Update only the affected map entries.
   - Use the short probe card; add detail only when dependency, resource, or review needs justify it (§9.3).
9. **Verify and disseminate in proportion (§8.5–§8.6).** Check critical steps throughout development. Use Lean only for a key result or during final manuscript review (§8.5). Before sharing, document applicable checks and respect the author decision (§9.4, S2). Request external review only on a §8.6 trigger.

**Terms used below:**

- **Deep path:** the main line of sustained work in the portfolio (step 4); reviews of it are deep-path reviews.
- **Proof debt:** steps that are claimed or relied on but not yet checked.
- **Tool trigger:** a named tool, result, source or collaborator input whose arrival justifies resuming parked work. Also called a reentry trigger.

**Three non-negotiable distinctions:**

- (+) A failed attempt is not a proof that a method family cannot work.
- (+) A correct result need not be new, and a new statement need not be correct.
- (+) An experiment that finds no counterexample is not, by itself, a universal proof.

**Strongest objection to this policy:** process controls can reward legible, short-term progress and suppress the immersion hard mathematics requires. Responses: tiered documentation with an overhead allowance; protected deep-work periods; reviews as allocation decisions, not termination dates; defaults overridable with a recorded reason; and a pilot that treats overhead and fragmented deep work as failure modes (§10.3).

## 1. Define success without imposing a universal ranking

Choose a primary contribution and acceptable secondary outcomes. Their relative value depends on the project.

| Contribution | Evidence needed to establish the claimed advance |
| --- | --- |
| Full solution or counterexample | Exact statement, complete argument, and comparison with the current problem formulation |
| Extension to new objects | A proved class distinction or noncoverage example, plus the new theorem |
| Quantitative improvement | A named bound and a nonempty parameter regime where the new bound improves it |
| Simpler or more effective proof | A precise advantage: assumptions removed, explicit construction, computability, reduced dependencies or measurable complexity |
| New reduction or equivalence | Direction of each implication, hypotheses, proof and the benefit of the new target |
| New invariant or framework | A defined object and a demonstrated consequence, discriminating test or reusable capability |
| Method limitation | An explicitly delimited method family and a proved obstruction applying to it |
| Reusable partial result | Exact hypotheses and a named downstream use |
| Exploratory finding | A reproducible observation, failed attempt or narrowed question with clearly limited claims |

A counterexample, a reduction or a reusable method may be more valuable than a small class extension. Use a project-specific ordering of contributions rather than a fixed ladder.

**Novelty is multidimensional.** A known conclusion can still admit a valuable new proof, so record what is actually claimed to be new. Educational rediscovery is also legitimate when learning is the stated objective.

### 1.1 Choose a research mode; allow explicit transitions

These modes describe the next increment, not the permanent identity of a project. A program can contain all three. Theory building and exploration need not serve a preselected conjecture.

| Mode | Starting commitment | Typical progress evidence | What not to demand prematurely |
| --- | --- | --- | --- |
| Problem solving | A reasonably stable statement or quantitative target | Proof, counterexample, useful reduction, improved bound, or scoped obstruction | That every probe resolve the target |
| Theory building | A family of phenomena and a proposed organizing question or structure | Definitions with consequences, explanatory comparisons, reusable constructions, representation or equivalence results, or demonstrated limits | A complete axiom system, classification theorem, or final application at inception |
| Exploratory research | A bounded area, tension, unfamiliar object, or uncertain question | Documented pattern, discriminating examples, revised taxonomy, failed conjectures, precise new question, or informative inconclusive search | A fixed conjecture, binary verdict, or novel positive result |

**Mode changes:** record what prompted the change, what is retained, and what new obligation follows. A pattern becomes a problem-solving path when an exact conjecture and comparison are fixed; a theory claim requires consequences and boundary tests. A refuted conjecture can return the work to exploration without invalidating the whole program.

Change mode when the mathematical question materially changes, not to erase an unmet checkpoint. Preserve earlier criteria, effort, and outcomes. In accountable use, apply the B1 rule for a material change of path.

### 1.2 A working contract for theory building

Before deepening an abstraction, write a short, revisable account of:

1. **Phenomena:** the examples, constructions, or recurring arguments to organize, and the distinctions that matter.
2. **Baseline:** how these are currently described, including existing theories or direct arguments.
3. **Candidate structure:** proposed definitions, primitives, equivalence notion, and intended scope. Separate chosen conventions from claims about objects.
4. **Payoff:** a consequence the structure should enable: transport a result, expose a common mechanism, distinguish conflated cases, remove a dependency, or make a construction effective.
5. **Tests:** examples with different relevant behavior, a degenerate or boundary case, and a plausible rival definition. Explain a narrow test set.
6. **Revision trigger:** what would require weakening, splitting, merging, or abandoning a definition, and what remains worth keeping.

Early scaffolding need not pass every test immediately. Its next work period should address a named uncertainty in this contract.

**Tests for useful abstraction:**

- **Non-vacuity:** show intended instances satisfy the hypotheses; check whether the hypotheses already encode the desired conclusion.
- **Discrimination or unification:** a claimed distinction needs an exhibited or proved difference; claimed unification needs a result or construction that can now be obtained uniformly.
- **Assumption roles and alternatives:** remove or vary assumptions to examine their role. Logical independence is a possible result, not a mandatory deliverable for every axiom.
- **Payoff beyond renaming:** compare the framework with a direct treatment. Transport rules, cleaner dependencies, or a useful equivalence can justify it without a new end theorem.
- **Scope discipline:** separate worked examples, a general theorem, and classification of all relevant objects. An example list is not a classification.

Examples test a proposed account; they do not prove its generality. Do not impose a universal numerical quota for examples. Broader abstraction is valuable relative to what it explains or enables.

### 1.3 A working contract for exploratory research

State a bounded terrain and a reason to examine it: conflicting examples, an unexplained regularity, an unfamiliar representation, or a suspected missing distinction. Specify a search protocol or family of mathematical moves and an effort cap. The eventual question may be unknown.

Keep observation, interpretation, and conjecture separate. For computations, record the generation rule, tested range, arithmetic assumptions, and cases inspected. For conceptual exploration, record definitions and examples compared, and exact relations established or left open.

Choose examples for information: include a baseline, plausible counterexample, and boundary case where feasible. Disclose substantial variant selection before presenting the surviving pattern as evidence. Challenge an emergent conjecture on cases not used to formulate it, or explain why this is unavailable. Such testing still does not prove a universal statement.

Acceptable discovery artifacts include an annotated example atlas, a precise open question with its motivating tension, competing definitions with a discriminating case, an exact failed conjecture, or a search report with explicit limits. More plots, files, or questions alone are not evidence of increased understanding.

A completed search can be informative, uninformative, or inconclusive about the mathematics. Report both completion and information gained. Exploration may continue without an immediate theorem if the next move has a credible mathematical or learning rationale and a bounded budget.

## 2. Build a selective map of statements and dependencies

### 2.1 The minimum useful atlas

For each relevant result, record:

- the exact statement, quantifiers, hypotheses and conclusion;
- the primary source, theorem number, version or date, and whether the full argument was inspected;
- the core mechanism and imported dependencies;
- the step that fails outside the established scope;
- the relation to the target: implies, is implied by, equivalent, overlaps, contradicts or unknown;
- proof and review status, recorded separately from publication status.

For each obstruction, distinguish:

| Entry | What it establishes | Appropriate response |
| --- | --- | --- |
| Verified counterexample | One specified statement is false | Revise that statement or close the route requiring it |
| Proved barrier | A defined family of arguments cannot establish a specified target under stated conditions | Add an ingredient outside the barrier's scope, or change method |
| Subsumption | An existing result implies the proposed contribution | Close that novelty claim; assess other contributions |
| Failed implementation | This particular attempt did not work | Diagnose the failure; do not generalize it without proof |
| Technical gap | A specific implication or estimate remains unproved | Attack, isolate or bypass it |
| Reformulation | A proved implication or equivalence changes the target | Assess whether new structure becomes accessible |
| Folklore or expert warning | A potentially useful lead | Record attribution and seek the argument |

Tao explicitly recommends learning a tool's limitations through counterexamples and model situations [S1]. That supports mapping limitations; it does not validate this document's budgeting rules.

### 2.2 Use a partial order, not an assumed lattice

(+) For a fixed universal conclusion, coverage of a class implies coverage of its subclasses, which gives a useful inclusion order. But a chosen collection of natural hypothesis classes need not form a lattice, and minimal uncovered classes need not exist.

Map the **relevant partial order** and record unknown inclusions honestly. Separate different conclusions, parameter regimes and notions of equivalence. Do not infer coverage relations from names or informal similarity.

For a proposed class extension, seek an object in the new class that lies outside the **union of the compared known coverage classes**, or prove that such an object exists. Being outside one theorem's class is insufficient. Even then, this establishes noncoverage relative to the comparison set, not global originality.

An explicit witness is useful but not mandatory for every path. Quantitative improvements, new proofs and nonconstructive class distinctions require different evidence (§1).

### 2.3 Maintain two core maps

- **Coverage map:** which statements are known, under which assumptions.
- **Dependency map:** what each proposed proof requires, including alternative sufficient routes and shared bottlenecks.

Mark AND dependencies and alternative OR routes. Do not claim a missing lemma is necessary when it is only sufficient for one proof.

A mechanisms × object-classes table can generate ideas. An empty cell is a question, not evidence of opportunity. Record search coverage and uncertainty about prior attempts.

### 2.4 Add a concept and example map when needed

For theory or exploratory work, supplement the core maps with only entries needed for the next choice:

- candidate definitions and the equivalence or comparison relation in use;
- examples, nonexamples, degeneracies, and which distinction each tests;
- translations to established terminology and whether the correspondence is proved;
- observations, conjectured mechanisms, and unresolved bridges between them.

Version substantive definition changes and identify affected proofs, data, and examples. Recheck dependent claims. A change of terminology is not a proved equivalence, and shared vocabulary is not evidence of shared hypotheses.

## 3. Generate candidates with a mathematical reason to try them

Keep generation broader than the active portfolio. A candidate earns a short probe when it identifies a concrete mathematical move.

| Move | Required question |
| --- | --- |
| Construct counterexamples | Which hypothesis or conclusion is being attacked? |
| Autopsy a known proof | Which precise implication fails at the boundary? |
| Use a barrier constructively | What information does the barrier ignore that this method uses? |
| Transplant a tool | Are its objects, hypotheses and useful quantity actually available? |
| Change the formulation | What is preserved, what is lost, and what new operation becomes possible? |
| Change scale, regularity, dimension or quantifiers | What bridge back to the target would be needed? |
| Revisit a simple or abandoned method | What changed: the target, a tool, available information, or a previously untested case? |
| Compute or build examples | What uncertainty can be reduced, and how will the output be checked? |
| Compare candidate definitions | Which example or operation distinguishes them, and does the distinction matter? |
| Extract a common mechanism | Which proof steps coincide, and which hypotheses permit a uniform argument? |
| Search for an invariant or organizing quantity | What is preserved, what can it distinguish, and what result could it support? |
| Explore an unfamiliar family | What is the bounded terrain, and what record would make the exploration informative? |

Prefer **opportunities that are under-examined relative to the map**, whether elementary or sophisticated. An absence of recorded attempts does not establish that nobody tried.

Reserve some effort for learning a new theory or reproducing a benchmark proof. Such work should state the capability it aims to acquire and its demonstration artifact (B1). It need not promise immediate novelty.

Do not require every creative idea to expose the final missing lemma at birth. A short discovery probe may aim to identify that lemma. Deepening requires a clearer target.

## 4. Screen novelty in stages

### 4.1 Initial screen before substantial commitment

- Search for the statement as well as the method, using alternative terminology and equivalent formulations.
- Read the closest primary results.
- Check hypotheses, conclusions, limiting cases, forward citations and likely authors.
- Compare against combinations of known results, not only individual theorems.

Use these verdicts:

- **No overlap found within the recorded search scope.**
- **Partial overlap; the proposed difference is stated.**
- **Subsumed for the claimed contribution.**
- **Unresolved; a specific source or implication is missing.**

Never use "clear" to imply that a finite search certifies originality.

**Value screen (v1.8).** Alongside novelty, record who posed the question or would use the answer: a named problem or conjecture in the literature, a dependency in someone's program, or none found. "None found" does not forbid the work, since learning and exploration are legitimate objectives, but it caps dissemination: such results are published with status labels and are not submitted for external review unless another §8.6 trigger holds.

**Novelty report.** Before any external share, write a short report (§11.9): the exact statement searched, the sources checked and what each covers, a verdict per source, the overall verdict in the wording above, and the limits of the search (inaccessible databases, unindexed or non-English work, search date). Under the working premise (Scope), the report replaces asking an expert whether the result is known.

### 4.2 Investment should reflect unresolved risk

An inaccessible source does not automatically prohibit all work. A bounded probe is permitted if it is inexpensive, or if it would remain useful even when the result turns out to be known. Before costly deepening, identify how the uncertainty will be reduced, or explicitly justify the risk.

Before making a novelty claim, refresh the comparison and disclose any unresolved overlap. Expert feedback is a valuable supplement, but neither a guarantee nor universally the best search method. Under the working premise, attach the novelty report to any expert contact instead of asking the expert to perform the search.

### 4.3 Monitor selectively

Track the target statement, close authors, and the **tool triggers** for parked programs. Scan at a cadence suited to the field. New relevant work triggers reassessment of the affected paths; it need not restart the whole literature review.

### 4.4 Novelty when objects or questions are evolving

Exploration may begin before there is an exact statement to search for. Use a light terminology and nearby-framework screen. Refresh the comparison when a definition, conjecture, or mechanism stabilizes, and before substantial investment or an external novelty claim.

For frameworks, compare expressive scope, preserved operations, translations or equivalences, assumptions, and demonstrated consequences. New names or notation alone do not establish a new theory. A connection to existing work can remain useful even when originality disappears. Record whether the intended contribution is mathematical, methodological, expository, or educational.

## 5. Select the next increment of work

The decision unit is the **next bounded action**, not the whole ambition of solving the problem.

Compare actions on:

- the value of a valid contribution;
- the chance of obtaining it within the proposed increment;
- novelty risk, conditional on the result being valid;
- reusable learning, explanatory or organizing capability, and changes to later decisions;
- research, verification, expert-attention and switching costs;
- dependence on the same assumptions or bottlenecks as other active work.

If numbers clarify the choice, use a scenario model:

$$
U(a)=\sum_o P(o\mid a,I)\,[V_o+L_o]-C_a.
$$

Here:

- outcomes $o$ are mutually exclusive scenarios;
- $I$ is the current information;
- $V_o$ is contribution value and $L_o$ is incremental reusable learning;
- $C_a$ is the full incremental cost, in comparable utility units.

Include failure, inconclusive results, invalid arguments and known results among the outcomes.

For a particular successful contribution, one possible decomposition is:

$$
P(\text{valid and novel}\mid a,I)
=P(\text{valid}\mid a,I)\,P(\text{novel}\mid\text{valid},a,I).
$$

(+) This is a conditional-probability identity; it does not assume independence. Do not multiply two unrelated marginal guesses, and do not count learning both here and again as a separate bonus.

**Practical default:** use low, base and high scenarios, or qualitative comparisons. If the ranking changes under reasonable assumptions, investigate the uncertainty driving that change, or run the cheaper probe that discriminates between them. Avoid decimal precision that experience does not support.

**Value of information:** prefer a probe whose plausible outcomes would change an actual decision. Discovery and theory building may also create new choices or distinctions that cannot be listed in advance. Name the gap in understanding and intended evidence rather than inventing a downstream decision. An observation with no immediate decision effect may still have mathematical or educational value; assess it as such.

Include continuing, switching, learning, verification, expert consultation and doing no further work among the feasible alternatives. Shared lemmas may make two paths correlated, but they can also create useful economies of effort.

This is an allocation heuristic. It does not claim that mathematical research satisfies any particular optimal-stopping or bandit theorem.

## 6. Probe before deepening

A short probe needs six items when it is set. These are the setup fields of the probe card (§11.1); the card's remaining lines are filled at completion. Interpret the target according to research mode: an exact statement, a candidate structure, or a bounded uncertainty.

1. The target question.
2. The current reason to try it.
3. The test, including the cases or sources it covers.
4. How to interpret positive, negative and inconclusive outcomes.
5. **The intended artifact, expected change, and completion criterion (and optional minimum criterion). Distinguish work completion from mathematical findings (§6.1); add a confidence forecast in the accountable profile (B1).**
6. An effort cap and the next decision.

Use "discriminating test" as the default term. Reserve "kill test" for an outcome that actually invalidates a required statement, or establishes that the claimed contribution is unavailable.

**Toy-model discipline.** (+) A toy failure transfers to the original route only through a justified logical relation.
- A counterexample to a required lemma, within that lemma's stated domain, is decisive. Failure to find a proof is not.
- A toy model that discards essential structure can mislead.
- Success on a toy model also needs a bridge back to the full problem.

**Computational discipline.**
- State the sampling or enumeration domain, the numerical assumptions, the baseline examples and the failure criteria.
- Search for degenerate, boundary and adversarial cases.
- A report of "no counterexample found" must include its search scope.

Before constructing substantial machinery, test the cheapest uncertain prerequisite that could invalidate its use.

### 6.1 Distinguish conclusion probes from discovery probes

A **conclusion probe** tests a specified assertion or capability. A **discovery probe** executes a bounded investigation to learn which assertions, definitions, or distinctions deserve attention. Both need checkable scope; discovery need not predict its finding.

Before starting, distinguish:

- **Completion criterion:** the work and artifact required, such as checking the listed boundary cases under two definitions.
- **Research expectation:** the hoped-for substantive change, such as separating definitions, identifying a common mechanism, or narrowing competing explanations.
- **Finding:** what was established, including no distinction found within the stated scope or an unresolved extension gap.

Completing a protocol does not establish its hoped-for conclusion. Refuting a conjecture can be valuable. In accountable use, specify beforehand which criterion B1 scores; record the mathematical finding separately. Do not replace a proof forecast with process completion after failure.

**Illustration:** compare two candidate representations on a baseline family, a redundant-name case, and a boundary case. Record exact translations or their gaps. Discovering equivalence under a known theorem is a legitimate finding; reporting only that three examples were generated is not the intended mathematical assessment.

Before expanding examples, use a **generalization checkpoint**: what common argument, distinction, or obstruction do they support; what case would challenge it; and what proof obligation or investigation follows? If no credible synthesis emerges, change the sampling rationale, consolidate the atlas, or park the direction. Do not repeatedly rename example collection as theory development.

## 7. Deepen, review and stop at the right scope

### 7.1 Record progress as a change in mathematical capability

At a checkpoint, compare the actual before and after. Progress includes:

- a necessary estimate proved or improved in a useful regime;
- a case family eliminated;
- a reduction proved that exposes a usable tool or symmetry;
- a candidate counterexample verified, or ruled out for a named reason;
- a dependency removed, or an obstruction's scope clarified;
- a proof repaired or independently checked;
- a learning goal that unlocked a previously unavailable technique, evidenced by its demonstration artifact (B1);
- a candidate definition revised because a named example or operation exposed a defect;
- a common construction proved under explicit hypotheses, or a conceptual distinction shown to matter;
- a precise new question or competing explanations derived from documented exploratory evidence.

(+) A formally smaller or more specific lemma need not be easier, so ask what the reduction now permits. Conversely, a constant improvement can be decisive if it crosses a named threshold. Neither "sharpening" nor "calibration" is inherently good or bad. Their value lies in the decisions, conjectures, proof obligations or reusable capabilities they can change (B3).

### 7.2 Distinguish decisive evidence from warning signs

| Observation | Default action |
| --- | --- |
| Verified refutation of a required lemma | Stop that proof route immediately; consider repair |
| Applicable barrier, with all its hypotheses checked | Stop the covered method, unless a new ingredient escapes it |
| Established subsumption | Stop the corresponding novelty claim; assess other value |
| Two consecutive counted misses on the same path (B1 counting rule) | **Reassessment default (B2):** review route, forecast calibration and effort; revise the plan and compare continuation with alternatives |
| Two consecutive not-attempted checkpoints on the same path | **Fresh-proposal test (B4):** is this path still being chosen? Record the answer |
| Checkpoint stopped on evidence | Record the named evidence as a probe result; update the map if it bears on a route; apply B4 to the next increment |
| Increments that change only constants or examples, without crossing a named threshold | **Drift prompt (B3):** state which decision, conjecture, proof obligation or capability the next increment could change |
| Repeated reformulation without new capability | Review whether the next increment differs materially |
| Repeated new assumptions | Reassess whether the remaining statement is still valuable |
| More examples without a clearer distinction, mechanism, question, or search rationale | Reassess the role and budget of further examples |
| New definitions or axioms without a consequence or discriminating test | Test non-vacuity, compare a rival definition, or simplify |
| Repeated inconclusive investigations | Reconsider scope, tools, or the question; compare with consolidation or parking |
| Verification bottleneck | Consolidate, or label downstream work explicitly as conditional |
| Effort cap reached | Make a new allocation decision, including the fresh-proposal test (B4) |

Do not count warning signs mechanically. One decisive observation can suffice, and several correlated symptoms may express a single concern.

### 7.3 Choose and record an outcome

- **Continue:** name the next action, its budget, its expected change and completion criterion (B1), and why it beats the alternatives.
- **Revise:** change the statement, method or contribution explicitly, and keep the old version. In accountable use, a revision on the same path keeps the miss count; only a material change of method family or target, with a recorded reason and the old path closed or parked, starts a new path and restarts the count (B1). A change of technique within the same method family is a revision.
- **Park:** specify a tool trigger, a source, a collaborator input or a scheduled reassessment.
- **Close:** state exactly what is closed and why.
- **Consolidate:** spend the next increment making existing work reliable or reusable.

Distinguish **method**, **program** and **problem**. Failure of one technique does not close a reduction, and failure of a reduction does not settle the original conjecture.

### 7.4 Protect long-horizon work without granting unlimited continuation

Allocate a bounded period of protected work when the problem is important, the strategy coherent and the opportunity costs acceptable. Immediate lemma sharpening need not occur at every review.

Renew the period based on the overall evidence: new understanding, credible mechanisms, remaining obstacles, available expertise and alternatives. "No known barrier" alone is weak support. Record a cumulative resource cap or the next funding decision.

For long-horizon work, phrase checkpoint expectations in terms of **capability**, such as definitions stress-tested, cases classified, reductions proved, obstructions understood, or techniques acquired. Each capability expectation must name its **demonstration artifact** (B1). A proof milestone is also appropriate when realistically forecast. Record effort; add a confidence forecast in accountable use.

Meeting a capability expectation is evidence of progress, not automatic entitlement to renewal. Missing an ambitious expectation does not automatically end protected work.

Set the checkpoint cadence to the natural grain of the work, not to calendar convenience. A checkpoint that cannot plausibly show change is too frequent; one that hides several decisions is too sparse.

Tao's advice supports changing goals as research develops [S2]. It does not determine the correct duration of a protected period.

### 7.5 Defaults for uncertain allocation decisions (B1–B4)

B1–B2 and their counting rules apply in the accountable profile; B3–B4 are also useful as qualitative prompts in lightweight use. These defaults are (~). Their justification is procedural: they force a recorded comparison with alternatives at defined moments, without treating a miss count as a statistical test. Run 2 (A.6) motivated them but is unverified provenance; the pilot (§10.3) tests them.

**B1. Assessable checkpoint expectation (accountable profile).** When this profile is selected (§9.3), every continuation records:

- the mathematical or capability change sought;
- a **completion criterion** and checkpoint;
- optionally, a **minimum criterion**: a pre-stated partial result that counts as adequate progress;
- planned effort, and a rough probability or probability range of meeting the completion criterion within that effort.

For a discovery probe, the target may be completion of an informative protocol rather than a predicted positive finding (§6.1). Mark that distinction before starting. A met process target does not by itself justify renewal or count as a successful theorem prediction.

“Make progress” is insufficient. “Determine whether tool T applies to reduction R” is assessable only if the required determination is specified.

*Capability expectations* must name a **demonstration artifact** that a reviewer could inspect, for example:

| Capability | Demonstration artifact |
| --- | --- |
| Cases classified | A written list of cases, each with its proof or its explicit open status |
| Reduction proved | A written statement and proof of the implication, with hypotheses |
| Obstruction understood | A written statement of what fails, for which method family, and why, with at least one model example |
| Technique acquired | A reproduced benchmark proof, or the technique applied to a named test problem |
| Dependency removed | The revised dependency map entry and the replacing argument |

"Understood" without an artifact is not assessable. Name the artifact's judge (operator or reviewer) in advance.

**Checkpoint outcomes and the counting rule.** Classify each checkpoint as exactly one of:

| Outcome | Definition | Effect on the consecutive-miss count |
| --- | --- | --- |
| Met | Completion criterion satisfied | Resets to 0 |
| Minimum met | Pre-stated minimum criterion satisfied, completion criterion not | Resets to 0 |
| Stopped on evidence | Work on this expectation stopped before the checkpoint because a named result, computation, counterexample or source made the expected change implausible or unnecessary | No change; logged separately; B4 applies to the next increment |
| Not attempted | Before the checkpoint date, a recorded decision moved the planned effort elsewhere for reasons other than evidence about this path (for example, another path's priority, verification demands, external commitments) | No change; logged separately |
| Missed | Every other checkpoint whose criteria were not satisfied, whatever effort was spent | Increments by 1 |

"Missed" is the residual class, so the classes are exhaustive. Record actual effort with every outcome. Further rules:

- "Not attempted" needs a decision recorded before the checkpoint date; a later reallocation cannot convert a miss.
- "Stopped on evidence" needs a named result; discouragement or slow progress is not evidence.
- Targets and minimum criteria count only if recorded in advance, and are never rewritten after the outcome.
- Revising the action, expectation, effort or cadence keeps the same path and count. The count restarts only when the method family or target changes materially, with a recorded reason, and the old path is closed or parked. Renaming does not count.

Expectations are forecasts, not promises: an ambitious probe can be worth a low success probability. Interpret misses in light of effort and unforeseen information, and update forecasts openly.

**B2. Reassessment default.** After two consecutive counted misses on the same path, explicitly reassess:

1. the research route and its remaining mechanism;
2. forecast calibration and milestone difficulty;
3. actual versus planned effort;
4. the next increment versus feasible alternatives.

Default to revising the plan (action, expectation, effort or cadence); this need not abandon the approach. Parking is favored when the next increment has no credible advantage over alternatives. Continuation is permitted within an existing protected budget unless new evidence invalidates its rationale. Record the rationale and remaining budget; lowering the expectation alone does not justify continuing.

A third consecutive counted miss prompts an **independent perspective**: a non-operator reviewer given the path card, review notes and current argument. If none is available, use a structured fresh review, record the limitation and stay within the authorized budget. Additional resources require a new allocation decision.

(+) Illustration: two independent milestones at 20% success give two misses with probability 64%; at 80%, 4%. Real milestones are often dependent, so a fixed miss count has no universal evidential weight.

**B3. Drift prompt.** When consecutive increments only tune constants, thresholds, meshes, or examples, or add terminology, axioms, or diagrams, ask: *what could the next increment change in a question, conceptual distinction, decision, conjecture, proof obligation, or reusable capability?*

Name the likely output and its connection to the target. If none is credible, budget the work as consolidation, exposition or maintenance. Exploratory work need not change an immediate decision, but an invented downstream benefit does not justify indefinite continuation: name a plausible use and review it.

**B4. Fresh-proposal test.** Ask: *given current evidence, assets, remaining and switching costs, would this next increment be selected over the best feasible alternative?* Exclude sunk expenditure as a reason; keep the knowledge, code and proofs it produced. Record yes / no / uncertain and why. When rankings are uncertain, prefer a discriminating probe or a protected budget over a forced answer.

B1–B4 remain unvalidated. If the aim is to evaluate or tune their effectiveness, use the pilot (§10.3), rather than mistaking ordinary mathematical progress for policy validation.

### 7.6 Review the maturity of a theory or exploration

At a substantial checkpoint, ask which transition is justified:

- **Explore further:** the question is unsettled, but the next example, comparison, or tool has a reason to be informative.
- **Develop a candidate theory:** recurring structure motivates explicit definitions and a consequence to test.
- **Prove or refute:** a conjecture and its hypotheses are stable enough for focused work.
- **Compare with existing theory:** possible equivalence or subsumption could change the contribution.
- **Consolidate:** make concepts, observations, proof status, and limits reliable and reusable.

These are reversible choices, not a mandatory pipeline. Before extending a framework to another domain, identify the property or limitation the new domain would test. A growing coverage list is not itself a reason to generalize further.

**Strongest objection:** usefulness tests may reject foundational concepts before their consequences are visible. A bounded protected period for concept development is legitimate when motivated by a recurring tension or promising structural connection. Its review should ask what became more precise, what was ruled out, and why the next increment remains worth choosing; an indefinitely promised application is insufficient.

## 8. Verification and claim management

### 8.1 Track separate dimensions

For each significant claim, maintain:

| Dimension | Example entries |
| --- | --- |
| Mathematical status | Conjecture; argument with named gaps; complete claimed proof; refuted |
| Concept status, when relevant | Provisional definition; revised definition; fixed convention; proved relation to another definition |
| Observation status, when relevant | Exact example; bounded exhaustive result; sampled pattern; numerical indication; unresolved interpretation |
| Review evidence | Self-check; statement audit; adversarial audit (model families and rounds); computational check (scope); formally checked scope (which steps); independent human reconstruction; specialist review |
| Novelty status | Unsearched; overlap unresolved; comparison completed |
| Computational role | Exploration; exact finite check; certified certificate; formal proof component |
| Dissemination | Private; public repository with status banner; archived release with DOI; preprint server; submitted; published |

(+) Publication and correctness are different dimensions. Formal verification also requires checking that the formal statement matches the intended theorem, and identifying the assumptions and trusted components.

Claim labels used in working text: `[proved here]` (each nontrivial step re-derived, hypotheses and at least one boundary case checked; a self-check, not independent verification), `[argument with gaps: ...]`, `[conjecture]`, `[observation: scope]`, `[cited: source, location]`, `[recalled, unverified]`, `[refuted: ...]`. State extra conditions explicitly.

### 8.2 Prioritize verification by dependency and consequence

Use a dependency graph, not just a count of unreviewed results. A central unchecked lemma supporting many claims deserves attention before an isolated minor observation.

By default, do not build a long chain of unconditional claims on an unchecked critical dependency. Conditional exploration can continue if the assumption is explicit and the budget justified.

For theory building, also check that intended examples satisfy definitions, exclusions are justified, hypotheses are satisfiable, and the claimed consequence is not simply assumed. For exploration, verify surprising examples and distinguish exhaustive search from selected samples.

For each critical step, identify a plausible error and the cheapest credible check. Repeated reading is not automatically independent verification. A new derivation, an adversarial example, a separate implementation or, when eligible under §8.5, a formalization may each provide different evidence. There is no universal rule that one audit is enough or that a third is useless.

### 8.3 Computation can participate in proof

(+) Exploratory sampling is not universal proof. However, a rigorous reduction to a complete finite computation, with trustworthy arithmetic and a justified checking procedure, can be part of a mathematical proof. Gonthier's formalized Four-Color Theorem is a concrete example [S3].

For a computational proof claim, state:

- why the enumerated cases cover the theorem;
- how the checker implements the mathematical conditions;
- how arithmetic and numerical errors are controlled;
- what certificate, code, environment and inputs permit reproduction;
- which assumptions remain outside the verified component.

Passing many checks does not substitute for establishing coverage and soundness.

### 8.4 Review packets

Prepare one precise statement, its proof, a dependency list, a comparison with prior work and explicit questions for the reviewer. Under the working premise, also attach the novelty report (§11.9), the verification table (§8.5) and the status banner (§11.10), and ask one exact question: the packet should let a reviewer decide within minutes whether to engage. Include formal evidence only for the scope actually checked (§8.5).

### 8.5 Self-produced verification ladder

Use steps 1–3 as appropriate during development. Before dissemination, complete the statement and adversarial audits, report applicable computational checks, prepare the verification table and reach the author decision. **Step 4 is optional.** Its timing rule also applies to autonomous runs and review handoffs.

1. **Statement audit.** Compare the theorem as stated with the title, the abstract and any claim to settle a named problem: quantifiers, genericity conditions, hidden or conditional hypotheses, and whether the proof establishes the stated theorem or a weaker one. (~) This is a frequent failure of AI-assisted manuscripts and the cheapest to check.
2. **Adversarial audit.** Give a reviewer agent the full proof and its dependencies, without persuasive framing, and ask it to find a counterexample, a gap or an unjustified step (§9.2). Audit each critical step separately and the whole manuscript once. Log every objection and its resolution (fixed, rebutted with an argument, or open) in an audit log (§11.8). Fix the stop rule before the first round; default: two consecutive clean rounds after the last substantive change, by reviewers from at least two model families. A **substantive change** alters a statement, hypothesis, definition, proof step or dependency, or the scope of a claim; rewording, notation, typography and added explanation that alters no step are not substantive, but list them in the log. Count families relative to the drafter (compute policy §2): a reviewer from the family that drafted or last substantively edited the text is same-family, so a Claude review of Claude-drafted work is same-family. Relabel earlier rounds by this rule; a round that was same-family does not count toward the two-family requirement. (~) Same-family reviewers share blind spots; different families reduce the correlation without removing it. Record the result as "adversarial audit", never as independent verification.

**Relation to the manuscript review.** The root `CLAUDE.md` order applies to every manuscript before it leaves private status, the public-repository rung included: review with `ARTICLE_REVIEW/review_prompt_v2_3.txt`, repair until stable, then edit. Do steps 1–3 first, then the review. The review is not an adversarial-audit round and does not replace one. A repair that changes a claim, proof or method is a substantive change: it reopens the audit for the affected parts and, by the root rule, the review for those parts.

**Running them.** Run adversarial-audit rounds that count toward the stop rule, the manuscript review and the edit plan (`--editorial`) with `SHARED/cross-review`; see the root `CLAUDE.md`, "Isolated reviews and editorial plans". A §8.4 packet with one exact question serves as the handoff and materials.
3. **Computational checks.** Symbolic verification of identities and estimates; counterexample searches over random, degenerate and adversarial inputs, with their scope reported (§6, §8.3).
4. **Decide whether to use Lean.** Apply the two cases below before ranking formalization targets. Skipping Lean is compatible with every dissemination rung. An unresolved mathematical gap still needs repair or an explicit qualification.
5. **Author vouching gate.** (~) Before a claim leaves private status, the researcher should be able to state its core mechanism in a paragraph and defend the weakest step in the verification table. If not, publish it labeled "AI-generated argument, not vouched for by the author", or hold it.

**When to use Lean or another proof assistant**

During exploration and early proof development, work on paper by default. Check quantifiers, try to break the claim at a boundary, reconstruct a difficult inference or run a targeted calculation. Skip setup, statement translation and proof scripts for changing drafts. A checkpoint, self-check, audit request or available tool alone never warrants formalization.

Consider a formal proof only in either of these cases.

- **Final manuscript review.** A complete draft exists, its main statements and proof structure are stable, and the purpose is a last correctness check before release or resubmission. Select the most consequential remaining uncertainty. Routine final edits need no Lean work.
- **Critical or key result.** Even early in a project, a precisely stated result may determine whether the main argument survives, support several substantial conclusions or decide whether to invest in a research direction. Name what would change if it failed. A routine dependency or difficulty alone does not qualify.

In either case, compare the expected gain with the best cheaper check and the likely cost of rewriting (§5, B4). If Lean wins, use the existing increment record for the reason, exact target and effort cap. Start with the smallest statement that captures the risk. Stop when the question is resolved, the cap is reached or the statement changes materially. Reassess before expanding scope. If the proof is in flux, isolate a stable key lemma or defer. Lean work begun before this rule: at the next session start, justify it under one of the two cases in the increment record or stop it and record the stop. Declarations already checked keep their value for the scope checked.

(~) Early formalization can expose a hidden hypothesis before downstream work accumulates. For example, a compactness lemma used by three main theorems may merit an early check if a missing hypothesis would invalidate all three. If the topology is still changing, first try a counterexample in each candidate topology. Translating routine algebra does little to resolve the compactness question.

**Verification table**

For each main proof step, identify the claim version, evidence and remaining uncertainty. Allow multiple kinds of evidence per step. Distinguish reading, adversarial audit, computational checks with scope, formal proof and unchecked steps. If no Lean proof was used, one entry of “none” for formal coverage suffices. No separate deferral log is needed.

Count a formal proof only for the exact statement successfully checked. Link the declaration, source revision, toolchain, build result and axiom review. Compare quantifiers, domains, hypotheses and conclusion with the manuscript (§8.1). Identify placeholders, extra assumptions and unproved dependencies. A statement alone or an unfinished script supplies no proof evidence. A proof using stronger assumptions covers only that conditional result. Recheck affected entries after a statement, definition or dependency changes before carrying coverage forward.

Record which checks ran and what each found. Completing the process does not establish correctness (§6.1). An error later found in a step marked as checked counts against the ladder (§10.4).

### 8.6 Dissemination and external review

Checked results need not wait for reviewers who may never come, and unreviewed claims must not look reviewed. Each rung requires the previous ones.

| Rung | Requirement | Purpose |
| --- | --- | --- |
| Private | — | Work in progress |
| Public repository | Stable manuscript review (§8.5, relation to the manuscript review); status banner (§11.10), AI-use statement, verification table, novelty report, known weak points, open issue tracker, machine-readable claims file (§11.11); layout in the file-organization convention, §10 | Availability, timestamp, invitation to unsolicited checking |
| Archived release with DOI | Tagged release deposited in a long-term archive (for example Zenodo) | Permanent, citable version |
| Preprint server | Endorsement where required; status and AI-use lines on the first page; the server's current policy on AI-assisted work checked | Discoverability in the field |
| Formal review request | A trigger below holds | Specialist verification; entry into the refereed literature |

**Triggers for requesting external review.** Request it when the ladder is complete through the archived release (preprint recommended) and at least one of these holds:

- the result settles a problem posed by someone else in the literature, or a stated case of it;
- someone else's work would build on it, or a recorded dependency in another program needs it;
- it meets a criterion of significance written down in advance and checked against the novelty report, not only the researcher's impression.

(~) Prefer channels where reviewing is someone's role, such as journal submission, where finding referees is the editor's job, over unsolicited personal requests. Contact an individual expert only when that person posed the problem or the result bears directly on their work: once, with the §8.4 packet, accepting a decline without follow-up pressure. Do not send unsolicited requests in volume. An outreach draft written before the ladder is complete through the archived release, or before a trigger holds, is held, not sent: mark it "draft, not sent" with the condition it awaits, and record the date if it was sent anyway.

**Status discipline.** Outside the repository, never describe a claim as proved, solved or verified without stating its review evidence (§8.1). A result that claims to settle a named open problem carries "unrefereed" on its first page until specialist review exists.

**Machine-readable records (v1.8.1).** (~) A growing share of mathematics is produced and read by AI systems, so publish results in a form an agent can use without parsing a PDF:

- **Claims file.** One record per definition, hypothesis, theorem, lemma and observation: exact statement, dependencies, status (§8.1), verification by kind, open items, novelty verdict and links (§11.11). Keep it in step with the manuscript; the manuscript governs if they disagree.
- **Optional formal statement.** At publication, a stable problem statement may be useful in a shared registry even when no proof is available. Check fidelity, label it “statement only” and preserve its actual open or conditional status. Registry submission requires the researcher’s decision (§9.4, S2). It creates no early proof obligation.
- **Negative results.** Record counterexamples, refuted conjectures, gaps found in published arguments and dead ends, with their scope (§10.1). They are cheap to publish and spare later work.
- **Status on every claim.** A claim published without its status can be cited or learned as settled fact. Status travels with each record, not only in the banner.

**Corrections.** Correct published errors in the repository and in a new archived version, and record the error; never silently replace a version.

**Strongest objection:** self-produced verification can turn into ritual: AI audits correlated with the generating model, formalization of the safe parts, and public posting that adds unrefereed claims to the volume overwhelming experts. Responses: the statement audit and selective formalization under §8.5 target known failure points; the verification table makes unchecked steps visible; status labels and the trigger rule keep requests scarce; the working premise has a revisit condition. (-) Untested: that public posting with these labels yields more useful checking by readers than not posting.

## 9. Work allocation and AI use

### 9.1 Adapt the portfolio to the bottleneck

For one researcher, start with one deep path and a small probe queue. Allocate verification effort according to the importance of claims and the rate at which they are produced.

- If ideas are plentiful and proof debt is high, consolidate.
- If a proof is credible but its novelty is unclear, compare sources or consult an expert.
- If the obstacle is a lack of technique, learn it or seek collaboration.
- If repeated paths share the same obstacle, investigate a distinct mechanism.
- If momentum is strong and dependencies are checked, protect depth.

No fixed "most effort on consolidation" rule applies at every stage.

Keep a small adversarial effort focused on the current lemma. (~) Independent checks may reduce shared blind spots, but different agents or model names do not by themselves establish independence. Before dissemination, the full adversarial audit of §8.5 applies.

### 9.2 AI task contract

For substantial AI-assisted work, require:

- the research mode, exact target or bounded terrain, permitted assumptions, and budget;
- current sources and comparison statements;
- a clear distinction between conjecture, proof, computation and verified result;
- concrete outputs, including "blocked", "subsumed" and "no justified progress";
- an intended artifact and completion criterion, separating work completion from mathematical findings; B1 forecasts only in accountable use, and B3 when examples or formalism grow without capability;
- for theory work, a candidate structure, payoff, and stress test; for exploration, a bounded protocol and permission to report an uninformative or inconclusive finding;
- an explicit handoff for consequential unresolved steps.

Do not require an exploratory AI task to invent a theorem, application, or positive result to fill a template. Require missing bridges and unsupported generalizations to be exposed. A proposed next step must name the uncertainty it addresses; continuing by default is not a research justification.

For a literature reviewer, supply the target statement and hypotheses without persuasive framing. For a proof reviewer, supply the full proof and its dependencies; hiding the proof from someone asked to verify it defeats the task. For an adversarial auditor (§8.5), also ask for the single most likely failure point and a concrete counterexample attempt, and accept "no gap found within scope" as an answer.

Record which calculations actually ran, which outputs were inspected and which sources were read. Do not describe a drafted script as an executed test.

(~) AI agents tend to propose a next step by default. B4 applies to agent-proposed continuations exactly as to human ones. In an autonomous run the agent also selects and starts that continuation; §9.4 sets the conditions. Where the accountable profile is selected, B1–B2 and checkpoint counting apply equally.

### 9.3 Lightweight governance and documentation tiers

**Choose the documentation profile explicitly.**

- **Lightweight (default):** record mode, target or terrain, next action, intended artifact and criterion, effort cap, and then the actual finding and next choice. Use B3–B4 qualitatively at substantive decisions. Numeric confidence, miss counts, full path cards, and a pilot are not required.
- **Accountable:** add B1 forecasts and exhaustive checkpoint classes, B2 miss-count reassessment, cumulative budgets, and fuller review records when resources, repeated continuations, or external accountability justify them.
- **Policy evaluation:** run the frozen pilot (§10.3) only when evaluating the strategy itself; it adds roles and logs beyond ordinary research.

Profile changes are prospective. Preserve earlier records and explain the change; do not retroactively reclassify unsuccessful work. Do not combine met counts across process, proof, and capability targets into one performance score.

Keep one dashboard listing active modes and targets, critical uncertainties or dependencies, next actions and budgets, and intended artifacts and criteria. Add consecutive-miss counts in accountable use. Existing research notes may serve this purpose; avoid duplicate records. Update at decision points.

**Documentation tiers:**

| Tier | When | Record |
| --- | --- | --- |
| Probe card (§11.1) | Every probe; every review of a probe | Six setup fields, plus completion fields |
| Deep-path card (§11.2) | When scope, dependencies, resources, or accountable review justify it | Relevant fields; full accountable fields when selected |
| Review note (§11.3) | Each substantive allocation review | Short form; forecast/count fields in accountable use; fuller rationale when needed |
| Claim entry (§11.4) | Claims that other work depends on, or that will be shared | Full entry |

Document only information that supports decisions, verification or reuse. A failed two-hour probe may need five lines, not a report.

(~) Default overhead allowance: documentation and policy steps should stay below roughly 10% of research effort. Exceeding it is a signal to simplify, not to work faster.

### 9.4 Autonomous runs (v1.9)

(~) An AI agent may carry out several increments in a row without asking for approval between them, so that the researcher steps in only when needed. The loop relaxes no other rule. Continuing automatically is a way of carrying out decisions, not a reason for them: each continuation must pass the same review as one proposed to a person.

**Session start.** When a session begins from existing records, before the first increment:

1. Check `STATUS.md`, `ROADMAP.md` and the claims they cite against each other, and resolve inconsistencies or flag them.
2. Re-rank the priorities on current evidence and apply B4 to the top item, so that a new session does not simply inherit the last session's order.
3. Apply the file convention (v1.3, §9) to active material. Repair misleading links or status conflicts now. Defer general housekeeping until due. Never edit a frozen packet.

Then start the run.

**Loop.** Work on the current increment until a closing point; record; review the roadmap; continue with the selected increment unless a stop condition holds.

**Closing points:** a completion criterion met or an effort cap reached; decisive evidence (§7.2); a claim changing status (§8.1); a checkpoint stopped on evidence (B1); or a natural break in the mathematics, such as a lemma proved or refuted, a case family settled, or a search completed. Do not postpone a closing point to keep momentum, and do not create one mid-argument to make progress look tidy.

**At each closing point:**

1. Self-check new claims and record their status (§8.1); fill in the probe card's completion fields (§11.1).
2. Update the dashboard (§9.3), normally `ROADMAP.md` and `STATUS.md`, with changes only. The overhead allowance still applies: frequent closing points call for shorter records, not more of them.
3. Re-rank the active items on current evidence (§5). Apply B4 to the top candidate against the best alternative, including consolidate, park and close. Apply B3 when recent increments only tuned constants, examples or formalism. In accountable use, classify the checkpoint (B1) and apply B2.
4. Check the stop conditions before starting the selected increment. For proposed Lean work, apply §8.5 first. If it does not qualify, select the best remaining check or research increment. Record the chosen increment, reason, artifact, completion criterion and effort cap in a line or two, then proceed unless a stop applies.

**Stop conditions.** The run stops and reports to the researcher only when one of these holds:

- **S1 No basis:** the objective, mode or target cannot be determined from the conversation or the records (§0 step 1).
- **S2 Leaving private status:** the next action would move a claim beyond private status, request review or contact a person (§8.6), or needs the author vouching gate (§8.5 step 5).
- **S3 Researcher's decision:** the next action is reserved to the researcher: changing the deep path's target or primary contribution, opening or closing a deep path, changing the documentation profile, or exceeding a recorded budget (§7.4).
- **S4 Nothing worth doing:** no increment beats parking, closing or consolidating for every active item.
- **S5 Run budget:** the budget the researcher set for the run is spent. Without one, only S7, S8 and the recorded path budgets limit the run.
- **S6 Blocked:** the work needs an input the agent cannot obtain (a source, a tool, another model, a decision), and no independent increment remains; or the governing documents conflict in a way that changes the next action.
- **S7 Output limit:** the current response is about to be cut off. Stop at the last completed closing point, with the increment to resume.
- **S8 Session too long:** (~) the conversation has grown long enough that earlier definitions, claim IDs or decisions may no longer be recalled exactly, for example after about eight cycles, or when the researcher has had to supply material again. At the next closing point, bring the records up to date and write a **session handoff** (`HANDOFF.md` under the file-organization convention): the files to attach, the increment to resume, and open assumptions and escalations. Then recommend starting a new session.

A blocked path is parked with a reentry trigger (§7.3), and the run continues on the best independent item. Mode changes within a run follow §1.1 and never erase an unmet checkpoint.

**Reporting.** A run ends with a summary: increments completed, claims changed, records changed, the stop condition, and the increment to resume with. When the stop needs the researcher, ask for that one decision.

**Prompt size.** (~) The operating prompt that applies this strategy must stay under 8,000 characters, ChatGPT's hard limit for instructions. Put detail in this file and keep the prompt to pointers and the rules a model must apply on every turn.

**Strongest objection:** automatic continuation can turn B4 into a rubber stamp and let a long chain of unchecked claims build up between check-ins. Responses: B4 is recorded at every closing point, and uniform answers are a failure mode (F8, F15); self-check and the dependency rule (§8.2) apply within the run; actions with outside effects and decisions on the program's direction always stop it. (-) Untested: that autonomous runs give more checked progress per unit of researcher attention than step-by-step approval.

## 10. Harvest and assess the policy itself

### 10.1 Preserve proportional outputs

| Outcome | What to keep |
| --- | --- |
| Valid new result | A self-contained theorem and proof, with comparison; disseminated per §8.6 with status banner and verification table |
| Useful partial result | Exact scope and a downstream use |
| Counterexample | A checkable construction and the precise statement it refutes |
| Method limitation | The scope of the obstruction and the ingredients that might escape it |
| Subsumed result | A brief comparison, keeping any distinct proof advantage |
| Inconclusive attempt | What was tried, what remains unknown, and the reentry conditions |
| Candidate framework | Definition versions, established consequences, contrasting cases, and remaining proof obligations |
| Exploratory map or new question | Observation provenance, discriminating cases, competing interpretations, scope, and next uncertainty |
| Useful equivalence to existing work | Checked translation, preserved structure, and any distinct contribution remaining |

Failure to solve a problem is not automatically a publishable negative result. Harvesting should preserve useful information without becoming compulsory publication work.

### 10.2 Evaluate decisions separately from outcomes

Retrospective testing follows Appendix A; eventual success or failure alone cannot show an earlier allocation was justified.

For each prospective decision, record alternatives, available information, intended artifact and criterion, planned and actual effort, the mathematical finding, and the next choice. In accountable use, also log B1 forecasts and outcome classes, B2 reassessments, departures, and which rules changed the decision. Add detailed calibration logs when evaluating the policy; ordinary research need not reproduce the full pilot.

Separate "not achieved by the checkpoint" from "mathematically impossible", and judge forecasts on their stated conditions. Review forecast calibration, verified outcomes per effort, late subsumption, invalid critical claims, verification burden and overhead, and whether easy milestones were chosen to avoid misses.

**Continuation outcomes are descriptive, not counterfactual evidence.** A successful departure does not prove continuation beat its alternative; a failed one may have been a justified risk; parked paths often have unknown outcomes. Do not infer an optimal B2 threshold from continuation success rates.

**(-) Untested:** that this policy improves output relative to simpler practice. A small pilot can reveal failure modes; it cannot establish a causal gain.

### 10.3 Bounded prospective pilot

Moved to `math_research_strategy_evaluation_v1_12.md` (same section number). Optional policy evaluation, needed only when evaluating the strategy itself (§9.3). Lightweight and accountable research do not require it.

### 10.4 Rule register

Moved to `math_research_strategy_evaluation_v1_12.md` (same section number). The basis of each rule and what would count against it in a pilot.

## 11. Templates

### 11.1 Probe card

```markdown
## Probe: <name> (path: <parent path or none>)
- Mode/profile: problem solving / theory building / exploration; lightweight / accountable (policy evaluation adds the pilot roles and logs of §10.3 and is not chosen per probe)
- Target question, candidate structure, or bounded terrain; reason to try now:
- Test and its coverage (cases, sources, search domain):
- Positive / negative / inconclusive → what changes:
- Intended artifact; completion criterion; substantive change sought (separate):
- Accountable only: B1 scored target (process / proof / capability); minimum criterion (optional); confidence:
- Effort cap; checkpoint; next decision:
- Completion and actual effort; mathematical finding (positive / negative / inconclusive / uninformative, with scope); next choice:
- Accountable only: B1 outcome (met / minimum met / stopped on evidence / not attempted / missed); named evidence or decision date where applicable
```

### 11.2 Deep-path card

```markdown
## Path: <name>
- Mode/profile; program / method; target or terrain and intended contribution:
- Theory: phenomena, baseline, candidate structure, payoff, stress tests, revision trigger:
- Exploration: terrain, protocol, observation provenance, unresolved interpretations:
- Completion criterion and mathematical expectation, recorded separately:
- Closest comparison; proposed difference; novelty verdict and unresolved overlap:
- Noncoverage evidence or appropriate novelty test:
- Mechanism; why it may help:
- Dependencies; critical uncertain step; verification plan; downstream conditional claims:
- Next probe; positive / negative / inconclusive interpretations:
- Intended change, artifact, completion criterion, planned effort, and checkpoint:
- Accountable only: B1 scored target and confidence; minimum criterion; artifact judge:
- Accountable only: consecutive counted misses; not-attempted and stopped-on-evidence checkpoints:
- Cumulative budget, expenditure and remaining protected allowance:
- Best alternative; uncertainty that could change the choice:
- State: active / revise / parked / closed / consolidating
- Reentry trigger or closure scope:
```

### 11.3 Review note

```markdown
## Review: <path>, <date>, deep-path review #<k>
- Mode/profile; completion versus mathematical finding; any mode transition and reason:
- Accountable expectation (B1) → met / minimum met / stopped on evidence (name it) / not attempted (decision date) / missed — effort: planned vs actual
- Before → after: mathematical change and evidence (artifact, if capability):
- Accountable only: consecutive counted misses:
- Fresh-proposal test (B4): yes / no / uncertain — why
- Decision, scope, budget; next expectation, criteria and checkpoint:
- Rules fired this review; did any change the decision?
- Ambiguity events (if any):

<!-- Extended section: complete only when it applies -->
- B2 reassessment (≥2 counted misses): route; calibration; effort; next increment vs alternatives; rationale; remaining budget
- Independent perspective (≥3 counted misses): reviewer, or limitation recorded
- Drift prompt (B3): which decision, conjecture, proof obligation or capability could the next increment change?
- Departure from default: reason, alternative, remaining budget
```

### 11.4 Claim / atlas entry

```markdown
## Claim: <ID>
- Type: definition / observation / conjecture / theorem / methodological judgment
- Concept version or observation protocol, when relevant:
- Exact statement, hypotheses and conclusion:
- Source, theorem number, version/date:
- Dependencies; relation to the target:
- Mathematical status and named gaps:
- Review evidence and checked scope:
- Novelty status:
- Computational role and reproducibility:
- Limits, failures or tool triggers:
```

### 11.5 Pilot pre-registration block

Moved to `math_research_strategy_evaluation_v1_12.md` (same section number). Template for the pilot (§10.3).

### 11.6 Pilot end assessment

Moved to `math_research_strategy_evaluation_v1_12.md` (same section number). Template for the pilot (§10.3).

### 11.7 Optional concept / exploration record

Use only when the probe or path card does not already hold this information.

```markdown
## Structure or terrain: <name and version>
- Phenomena or uncertainty; baseline:
- Definitions and equivalence notion, or exploration protocol:
- Examples, nonexamples, boundary cases; why these cases:
- Intended consequence or capability; comparison with direct/existing treatment:
- Established facts versus observations, conjectures, and gaps:
- Generalization: common mechanism or distinction; challenging case; next proof obligation:
- Retain / revise / merge / split / park; rationale, budget, and reentry trigger:
```

### 11.8 Adversarial audit log

```markdown
## Adversarial audit: <claim ID or manuscript>, <version or commit>
- Stop rule (fixed before round 1):
- Round <n>: date; reviewer (model, family); scope (step / whole); instruction used
  - Objection <k>: location; content; severity (fatal / gap / presentation)
  - Resolution: fixed (commit) / rebutted (argument) / open
- Consecutive clean rounds since the last substantive change:
- Open objections carried into the status banner:
```

### 11.9 Novelty report

```markdown
## Novelty report: <claim>, search date <date>
- Exact statement searched:
- Value screen: who posed it / who would use it (§4.1):
- Sources checked: source; what it covers; verdict per source
- Searches run (queries, databases, citation trails):
- Overall verdict (§4.1 wording); closest work and proposed difference:
- Limits: inaccessible databases, unindexed or non-English work, date:
```

### 11.10 Status banner

```markdown
**Status:** <unrefereed candidate proof / exploratory finding / ...>; review evidence: <§8.1 entries>.
**AI use:** <which systems did what; what the author checked personally>.
**Verification:** <table link>. Formal coverage <exact steps or none>. Unchecked <steps or none>.
**Novelty:** <§4.1 verdict>, search dated <date>; report: <link>.
**Known weak points:** <list>; report problems at <issue tracker>.
```

### 11.11 Claims file (machine-readable)

YAML or JSON at the repository root. Minimal record, one per claim:

```yaml
- id: thm-1.1                     # stable identifier, reused across versions
  type: theorem                   # definition / hypothesis / conjecture / theorem / lemma / corollary / observation
  title: <short name>
  location: {section: "1.1", proof_section: "4"}
  statement: >-
    <exact statement, notation as in the manuscript>
  hypotheses: [<ids>]
  depends_on: [<ids>, including cited external results]
  status: claimed-proof           # or claimed-proof-with-open-items / argument-with-gaps / conditional / refuted / conjecture / cited / observation / convention
  verification:                   # by kind; list what each kind covers
    read: [<steps checked only by reading>]
    symbolic: [<identities>]
    lean: []                      # checked declarations only, linked to evidence in the verification table
    numerical: <scope>
    adversarial_audit: [<round ids>]
    specialist_review: none
  open_items: [<named gaps or missing references>]
  novelty: <§4.1 verdict, search date, report link>
```

Add a header with title, authors, version, DOI, repository, status and AI-use statement, and a vocabulary block defining every status and verification kind used.

## 12. Revision notes and sources

### Changes

Current and previous issue only. The full version history is in `math_research_strategy_evaluation_v1_12.md`.

| Version | Main changes |
| --- | --- |
| v1.12 (2026-12-16) | §8.5: "substantive change" defined; model family counted relative to the drafter; relation to the manuscript review stated; transition for older Lean pilots. §8.6: public repository needs the stable review first; outreach drafts held until a trigger. Use prompt v1.9, file convention v1.4, evaluation v1.12 and compute policy v1.2. |
| v1.11 (2026-12-16) | Consistency corrections and updated cross-references. |

As of v1.7 the strategy is split into this core file (§0–§9, working templates, sources) and the evaluation file (pilot, rule register, pilot templates, history, Appendix A). Section numbers are unchanged; moved sections remain as stubs here.

### Sources

- **[S1] Terence Tao, "Learn the limitations of your tools."** Expert methodological advice supporting attention to counterexamples, model situations and comparative tool limitations. It is not controlled evidence for an optimal research policy. https://terrytao.wordpress.com/career-advice/learn-the-limitations-of-your-tools/
- **[S2] Terence Tao, "Be flexible."** Expert advice on revising research goals and maintaining feasible intermediate plans. https://terrytao.wordpress.com/career-advice/be-flexible/
- **[S3] Georges Gonthier, "Formal Proof—The Four-Color Theorem," Notices of the AMS 55(11), 2008, pp. 1382–1393.** A primary account of a formalized proof and of the importance of specifying the intended theorem correctly. Accessible copy: https://www.cs.cornell.edu/courses/JavaAndDS/files/Gonthier4ColorCoq.pdf

Checked during v1.2, not re-browsed since. They support only the narrow points attributed to them. The new theory-building, exploration, and documentation-profile recommendations are unsourced design choices (~), not findings attributed to these sources.

---

## Appendix A. Retrospective review protocol

Moved to `math_research_strategy_evaluation_v1_12.md` (same section numbers, A.1–A.9). It is an optional protocol for retrospective review of the policy, not part of ordinary research.

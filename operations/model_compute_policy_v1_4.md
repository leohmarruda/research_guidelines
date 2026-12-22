# Models, agents and computation

Version 1.4 · 22 December 2026 (v1.4: model edit register and drafter provenance in §2; v1.3: corrects this laptop's measured GPU memory to 4 GB; v1.2: model family, handoff batching, queue preconditions and other GPUs). Applies to every project. It decides who does the work and where it runs; the area guidelines decide what counts as evidence. Approved project budgets and protocols prevail. Thresholds are starting defaults, not measured optima.

## 1. Use the cheapest tier that can do the task reliably

| Tier | Use for |
| --- | --- |
| No model (script, grep, test suite) | anything deterministic: search, counting, format conversion, numeric checks |
| Haiku (`explorer`, `summarizer`, `test-runner`) | locating files and definitions, condensing material over ~300 lines, running tests and builds |
| Sonnet (default) | implementation, edits, routine derivations, literature bookkeeping, overnight tasks |
| Opus | research direction, hard proofs or debugging after a failed attempt, adversarial review of a dependency-bearing claim, anything about to be shared |
| Fable | only when the author asks |
| OpenAI (Sol, Astra) | manual only, see §3 |

- Exception: editing an already reviewed, stable manuscript stays on Sonnet, even before sharing; the review is what needs Opus.
- Escalate on a concrete trigger, not on difficulty alone: two failed or uninformative attempts; a newly proved or load-bearing claim; a release. At most once per path per checkpoint.
- Give the expensive model a bounded packet (one question, the relevant statements, what was tried), not the whole project.
- Come back down once the hard step is done. If a session is already on Opus, delegate mechanical work to cheaper agents.
- A cheaper model's output that carries a conclusion is checked before use.

## 2. Agents

- Spawn an agent when it keeps bulk material out of the main context or does independent work in parallel. Otherwise do the task inline.
- One agent per question; set its model explicitly; ask for a short report with file paths.
- Start at most 3 in parallel unless the author asks for more. Agents do not spawn agents.
- Architecture, research judgment and final edits stay with the main agent.
- Agreement between agents of the same family is not independent verification.
- **Family is relative to the drafter.** A reviewer is *same-family* if it belongs to the model family that drafted or last substantively edited the work under review, and *cross-family* otherwise. While Claude drafts, a Claude review (Sonnet or Opus) is same-family and an OpenAI review is cross-family. Label rounds recorded earlier by the same rule, relative to whoever drafted that text; a round that was same-family by this rule does not count toward a two-family requirement.
- **Record the drafter.** Record the originator and last substantive editor of each audited claim in the project's `MODEL_EDIT_REGISTER.md`, at the time of the edit, following [model_edit_register_v1_0.md](model_edit_register_v1_0.md). Where the register shows the drafter as unknown, review credit toward a two-family requirement is not counted for that claim until provenance is established; the author may decide otherwise, and the decision is recorded.

## 3. OpenAI models: manual activation

- Agents never call the OpenAI API, Codex or ChatGPT on their own.
- When a second model family is warranted (cross-family audit, stalled path), write a handoff file in the project (question, context, files to attach, expected output), tell the author, park only the dependent path and continue.
- The author runs it in the subscription interface and returns the answer. Record model and date. Treat the answer as material to check.
- Because the author is the throughput limit, batch handoffs: keep a list of pending ones in the project, ordered by what blocks a release or a decision, and combine independent questions into one packet. Do not send a handoff for work that is not on the critical path.
- **Exception, OpenAI models as the object of study** (benchmarks, judge panels): a project whose protocol and budget the author has approved (§5) may run its own pipeline against the named OpenAI models. That is the project's runner, not an agent choosing to call a model. The protocol must name the models and the budget; agents add none and never use such a call as a reviewer.
- This overrides any routing text in the area prompts that assumes a different default model. Their handoff templates may be used.

## 4. Where computation runs

| Expected cost | Where |
| --- | --- |
| under ~2 min | now, in the session |
| ~2 to 30 min | background, in the session |
| over ~30 min, or it would block the laptop | `SHARED/overnight/QUEUE.md` |
| model or memory beyond this laptop's GPU (RTX 3050, 4 GB) | another authorized GPU, see §5 |

- Estimate first; if unsure, time a small sample.
- Run a smoke test before queuing a long job.
- Long jobs save checkpoints and can resume. Record command, seed, versions and output path.
- One GPU process and one Lean job at a time.
- A queue task states project, action, done criterion, cap, GPU and `Model:` (`sonnet` unless §1 justifies `opus`). The worker cannot ask questions, so decide them beforehand.
- A queue task also states its **preconditions**: every author decision, confirmation or approval it needs. A task with an unmet precondition is not queued; it goes under "Waiting on the author" until the author has answered.
- This laptop's GPU is an RTX 3050 with 4 GB of reported memory (4,096 MiB from `nvidia-smi` on 18 December 2026). Any other GPU the author already has access to at no charge may be used once the project records host, memory and the author's authorization. Renting hardware is §5.
- Local small models (`SHARED/local_llm`) are for pipeline tests and validated narrow tasks, not for judgments their README warns against.

## 5. Cloud and paid resources

- Renting hardware or using any paid API needs the author's authorization, except within a budget already approved in the project.
- Prepare a self-contained package before asking: code, pinned versions, data, one launch command, expected runtime, memory, estimated cost and where results come back.
- Never send restricted, identifiable or unpublished sensitive data outside without authorization.

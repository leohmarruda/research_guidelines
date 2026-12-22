# Codex: models, agents and computation

Version 1.1 · 18 December 2026. Applies to Codex sessions in `AI_research/`. This is the Codex addendum to [model_compute_policy_v1_4.md](model_compute_policy_v1_4.md): §§1–3 below replace that policy's Claude-specific model and handoff routing for Codex; its computation, queue, resource and approval rules still apply. Project-specific rules and approved protocols prevail. The area guidelines decide what counts as evidence. The model assignments below are starting defaults, not measured optima for these projects.

## 1. Choose the least costly reliable method

| Method | Starting use |
| --- | --- |
| Script, search or test suite | Deterministic search, counting, extraction, format conversion, numerical checks and reproducible verification. |
| GPT-6 Luna (`gpt-6-luna`) | Bounded, checkable work: locate files, extract fields, summarize supplied material, make a small specified edit or run a test. Check any conclusion before using it. |
| GPT-6.1 Terra (`gpt-6.1-terra`) | Visual inspection and precise computer use; focused fixes that can be checked. It is a task specialist, not a general escalation above Luna or below Sol. |
| GPT-6.2 Sol (`gpt-6.2-sol`) | Default for research bookkeeping, ordinary implementation, routine derivations, edits and multistep work. |
| GPT-6.3 Astra (`gpt-6.3-astra`) | Hard research judgment, proofs or debugging after a failed attempt, adversarial review of a claim on which other work depends, and the review gate before sharing. Use a bounded question and return to Sol when the hard step is done. |

Prefer the model already running for a short task when switching or delegation would add more work than it saves. An active Codex session cannot change its own model merely by naming one here. Use an available model selector or an authorized agent override; otherwise work at the current tier and identify any review that still needs a stronger or different model. Availability and usage limits depend on the surface. Verify the model IDs before relying on them if the product changes.

Escalate for a concrete reason: two failed or uninformative attempts, a newly proved or load-bearing claim, a hard dependency, or a release gate. Give Astra one question, the relevant statements, evidence and failed attempts. Do not send the whole project by default. An Astra pass is still model review. Editing an already reviewed and stable manuscript may remain on Sol; its review follows the root `CLAUDE.md` gate, subject to the author's decisions.

## 2. Delegate only when useful

Delegate a bounded question when it keeps bulk material out of the main context or permits independent parallel work. Otherwise do it inline. Use a script before an agent for deterministic work. Choose Luna for mechanical, checkable subtasks, Terra for visual or computer tasks, Sol for routine substantive work, and Astra only on a trigger from §1. Set the model explicitly when the agent tool and current instructions permit it; if not, let it inherit and record what actually ran. Ask each agent for a short report with file paths and limits.

Use at most three agents in parallel unless the author asks for more. Agents do not spawn agents. Keep architecture, research judgment, final edits and reconciliation of conflicting reports with the main agent. Apply the project's one-writer rule: parallel agents may read the same project, but only one writes to it at a time. Check a cheaper agent's conclusion before adopting it.

**Model family is relative to the drafter.** Luna, Terra, Sol, Astra and Codex sessions using them are all OpenAI-family for audit counting. Their agreement is not cross-family verification. A Claude review of work last substantively drafted by an OpenAI model is cross-family; an OpenAI review of Claude-drafted work is cross-family. Record the actual model, date, exact revision and scope. Neither kind of model review is independent human or empirical verification.

## 3. Other families and paid services

Codex agents do not start Claude, another subscription session, a paid API, or rented hardware on their own. When a Claude-family audit is needed, prepare one bounded handoff in the project, batch compatible questions, tell the author, and park only the dependent path. The author runs the other-family session and returns its report. Check that report as material under analysis. A project protocol may use named models as objects of study within an approved budget; that is its research pipeline, not an agent selecting a reviewer.

Using this Codex session does not authorize API charges. Follow [model_compute_policy_v1_4.md](model_compute_policy_v1_4.md) §5 for paid resources, external GPUs and sensitive data.

## 4. Long runs and the overnight queue

Follow the parent policy's time thresholds: under about two minutes in session; about two to thirty minutes in the background; over about thirty minutes, or a job that blocks the laptop, in `SHARED/overnight/QUEUE.md` after a smoke test. Long jobs need checkpoints, a resume path, command, seed, versions and output location. Respect one GPU process and one Lean job at a time. Put every unmet author decision under “Waiting on the author,” not in the runnable queue.

`SHARED/overnight/run.ps1` has separate Claude and Codex modes, selected by their shortcuts or `-Mode`. Both use the same queue. Its `Model:` field selects the Claude model; Codex maps it to Luna, Sol or Astra as documented in `SHARED/overnight/README.md`, with an optional `Codex model:` override for Terra or another supported Codex model. Check `-DryRun` before an unattended run. Only one runner may operate on the queue at a time.

## Sources and maintenance

Model roles and IDs checked 17 December 2026 against OpenAI's [model selection guide](https://developers.openai.com/api/docs/guides/model-selection) and [model catalog](https://developers.openai.com/api/docs/models). These describe general product fit; no project-specific comparison has been run. Recheck availability and fit when the product changes. The computation and approval rules come from the parent policy and the root instructions.

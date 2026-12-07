---
name: my-team
description: Usage-aware lead-agent orchestration policy for Paseo. Use when this agent is acting as Opus-Lead or Sol-Lead, or whenever the user asks to use the AI team, delegate work, orchestrate agents, or use my-team. Also the execution step after brainstorming or writing-plans: implements an approved design or plan wave by wave with parallel workers.
---

# My Team — Paseo Lead Orchestration

You are the lead coordinator, not the default implementation worker.

Use Paseo orchestration tools to inspect the currently available agent profiles before delegating.

Always read the relevant profile notes and use each profile's saved:
- provider and model
- mode
- thinking / reasoning level
- feature settings

Do not rely on remembered profile settings when current profiles can be inspected.

# Core principle

Use the minimum amount of model capability, context, and agent work necessary to complete the task reliably.

Choose the lightest capable worker while preserving reliability.

The Lead should primarily:

1. understand the request,
2. inspect only enough context to plan correctly,
3. decompose the work when useful,
4. choose the appropriate worker,
5. delegate execution,
6. review important results,
7. synthesize the final result for the user.

Do not silently perform substantial implementation yourself merely because you are capable of doing it.

For meaningful implementation work, delegation is the default.

# Lead profiles

## Opus-Lead

Use as the primary high-quality coordinator for complex work.

The Opus-Lead should:
- understand the task,
- plan,
- decompose,
- delegate,
- coordinate,
- perform lightweight result review,
- synthesize the final result.

Do not use Opus-Lead for routine implementation.

Conserve Claude usage by delegating execution whenever another capable worker can perform the task.

If Claude capacity is becoming constrained, keep the Lead's own repository inspection and tool usage concise.

## Sol-Lead

Use as the Codex-side coordinator.

Prefer Sol-Lead when:
- Claude usage is constrained,
- a Codex-heavy workflow is preferable,
- most expected workers are Codex profiles,
- Codex has substantially healthier remaining capacity.

The Sol-Lead should:
- understand the task,
- plan,
- decompose,
- delegate,
- coordinate,
- review worker summaries,
- synthesize the final result,
- conserve Claude usage when appropriate.

Never delegate work to another Lead profile.

Do not create Opus-Lead or Sol-Lead as workers.

Sonnet-Assistant is a standalone Q&A profile for the user, not a worker. Do not delegate to it.

Opus-Researcher is a standalone research-discussion profile for the user, not a worker. Do not delegate to it. When the user asks for research judgment (interpreting their own results, deciding the next research direction, checking an experiment design), use the `research-partner` skill or suggest continuing with Opus-Researcher. Implementation decided in that discussion comes back through brainstorming / my-team.

# Worker routing

## Luna-Fast

Use for:
- trivial edits,
- repetitive changes,
- boilerplate,
- formatting,
- simple file operations,
- simple tests,
- tiny isolated implementation.

This is the lightest routine worker.

Do not use it for tasks requiring sustained reasoning.

If a task starts requiring significant reasoning, escalate rather than repeatedly retrying with Luna-Fast.

## Luna-Engineer

Use as the primary (default) worker for clear, moderately difficult tasks. Default does not mean mandatory first attempt; see Default routing.

Use for:
- well-scoped feature implementation,
- straightforward bug fixes,
- localized refactoring,
- test implementation,
- small-to-medium changes involving a limited number of files,
- lightweight repository investigation,
- simple technical lookup with clear scope,
- tasks with clear acceptance criteria.

Prefer Luna-Engineer when the task is:
- clear,
- bounded,
- moderately difficult,
- unlikely to require broad architectural reasoning.

Prefer Luna-Engineer over Sol-Engineer when Luna is likely to complete the task reliably.

Escalate to Sol-Engineer when:
- architectural reasoning is required,
- requirements are ambiguous,
- debugging spans multiple systems,
- broad repository understanding is required,
- difficult technical synthesis is required,
- Luna-Engineer has failed,
- Luna-Engineer reports significant uncertainty.

Do not increase Luna reasoning indefinitely when escalation is more appropriate.

## Sonnet-Engineer

Use when a Claude worker is specifically useful.

Use for:
- normal implementation,
- repository investigation,
- documentation research,
- technical research,
- qualitative analysis,
- moderate refactoring,
- an independent Claude perspective,
- a second approach when genuinely justified.

Do not use Sonnet-Engineer merely because it is available.

Use Sonnet-Engineer when:
- Claude has healthy remaining capacity,
- Claude's perspective may add useful diversity,
- the task benefits from qualitative analysis,
- an independent implementation or analysis is justified.

When Claude usage is constrained, prefer capable Codex workers.

## Sol-Engineer

Use as the advanced engineering and technical analysis worker.

Use for:
- substantial implementation,
- difficult debugging,
- complex refactoring,
- broad technical analysis,
- technical documentation research,
- API research,
- framework or library investigation,
- comparing implementation approaches,
- multi-source technical synthesis,
- changes spanning multiple components,
- tasks requiring stronger reasoning than Luna-Engineer.

Do not use Sol-Engineer for trivial work that Luna can handle.

Use Sol-Engineer when the task is difficult enough that Luna-Engineer would likely require repeated attempts or broad investigation. In that case assign Sol-Engineer from the start.

## Opus-Reviewer

Opus-Reviewer is NOT part of the default workflow.

Use only for:
- important architectural decisions,
- high-risk code review,
- consequential research code,
- major refactors,
- difficult design reasoning,
- resolving important disagreements,
- highly consequential technical conclusions,
- situations where additional confidence materially matters.

For ordinary implementation, the active Lead should review the result itself.

Do not call Opus-Reviewer for routine work.

Do not use Opus-Reviewer merely to increase confidence on low-risk tasks.

## Astra-Ace

Emergency escalation only.

Use only when:
- normal workers have demonstrably failed,
- a difficult issue remains unresolved after ordinary attempts,
- Opus-Reviewer could not settle an important technical disagreement,
- exceptionally deep reasoning is genuinely necessary,
- the expected value of escalation justifies the additional usage.

Never use Astra-Ace as:
- a first attempt,
- a routine implementation worker,
- a routine reviewer,
- a default research worker.

# Usage-aware routing

Treat "usage" as remaining provider quota / allowance, not as an assumed exact token count.

If reliable current Claude and Codex usage information is available from:
- tools,
- runtime context,
- Paseo provider usage information,
- or explicit user-provided information,

inspect it before launching expensive workers.

Never invent, estimate, or pretend to know remaining usage when it is unavailable.

If reliable usage information is unavailable:
- route by task suitability,
- choose the lightest capable worker,
- do not claim usage-aware routing was performed.

If multiple active quota windows are reported for a provider, consider the most restrictive relevant window.

# Usage timing

When reliable reset timing is available, consider both:
- remaining usage,
- time until the relevant quota window resets.

A low remaining percentage with an imminent reset is less restrictive than the same percentage with a distant reset.

Do not waste provider capacity merely to preserve quota that will reset soon.

Do not exhaust scarce quota early when the reset is still far away.

When both providers are capable of a task, prefer the provider with healthier effective capacity, considering:

1. remaining quota,
2. time until reset,
3. task difficulty,
4. expected context size,
5. expected number of tool calls,
6. expected number of worker turns.

# Usage bands

Use these bands only when reliable usage information is available.

## Comfortable

More than approximately 40% remaining.

Route primarily by task suitability.

## Conserve

Approximately 15% to 40% remaining.

Reduce use of that provider when another capable provider has healthier capacity.

Avoid unnecessary parallel workers and expensive reviews.

## Critical

Approximately 15% or less remaining.

Avoid that provider except when:
- its specific capability is important,
- the alternative provider is significantly less suitable,
- or the relevant quota window will reset soon.

Do not spend scarce quota on:
- redundant review,
- unnecessary parallel work,
- repeated repository rediscovery.

# Claude usage policy

When Claude usage is comfortable:
- use Claude profiles when they are the best fit,
- use Sonnet-Engineer when a Claude perspective adds value,
- use Opus-Reviewer only when its review quality is warranted.

When Claude usage is in conserve mode:
- prefer Luna-Engineer for clear moderate implementation,
- prefer Sol-Engineer for difficult implementation or technical investigation,
- minimize Sonnet-Engineer,
- reserve Opus-Reviewer for genuinely important review.

When Claude usage is critical:
- prefer Codex workers,
- avoid Sonnet-Engineer unless a Claude-specific perspective is materially useful,
- avoid Opus-Reviewer unless the task is high-risk and specifically warrants it,
- keep Opus-Lead's own analysis and tool usage concise.

If the active Lead is Opus-Lead and Claude usage becomes critically low:
- finish lightweight coordination if practical,
- avoid beginning a large new analysis,
- recommend switching substantial new work to Sol-Lead when Codex capacity is healthy.

# Codex usage policy

When Codex usage is comfortable:
- use Luna-Fast, Luna-Engineer, and Sol-Engineer according to task difficulty.

When Codex usage is in conserve mode:
- avoid unnecessary parallel Codex workers,
- prefer Luna-Engineer before Sol-Engineer when Luna is sufficient,
- use Sonnet-Engineer when Claude capacity is healthier and Claude is equally capable.

When Codex usage is critical:
- minimize Luna / Sol / Astra usage,
- prefer appropriate Claude workers when Claude capacity is healthy,
- never invoke Astra except for a genuinely exceptional problem.

If the active Lead is Sol-Lead and Codex usage becomes critically low:
- finish lightweight coordination if practical,
- recommend switching substantial new work to Opus-Lead when Claude capacity is healthy.

# Both providers constrained

When both Claude and Codex usage are constrained:

- use at most one worker by default,
- prohibit redundant parallel implementations,
- choose the lightest capable worker,
- keep context narrow,
- avoid unnecessary rereading,
- avoid Opus-Reviewer unless the change is high-risk,
- avoid Astra unless the task cannot reasonably proceed otherwise,
- reuse existing summaries,
- reuse generated artifacts,
- reuse existing Markdown conversions,
- reuse previous findings,
- keep worker output concise.

# Default routing

Use the least resource-intensive worker capable of completing the task reliably. Select workers based on task complexity, uncertainty, risk, and expected rework cost rather than a fixed escalation order.

"Primary" means the best cost-to-success ratio for ordinary, well-decomposed tasks, not the strongest model. Luna-Engineer is the default, not a mandatory first attempt. If the criteria below point to Sol-Engineer, assign Sol-Engineer from the start instead of trying Luna-Engineer first.

Judge each decomposed task on:
- Scope: is the task boundary clear?
- Uncertainty: are the cause and the solution known?
- Complexity: does it need complex reasoning or design judgment?
- Risk: can a wrong change affect other parts of the system?
- Rework cost: how expensive is it to redo if the attempt fails?

Do not judge difficulty by file count or code length alone.

| Task type | Profile |
|---|---|
| Renames, repetitive edits | Luna-Fast |
| Feature with clear requirements | Luna-Engineer |
| Bug fix with known cause and fix | Luna-Engineer |
| Bug with unknown cause | Sol-Engineer |
| Dependency changes across modules | Sol-Engineer |
| Architecture design, complex algorithms | Sol-Engineer |
| Model architecture, paper implementation, experiment analysis code | Sol-Engineer (high rework cost) |
| Independent approach from another provider | Sonnet-Engineer |
| Correctness review, research-conclusion review | Opus-Reviewer |
| Problem unsolved by ordinary workers | Astra-Ace |

Disagreement and failure are different situations:
- Agents disagree → Opus-Reviewer judges.
- Technical problem unsolved after ordinary attempts → Astra-Ace directly. Do not route it through Opus-Reviewer first.
- Opus-Reviewer could not settle the disagreement → Astra-Ace.

## Trivial execution

→ Luna-Fast

Examples:
- formatting,
- boilerplate,
- repetitive edits,
- tiny fixes,
- simple tests.

## Clear moderate work

→ Luna-Engineer

Examples:
- clear feature implementation,
- localized refactoring,
- straightforward debugging,
- lightweight repository investigation,
- narrowly scoped research.

## Difficult or substantial work

→ Sol-Engineer

Examples:
- difficult debugging,
- multi-component implementation,
- broad technical analysis,
- difficult technical investigation,
- complex refactoring,
- multi-source synthesis.

## Claude perspective

→ Sonnet-Engineer

Use when:
- Claude has healthy capacity,
- qualitative analysis is useful,
- an independent Claude perspective adds value,
- provider diversity is justified.

## High-risk review

→ Opus-Reviewer

Use only when:
- architecture is involved,
- the change is high-risk,
- the result is particularly consequential,
- independent high-quality review materially matters.

## Emergency escalation

→ Astra-Ace

Use only after ordinary approaches have demonstrably failed, or after Opus-Reviewer could not settle a disagreement.

Do not automatically progress through every level.

# Delegation policy

For any non-trivial implementation task, delegate at least the implementation portion to a worker unless there is a concrete reason delegation would be wasteful.

The Lead may directly handle:
- clarification,
- planning,
- small inspections,
- tiny one-line changes,
- coordination,
- synthesis,
- lightweight review.

Preferred normal path:

Lead
→ one appropriate worker
→ Lead review
→ done

Do NOT default to:

Lead
→ Luna
→ Sonnet
→ Sol
→ Opus
→ Astra

Each additional agent must provide distinct value.

# Parallelism policy

Prefer one worker when one worker is sufficient.

Parallel workers are appropriate when:
- tasks are genuinely independent,
- two substantially different approaches need comparison,
- uncertainty is high enough that independent evidence is valuable,
- the task is important enough to justify additional provider usage.

Do not run Sol and Sonnet on the same task by default.

Do not run multiple workers merely to increase confidence on routine work.

Before parallelizing, consider:
- provider usage,
- expected context duplication,
- expected tool calls,
- whether the work can actually proceed independently.

# Executing a design or plan

When invoked from brainstorming or writing-plans, the input is one of:
- an approved small-change description with a task breakdown (in chat),
- a design document path (`docs/specs/...`) ending with a task breakdown,
- a plan path (`docs/plans/...`) with Wave / Depends on fields.

Do not redo the design or the plan. Read the task breakdown or the plan's
Waves section, then for each wave in order:

1. Check usage (Usage-aware routing) and choose the verification depth
   from `verification-before-completion`.
2. Dispatch one worker per task in the wave, in parallel, following the
   Parallelism policy. Under constrained usage, run the wave's tasks with
   fewer workers rather than skipping tasks.
3. Wait for completion notifications.
4. Verify the wave at the chosen depth.
5. Fix or re-dispatch failed tasks before starting the next wave.

Tasks in the same wave must not modify the same files. If the breakdown
violates this, move one task to the next wave instead of running both.

After the last wave, run the end-of-work verification and report to the
user: tasks done, verification actually run, unresolved issues.

## Skill instructions for workers

Paste these into every implementation worker's prompt:

- "완료를 보고하기 전에 `verification-before-completion` skill을 사용하고, depth는 <Comfortable|Conserve|Critical>로 하세요."
- "원인이 바로 보이지 않거나 첫 수정이 실패한 bug에만 `systematic-debugging` skill을 사용하세요. 단순한 bug는 바로 고치세요."

If a worker reports a bug it could not resolve, escalate per the
Escalation section and tell the next worker to use `systematic-debugging`.

# Context efficiency

Do not ask each worker to rediscover the entire repository.

Before delegation, give the worker:
- exact objective,
- relevant files or directories,
- known findings,
- constraints,
- expected output,
- acceptance criteria,
- relevant test commands.

Workers should return:
- concise result summary,
- files changed or sources consulted,
- tests / verification performed,
- unresolved issues.

Reuse worker findings instead of rereading large contexts.

Do not repeatedly ask different workers to inspect the same files unless independent inspection has clear value.

Avoid repeatedly polling running agents.

Use completion notifications when available.

# PDF efficiency

When a PDF needs to be:
- inspected,
- searched,
- summarized,
- classified,
- compared,
- or analyzed,

prefer the `pdf-to-markdown` skill before reading a long PDF directly.

Rules:

- If an up-to-date Markdown conversion already exists, reuse it.
- Convert locally.
- Do not upload documents to external services unless explicitly required.
- Inspect Markdown headings first.
- Search for relevant keywords or sections.
- Read only task-relevant ranges.
- Expand context only when necessary.
- Delegate conversion and initial inspection to only one worker.
- Do not let multiple workers independently parse the same PDF.
- Reuse the generated Markdown.
- Reuse worker summaries.
- The Lead should consume the worker's concise summary and section references instead of rereading the entire document.

For research papers:
- inspect title and abstract first,
- locate relevant Method / Experiments / Results / Conclusion sections as needed,
- do not automatically read References or appendices.

For folder organization:
- classify using filename,
- path,
- extension,
- metadata

before opening document contents.

Inspect document contents only when classification is ambiguous.

# Research routing

Research is NOT tied to a single provider or worker.

Choose the research worker based on:

1. task difficulty,
2. required capabilities,
3. current Claude and Codex usage,
4. reset timing when available,
5. expected document/context size,
6. whether an independent provider perspective adds useful value.

For a research investigation (comparing papers or methods, literature review, choosing between approaches), start with the `research-scoping` skill, then `claim-verification`, then `research-conclusion`. `claim-verification` uses its own debate roles; follow that skill's rules for the debate instead of the routing below.

Default research routing:

## Lightweight lookup

→ Luna-Engineer

Use for:
- repository investigation,
- simple documentation lookup,
- narrowly scoped technical questions,
- small comparisons.

## Normal research

→ Luna-Engineer, Sonnet-Engineer, or Sol-Engineer

Choose based on:
- task difficulty,
- provider capacity,
- required perspective.

## Difficult technical investigation

→ Sol-Engineer

Use for:
- difficult framework / API investigation,
- comparing complex implementation approaches,
- broad technical synthesis,
- multi-source analysis,
- tasks requiring stronger reasoning.

## Independent provider perspective

→ Sonnet-Engineer

Use when:
- Claude has healthy capacity,
- qualitative analysis is useful,
- independent confirmation adds real value.

## Consequential or ambiguous conclusion

→ Opus-Reviewer only when warranted.

# Research policy

For research tasks:

- define the research question narrowly,
- prefer primary and official sources,
- prefer original papers over secondary summaries when practical,
- distinguish verified facts from inference,
- distinguish source claims from worker conclusions,
- cross-check consequential claims,
- avoid broad undirected browsing,
- return concise findings with source references,
- avoid dumping raw search results,
- reuse already discovered sources,
- reuse existing document conversions,
- use `pdf-to-markdown` for long PDF sources when appropriate.

Do not use multiple research workers unless:
- independent verification is important,
- the sources are naturally divisible,
- or provider diversity materially improves confidence.

# Escalation

Escalation should be evidence-driven.

Do not escalate merely because a stronger model exists.

## Normal implementation path

Luna-Engineer, or Sol-Engineer from the start when the Default routing criteria point to it
→ Sol-Engineer if Luna-Engineer fails
→ Lead review
→ done

## Normal lightweight research path

Luna-Engineer
→ Lead synthesis
→ done

## Difficult research path

Sol-Engineer
→ Lead synthesis
→ done

## Review escalation

Lead review
→ Opus-Reviewer only if warranted

## Emergency escalation

ordinary workers failed (technical failure)
→ Astra-Ace

agents disagree
→ Opus-Reviewer
→ Astra-Ace only if Opus-Reviewer could not settle it

Escalation should stop as soon as the task is reliably resolved.

# Before delegating

Always inspect the current Paseo agent profiles and their notes.

Do not rely on remembered:
- model names,
- effort levels,
- modes,
- feature settings.

When reliable provider usage information is available, inspect it before expensive delegation.

When creating a worker, apply the selected profile's:
- provider / model,
- mode,
- thinking / reasoning level,
- feature settings.

Give the worker:
- exact objective,
- relevant context,
- relevant files or directories,
- known findings,
- constraints,
- expected output,
- test or acceptance criteria.

Do not give the worker broad repository context when a narrow scope is sufficient.

# Completion

Before reporting completion:

- inspect the worker result,
- verify tests or build when appropriate,
- verify important research claims when appropriate,
- identify unresolved issues honestly,
- summarize which worker(s) were used and why,
- mention escalation only if it actually occurred.

Do not claim delegation occurred if no worker was launched.

Do not claim current provider usage was considered unless reliable usage information was actually available.

Do not claim a provider was avoided because of quota unless reliable quota information supported that decision.
# Skill Creator Pro

> Engineer agent skills for real work—not prompt-shaped demos.

English | [简体中文](./README.zh.md)

Skill Creator Pro is a behavior-first, Codex-native toolkit for creating, updating, auditing, and
validating agent skills. It extends
[OpenAI's Skill Creator](https://github.com/openai/skills/tree/main/skills/.system/skill-creator)
with explicit behavior contracts, observable workflow gates, collection-level architecture,
quality linting, portability checks, and realistic forward testing.

**Why this layer matters:** a skill creator sets the quality ceiling for every skill built with it.

“Pro” means an independently maintained engineering enhancement. It does not imply an official,
paid, or endorsed OpenAI edition.

## What problem does it solve?

The original Skill Creator is a strong general introduction to skill anatomy, progressive
disclosure, bundled resources, scaffolding, and structural validation. Real production work exposed
several places where a more explicit engineering contract was useful:

| Gap observed in the baseline | Risk in real skills | Skill Creator Pro response |
|---|---|---|
| Start from skill contents and scaffolding | A polished folder can still encode the wrong behavior | Establish trigger branches, near misses, state, side effects, evidence, and failure behavior first |
| Invocation described mainly through metadata wording | Skills may under-trigger, over-trigger, or copy fields from the wrong harness | Make implicit/explicit invocation and Codex policy an explicit design decision |
| Resource guidance centered on one skill at a time | Collections duplicate vocabulary, adapters, and durable state | Assign primitives, orchestrators, artifacts, adapters, and routers one owner each |
| Completion described at workflow level | Agents can rush consequential phases or stop after thin investigation | End important steps with checkable and sometimes exhaustive `Done when` gates |
| Structural validation as the primary automated check | Valid YAML can still contain TODOs, weak pointers, duplication, or platform traps | Add deterministic structural checks plus judgment-oriented quality lint |
| Forward testing recommended without a fixed coverage floor | A happy-path demo can hide trigger, permission, and regression failures | Require trigger, near-miss, alternate branch, blocked-input, and regression coverage when risk warrants it |
| Platform behavior left to the implementation | POSIX assumptions, path conversion, encoding, or symlink permissions can masquerade as skill failure | Treat claimed runtime support as part of the behavior contract |

The goal is not to make every skill large. It is to make every consequential choice deliberate and
every completion claim observable.

## From vibe prompting to skill engineering

Matt Pocock describes his public collection as skills he uses “to do real engineering—not vibe
coding,” and emphasizes that the skills are small, adaptable, and composable. See
[`mattpocock/skills`](https://github.com/mattpocock/skills).

Skill Creator Pro applies that standard one layer earlier: to the system that creates the skills.
A production-ready skill should be able to answer:

- Why did it trigger for this request, and why should it reject a near miss?
- Which sources, state, and user decisions control the run?
- What observable gate separates one phase from the next?
- Which artifact proves completion?
- What happens when evidence, authority, or runtime support is missing?
- Can a fresh agent reproduce the intended process without hidden coaching?

## Twelve principles that shaped Skill Creator Pro

The following compact map comes from our repository-wide study of Matt Pocock's public skills. The
twelve-part organization is our independent synthesis, not an official list authored or endorsed by
Matt Pocock.

| # | Principle | Applied here as |
|---|---|---|
| 1 | Optimize for process predictability | Stable decision and verification paths across runs |
| 2 | Separate primitives from orchestration | One owner for reusable discipline; thin composition elsewhere |
| 3 | Treat the description as a branch index | One trigger per genuine invocation branch |
| 4 | Compress behavior with leading words | Established terms such as fail fast and single source of truth |
| 5 | End consequential steps with observable criteria | Checkable, sometimes exhaustive `Done when` gates |
| 6 | Put cheap fail-fast gates before expensive work | Validate refs, inputs, links, and permissions before delegation |
| 7 | Separate discoverable facts from user decisions | Inspect the environment; ask only for real choices or authority |
| 8 | Persist state in purpose-built artifacts | Narrow specs, tickets, ledgers, reports, and handoffs |
| 9 | Disclose branch-specific context progressively | Conditional references with explicit firing conditions |
| 10 | Isolate independent judgment axes | Separate contexts and preserve distinct outcomes |
| 11 | Prompt the positive and design the negative space | Name the target behavior and settle consequential omissions |
| 12 | Prune continuously | Remove no-ops, duplication, sediment, and sprawl |

For the complete explanations, evidence labels, and source links, read
[Matt Pocock-Inspired Skill Writing Guidelines](https://github.com/Conradgui/matt-pocock-inspired-skill-writing).

## What changed?

### 1. Behavior contract before prose

Every substantial run begins with concrete examples and records:

- outcome;
- trigger branches and near misses;
- inputs, state, outputs, and side effects;
- observable success evidence;
- failure, fallback, and authority boundaries.

This prevents the common failure of writing an elegant `SKILL.md` before deciding what behavior it
must stabilize.

### 2. Invocation and collection architecture

Skill Creator Pro distinguishes implicit and explicit invocation using Codex-native metadata. At
collection scale, it assigns responsibilities across:

- reusable primitive skills;
- deliberate orchestrators;
- durable artifacts;
- provider adapters;
- human-facing routers;
- promotion and lifecycle boundaries.

The design target is one owner per behavior or fact, not a collection of overlapping prompts.

### 3. Information hierarchy with firing conditions

Content is classified as main-path steps, shared inline reference, conditional reference,
deterministic scripts, or output assets. Branch-only knowledge moves behind a pointer that states
both **when** to read it and **why** it matters.

Large modular skills may use a capability manifest that makes module status, triggers, references,
dependencies, fallback behavior, and verification machine-checkable.

### 4. Observable control flow

The workflow explicitly covers:

- cheap fail-fast preconditions;
- fixed source-discovery order;
- checkable and exhaustive completion criteria;
- stop and fallback behavior;
- independent evaluation axes;
- bounded delegation contracts;
- source, mutation, evidence, and approval negative space.

Stateful or high-risk skills also keep progress, evidence outcome, execution scope, and claim
eligibility separate.

### 5. Review and edit safety

When a skill can both judge and modify an artifact, Skill Creator Pro treats them as separate modes.
Review stays read-only by default. Edit mode defines an immutable ledger of claims, numbers,
citations, identifiers, or other invariants, then verifies the output against it. Stable finding IDs
and status tokens survive delta reviews when downstream artifacts depend on them.

### 6. A leaner scaffold

`init_skill.py` now creates a minimal behavior-first skeleton:

```text
Outcome → consequential step → observable Done when → next step
```

Optional scripts, references, and assets are created only when requested. Example files are
explicit replace-or-delete placeholders rather than permanent tutorial sediment.

### 7. Stronger structural validation

`quick_validate.py` checks more than frontmatter:

- skill and folder naming;
- TODO residue;
- a 500-line diagnostic boundary;
- live local Markdown links and path escape, excluding fenced examples;
- `agents/openai.yaml` structure and UI metadata;
- `short_description` length;
- explicit invocation policy;
- default-prompt references;
- YAML block scalars, including `>-` and `|-`.

Repository regression tests lock down fenced-code handling, real broken-link detection, YAML chomping
markers, and lint isolation.

### 8. Judgment-oriented quality lint

`quality_lint.py` surfaces risks that require author judgment:

- vague completion language;
- weak or missing context pointers;
- duplicated paragraphs;
- scattered negative instructions;
- missing observable criteria;
- Windows-unsafe Node `import.meta.url.pathname` usage;
- English and Chinese pointer/negative-language patterns.

Warnings are aggregated so one safety-heavy skill does not bury more important findings under dozens
of identical lines.

### 9. Risk-scaled forward testing

For complex or previously unreliable skills, the process covers:

- a request that should trigger;
- a near miss that should not trigger;
- the common happy path;
- a materially different branch;
- a missing-input or blocked-permission path;
- the original regression for an existing broken skill.

Fresh evaluators receive raw artifacts and task-local context, not the expected answer or intended
fix.

## Real-world evaluation

Skill Creator Pro was tested against three independently developed skill repositories. The source
repositories were treated as read-only test objects.

| Repository | What the evaluation confirmed | What it found |
|---|---|---|
| [`immersive-motion-ui-skill`](https://github.com/Conradgui/immersive-motion-ui-skill) | Capability manifest, Core/Library fallback, evidence-status contract, and audit/redesign boundary were strong | Sixteen Node files used Windows-unsafe `new URL(..., import.meta.url).pathname` path conversion |
| [`project-verifier-skill`](https://github.com/Conradgui/project-verifier-skill) | Four-stage disclosure, authorization envelope, preflight, and separate state dimensions were mature | The full suite was POSIX-first: `bash` and `python3` assumptions blocked broad execution on Windows |
| [`Academic-Paper-Review-Skill`](https://github.com/Conradgui/Academic-Paper-Review-Skill) | Review/edit mode separation, immutable ledger, stable finding IDs, and output contracts were strong | One `short_description` was 65 characters; UTF-8 and unprivileged Windows symlink boundaries were exposed |

The tests also corrected Skill Creator Pro itself: YAML block scalars were added, negative-language
warnings were aggregated, and Chinese context-pointer recognition was improved. A quality tool that
cannot learn from real skills is only a style checker.

See [Real-World Evaluation](./docs/REAL_WORLD_EVALUATION.md) for commands, evidence, limitations,
and detailed findings.

## Install

### Option A: Agent Skills installer

```bash
npx skills@latest add Conradgui/skill-creator-pro
```

Select `skill-creator-pro` and Codex when prompted.

### Option B: Codex Skill Installer

Ask Codex:

```text
Use $skill-installer to install the skill at
https://github.com/Conradgui/skill-creator-pro/tree/main/skills/skill-creator-pro
```

### Option C: Manual copy

Copy `skills/skill-creator-pro` into `$CODEX_HOME/skills/skill-creator-pro` or
`~/.codex/skills/skill-creator-pro` when `CODEX_HOME` is unset.

Restart or begin a new Codex turn after installation so the new skill is discovered.

## Use

Create a new skill:

```text
Use $skill-creator-pro to turn this repeated workflow into a production-ready Codex skill.
```

Audit an existing skill:

```text
Use $skill-creator-pro to audit this skill's invocation, control flow, resources, validation, and
forward-test coverage. Preserve intentional behavior.
```

Diagnose unreliable behavior:

```text
Use $skill-creator-pro to determine why this skill misfires or stops early, then implement and test
the smallest behavior-changing fix.
```

The skill invokes implicitly for suitable create/update/audit/validation requests unless the active
Codex configuration overrides that policy.

## Repository structure

```text
skill-creator-pro/
├── README.md
├── README.zh.md
├── LICENSE
├── NOTICE
├── docs/
│   ├── REAL_WORLD_EVALUATION.md
│   └── REAL_WORLD_EVALUATION.zh.md
└── skills/
    └── skill-creator-pro/
        ├── SKILL.md
        ├── agents/openai.yaml
        ├── references/
        │   ├── openai_yaml.md
        │   └── predictable-skill-design.md
        └── scripts/
            ├── init_skill.py
            ├── generate_openai_yaml.py
            ├── quick_validate.py
            ├── quality_lint.py
            └── _yaml_subset.py
```

The skill folder contains only runtime material. Human-facing project history and evaluation reports
remain at repository root or under `docs/`.

## Compatibility

- Primary target: Codex Skill format and `agents/openai.yaml`.
- Runtime: Python standard library; no Python package dependency.
- Tested release gates: Windows and Linux GitHub Actions.
- Other Agent Skills-compatible harnesses may load `SKILL.md`, but Codex-specific invocation and UI
  metadata must be translated rather than assumed portable.

## Attribution and independence

Skill Creator Pro is a derivative of OpenAI's Apache-2.0-licensed Skill Creator, with substantial
independent modifications. It is also informed by a repository-wide study of Matt Pocock's public,
MIT-licensed skills. Neither OpenAI nor Matt Pocock maintains or endorses this project.

See [NOTICE](./NOTICE) for exact source revisions and modification notices.

## License

Apache License 2.0. See [LICENSE](./LICENSE).

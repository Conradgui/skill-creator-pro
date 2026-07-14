<!-- Added by Skill Creator Pro in 2026; see the repository NOTICE. -->

# Repository-Wide Predictable Skill Design

This reference synthesizes reusable design patterns from the whole Matt Pocock skills repository and
translates them to Codex. It covers the promoted engineering and productivity skills, their linked
references, and the contrast supplied by the personal, miscellaneous, in-progress, and deprecated
buckets. `engineering/code-review` is one case study, not the source of the whole model.

This is a design model, not a requirement to copy another harness's fields, tool names, or
orchestration primitives.

## Contents

1. [Root objective](#root-objective)
2. [The repository as a system](#the-repository-as-a-system)
3. [Invocation economics](#invocation-economics)
4. [Information hierarchy](#information-hierarchy)
5. [Behavioral steering](#behavioral-steering)
6. [Workflow architecture](#workflow-architecture)
7. [Cases across the repository](#cases-across-the-repository)
8. [Evolution as evidence](#evolution-as-evidence)
9. [External stress-test extensions](#external-stress-test-extensions)
10. [Codex translation](#codex-translation)
11. [Authoring review](#authoring-review)

## Root objective

A skill turns a stochastic agent into a more predictable operator. The target is process
predictability: on repeated runs, the agent gathers the same classes of evidence, respects the same
decision boundaries, and verifies against the same standard. Output can still vary where the task
requires judgment or creativity.

This framing resolves several apparent tradeoffs:

- Concision matters because excess text competes with the control flow for attention.
- Completeness matters where missing a check changes the result.
- Flexibility matters where the environment or task genuinely varies.
- Determinism belongs in scripts and gates; judgment belongs in bounded heuristics.

The authoring question is therefore not "is this document comprehensive?" It is "which words,
artifacts, and checks materially reduce variance in the process?"

## The repository as a system

The repository is designed as a cooperating skill system rather than a bag of prompts. Its mature
skills divide into four layers.

### 1. Reusable disciplines

Model-invoked skills hold behavior that several workflows can reuse:

- `grilling`: one-question-at-a-time decision discovery
- `tdd`: red-green discipline at agreed seams
- `diagnosing-bugs`: a tight, red-capable debugging loop
- `domain-modeling`: active maintenance of domain language and decisions
- `codebase-design`: the shared deep-module vocabulary
- `prototype`: question-driven throwaway logic or UI exploration
- `research`: primary-source reading delegated to a background worker
- `code-review`: independent Standards and Spec judgments

These skills are closer to primitives than end-to-end product flows. They own one behavioral
discipline or vocabulary and can be reached by orchestrators.

### 2. Deliberate orchestrators

User-invoked skills compose the disciplines into a chosen workflow:

- `grill-me` delegates to `grilling`.
- `grill-with-docs` combines `grilling` with `domain-modeling`.
- `implement` drives `tdd`, regular checks, and `code-review`.
- `improve-codebase-architecture` combines code exploration, `codebase-design`, a visual report,
  `grilling`, and `domain-modeling`.
- `to-spec` and `to-tickets` transform conversation into durable implementation contracts.
- `triage` moves requests through a state machine and invokes deeper disciplines only where needed.
- `wayfinder` coordinates a multi-session decision map instead of trying to build the destination.

Several orchestrators are intentionally tiny. Their value is composition and invocation control,
not duplicated guidance. A thin wrapper is justified when it gives the user a deliberate entry point
to a reusable model-invoked discipline.

### 3. Durable state and adapters

The system moves memory out of chat and into artifacts with single responsibilities:

- `CONTEXT.md`: canonical domain glossary
- ADRs: hard-to-reverse, surprising tradeoffs and their reasons
- issue-tracker configuration: provider-specific commands behind one project pointer
- specs and tickets: behavioral contracts and blocking edges
- wayfinder map: low-resolution index; tickets own detailed decisions
- handoff document: a pointer-rich bridge between context windows
- out-of-scope records: institutional memory for durable rejections
- teaching mission, resources, glossary, learning records, lessons, and assets: state for a long-lived
  learning workspace
- fragment and article files: author-owned state reread before every incremental edit

Artifacts are created lazily when the first real fact warrants them. An index points to detail rather
than copying it. Provider-specific behavior lives behind configured references, so the high-level
skill can stay stable across GitHub, GitLab, and local files.

### 4. Routing, promotion, and lifecycle

`ask-matt` is the user-facing router over the system. It names the main idea-to-ship flow, situational
on-ramps, standalone skills, vocabulary layers, and context-crossing tools. The router is maintained
as part of every skill addition, rename, removal, or flow change because a stale router creates a
discoverability failure even when every individual skill is correct.

Buckets encode lifecycle and confidence:

- `engineering` and `productivity`: promoted, documented, plugin-shipped
- `misc`: useful but not central enough to promote
- `personal`: environment-specific rather than general
- `in-progress`: experiments allowed to break or be abandoned
- `deprecated`: retained as evolutionary evidence, excluded from distribution

Promotion is therefore a quality gate at the repository level. A draft is not made universally
discoverable merely because it exists.

### System-level lesson

Design a skill collection by ownership:

- one reusable discipline owns each shared behavior or vocabulary
- explicit orchestrators compose disciplines without restating them
- durable artifacts own cross-session facts and decisions
- adapters own provider-specific mechanics
- a router owns human discoverability
- lifecycle buckets own promotion status

This ownership map is the repository's largest defense against duplication and context sprawl.

## Invocation economics

Invocation spends one of two scarce resources:

- **Model context**: an implicitly discoverable skill keeps trigger metadata available so Codex can
  reach it without being named.
- **Human memory**: an explicit-only skill keeps itself out of implicit routing, so the user must
  remember and invoke it.

Choose implicit invocation when autonomous discovery or skill-to-skill reuse is necessary. Choose
explicit-only invocation when deliberate control is part of the workflow or broad triggering would
be costly. When many explicit skills form a family, use a small router that explains which one fits;
the router reduces human memory cost without making every workflow implicit.

### Description as a branch index

The description is not a body summary. It is the always-visible index from a request to the right
skill. Write it as a compressed branch map:

1. Lead with the action or discipline the skill supplies.
2. Add one trigger for each distinct branch.
3. Remove synonyms that merely restate a branch.
4. Include a reach clause when another skill needs to invoke it.
5. Keep implementation detail in the body.

A missing branch causes under-triggering. A vague umbrella phrase causes over-triggering. Repeated
synonyms spend context while giving one branch disproportionate weight.

## Information hierarchy

A skill contains two semantic kinds of content:

- **Steps**: ordered actions the agent performs.
- **Reference**: facts, rules, examples, schemas, or heuristics consulted while acting.

Place them on an immediacy ladder:

1. in-skill steps used on the active path
2. compact in-skill reference required by every path
3. conditional reference behind a context pointer
4. deterministic scripts and output assets that need not enter context as prose

The placement test is branch coverage. Material every branch needs stays inline. Material only one
branch needs moves behind a pointer that names the firing condition. The pointer's wording controls
whether the agent reads the target reliably; a file's existence alone provides no behavioral value.

### Co-location and authority

Keep a concept's definition, rules, precedence, and caveats together. Co-location prevents the
agent from applying half a concept. Give each meaning one authoritative home, because duplicated
rules drift and accidental repetition overweights them in attention.

Progressive disclosure protects the control flow, not merely the token budget. A short `SKILL.md`
whose essential rules are hidden behind weak pointers is less predictable than a longer one with a
clear active path.

## Behavioral steering

### Leading terms

An established term can recruit a useful pretrained behavior with very few tokens. Examples include
"fail fast," "red-green-refactor," "tracer bullet," and "single source of truth." A good leading
term does more than label a section: the agent can use it to make decisions throughout the run.

Prefer an existing term with strong priors. Coin a term only when the domain needs it, then define it
precisely once. Repeating a compact term is intentional reinforcement; repeating its full definition
is duplication.

### Completion criteria

The end of a step is a control surface. A criterion has two independent qualities:

- **Checkability**: the agent can distinguish done from not done.
- **Demand**: the criterion requires the right depth or breadth of evidence.

"Review the changes" has neither. "Every changed file has a finding or an explicit no-finding
verdict tied to the diff" is checkable and exhaustive. Strong criteria counter both early exit and
thin investigation.

Sharpen the criterion before adding more procedural prose. Split a phase into a fresh context only
when its finish line is inherently fuzzy and later steps demonstrably cause rushing.

### Positive control

Negation makes the forbidden pattern salient. State the positive behavior that occupies its place:

- "cite primary sources" is stronger than "do not use low-quality sources"
- "ask one question and wait" is stronger than "do not overwhelm the user"
- "preserve both intents where compatible" is stronger than "do not discard either side"

Some prohibitions are real safety rails. Keep those explicit, then immediately name the safe action
or stopping behavior.

### Negative space

An omitted decision is not neutral; it is delegated to the model's priors. Read a draft for decisions
it leaves silent: source authority, mutation scope, stopping rules, evidence quality, user control,
and aggregation policy. Fill a silence when variance there would be harmful. Leave it open only when
the variability is intentional, then describe it as a genuine branch or degree of freedom.

This prevents authors from trying to make every skill short by removing the exact constraint that
made its process safe.

### Legwork

File reading, searching, probing, and comparison usually belong inside a step rather than as dozens
of micro-steps. Drive that work through a demanding criterion and an evidence contract. Micro-steps
are useful only when their order, side effects, or failure gates are themselves important.

## Workflow architecture

### Fail-fast gates

Validate cheap, shared preconditions before branching or delegation. A bad ref, empty diff, missing
input, or absent permission should fail once at the top, not independently inside several expensive
workers. This produces clearer errors and prevents contradictory downstream assumptions.

### Fixed discovery order

When several sources can supply an input, state their precedence. A fixed order prevents the agent
from choosing whichever source is easiest on that run. Good discovery orders usually prefer direct
user input or authoritative links, then repository evidence, then a question to the user.

### Independent axes

Separate evaluation dimensions when combining them would let one mask or bias the other. Each axis
needs its own evidence, rubric, and result. Isolation may be conceptual sections in one run or fresh
agent contexts when contamination risk is material. Aggregation should preserve the axes rather than
silently turning them into one score.

Parallelism is a consequence, not the principle. Use it when axes are independent and inputs are
already validated. Serial execution can still preserve separation when concurrency is unavailable.

### Bounded delegation

A delegated prompt should carry:

- the exact artifact or command to inspect
- authoritative sources and precedence rules
- the axis-specific question
- evidence and citation requirements
- judgment labels versus hard violations
- an output bound or schema

Omit the author's suspected conclusion. Otherwise the test or worker measures agreement with leaked
context rather than transferable behavior.

### Explicit aggregation

State what the parent may do to child outputs: quote verbatim, clean wording, deduplicate within one
axis, or rerank. This prevents a well-intentioned aggregator from erasing the architecture of the
review.

## Cases across the repository

No one skill demonstrates the full method. The recurring patterns become visible by comparing
skills with different jobs.

### Grilling: a minimal reusable primitive

`grilling` is only a few paragraphs, but every line changes runtime behavior:

- walk the decision tree rather than accept the first framing
- ask one question and wait, preserving human working memory
- attach a recommended answer so the user can respond efficiently
- look up facts in the environment while reserving decisions for the human
- stop before acting until shared understanding is confirmed

`grill-me` and `grill-with-docs` stay tiny because they compose this primitive instead of copying its
interview rules. The split between facts and decisions also defines the human/agent authority line.

### Diagnosing bugs: a phase gate with teeth

`diagnosing-bugs` makes the feedback loop the dominant phase. The loop must already have run, assert
the user's exact symptom, reproduce deterministically or at a high rate, finish quickly, and run
without unattended human action. The agent cannot progress to hypotheses without this evidence.

Later phases consume the same signal: minimise, rank falsifiable hypotheses, change one variable,
write the regression test at a correct seam, rerun the original scenario, and remove tagged
instrumentation. This is an example of one early artifact coordinating an entire workflow.

### TDD: deleting a redundant workflow

The mature `tdd` skill is reference-only. Its changelog records that the familiar loop did not need a
verbose procedural restatement; the model already knows red-green. The skill keeps only the decisions
that change behavior: agree the seam, work in vertical tracer-bullet slices, require independent
expected values, reject implementation-coupled tests, and keep refactoring in review rather than the
implementation cycle.

This is pruning based on model defaults, not minimalism for its own sake.

### Prototype: branch first, disclose second

`prototype` starts by asking which design question is being answered. Logic/state uncertainty routes
to a tiny terminal driver; visual uncertainty routes to several structurally different UI variants.
The shared body stays short while `LOGIC.md` and `UI.md` carry branch-specific rules.

Both branches share one contract: throwaway code answers one question, runs in one command, exposes
state, avoids persistence by default, and leaves the validated decision in production while the full
prototype is preserved as a primary source off the main line.

### Domain and codebase design: vocabulary as infrastructure

`domain-modeling` owns active changes to the project's domain language. `codebase-design` owns a
separate architectural vocabulary: module, interface, depth, seam, adapter, leverage, and locality.
Other skills invoke these vocabularies instead of maintaining private copies.

This produces both token compression and system coherence. Test names, architecture reports, issue
titles, and design conversations use the same terms. The vocabulary skills are shared reference
modules for thought.

### Setup and issue flows: stable policy over provider adapters

`setup-matt-pocock-skills` discovers project state, asks only questions that genuinely branch, shows
a draft, then writes a small set of configuration pointers. Tracker-specific GitHub, GitLab, and
local-file operations live in separate references.

`triage`, `to-spec`, `to-tickets`, and `wayfinder` speak in the stable vocabulary of issue trackers,
roles, blocking edges, and frontiers. They depend on the configured adapter rather than embedding
provider commands in each workflow. Hard dependencies name setup explicitly; soft dependencies
degrade gracefully when domain documents are absent.

### To-spec, to-tickets, and implement: transformations, not one mega-skill

The idea-to-ship flow is a sequence of artifact transformations:

1. conversation becomes a spec without another interview
2. the spec becomes tracer-bullet tickets with explicit blockers
3. each ticket runs in fresh context through implementation and review

Each boundary has a durable artifact and a defining constraint. Splitting the flow protects context,
supports parallel frontier work, and lets each stage be rerun or inspected independently.

### Wayfinder: multi-session cognition

`wayfinder` handles work too foggy for one context window. Its leading words form an operational
model: destination fixes scope, fog contains in-scope questions not yet sharp enough to ticket,
frontier contains open and unblocked decisions, and the map is an index rather than a store.

One ticket is resolved per session, tickets are claimed before work, details are loaded on demand,
and newly cleared fog graduates into new tickets. If breadth-first exploration finds no fog, the
skill exits early because a map would add ceremony without value.

### Teach and writing skills: stateful collaboration

`teach` turns a directory into long-lived state. Mission controls relevance, trusted resources ground
knowledge, learning records capture demonstrated understanding rather than attendance, the glossary
compresses language, and reusable assets keep lessons consistent. Each artifact has an admission
rule so the workspace does not become a log dump.

The in-progress writing skills show another pattern: separate exploration from exploitation.
`writing-fragments` mines raw material without imposing structure; `writing-shape` and
`writing-beats` consume a fixed pile incrementally. They reread user-owned files before every write,
preserve edits, and ground concepts before later prose depends on them.

### Misc and personal skills: honest scope boundaries

The non-promoted buckets are useful counterexamples to false generality. `obsidian-vault` contains a
hard-coded personal path and local naming conventions; `scaffold-exercises` assumes a particular
course linter and directory schema; `git-guardrails-claude-code` targets one harness's hook format.
Those constraints can make a skill excellent for its owner without making it portable.

The repository labels this specificity instead of advertising it as universal. A general skill
creator should either detect and parameterize environment-specific facts, move them into setup or
adapter artifacts, or keep the skill explicitly personal. Generalization is a product decision, not
a prose rewrite.

### Code review: independent judgment axes

Matt Pocock's `code-review` skill is a useful worked example because its structure is smaller than
the engineering judgment it coordinates.

### 1. It defines two non-substitutable questions

- **Standards** asks whether the diff follows repository conventions and a smell baseline.
- **Spec** asks whether the diff implements the requested behavior.

Good code can implement the wrong requirement; correct behavior can violate repository constraints.
Keeping the axes separate prevents one pass from hiding the other's failure.

### 2. It pins and validates shared input first

The fixed point resolves, the three-dot diff is computed against the merge base, and an empty diff
fails before parallel work begins. Both reviewers therefore receive one stable comparison surface.

### 3. It orders source discovery

The spec lookup follows an explicit sequence: commit references, user path, matching repository
documents, then a user question. Standards likewise come from repository documentation plus a
baseline. Run-to-run source selection is constrained rather than improvised.

### 4. It defines precedence and epistemic labels

Repository standards override the generic smell baseline. Documented breaches may be hard findings;
smells remain judgment calls. Tool-enforced issues are excluded. These rules tell the reviewer not
only what to inspect, but how certain each class of result is allowed to be.

### 5. It isolates the axes

Each reviewer receives only the diff, commits, relevant sources, and its own brief. Isolation keeps
spec expectations from laundering a standards judgment, and style preferences from changing the
interpretation of requested behavior.

### 6. It constrains aggregation

The parent presents two sections and counts each axis separately. It avoids selecting one global
"worst" issue because that would recreate the ranking collapse the design was built to prevent.

### Transferable lesson

The essence is not "always spawn two agents." It is:

1. identify orthogonal questions
2. validate their shared evidence once
3. give each question its own sources and certainty rules
4. isolate them when contamination matters
5. aggregate without destroying the distinction

This pattern applies to security versus usability review, factual accuracy versus editorial quality,
policy compliance versus task fulfillment, and many other compound judgments.

## Evolution as evidence

The deprecated and in-progress buckets show how the author improves skills in practice.

### Generalize repeated disciplines

- `ubiquitous-language` became the broader, active `domain-modeling` discipline.
- `design-an-interface` moved under the shared `codebase-design` vocabulary and its conditional
  design-it-twice reference.
- the interview loop became `grilling`, allowing both `grill-me` and `grill-with-docs` to stay thin.

The direction is from standalone prompts with duplicated guidance toward reusable behavioral or
vocabulary modules.

### Merge overlapping workflow stages

The planning lineage consolidated several plan/issue commands into `to-spec` and `to-tickets`.
`request-refactor-plan` and the older QA flow show more procedural, provider-specific predecessors;
the mature flow separates problem synthesis, vertical slicing, triage state, and implementation.

### Promote only after the contract is sharp

`code-review` and `wayfinder` moved from in-progress to promoted only after their axes, artifacts,
failure gates, and place in the router were explicit. Draft skills remain installable source material
without being advertised as stable defaults.

### Delete no-op process

The TDD workflow was reduced to reference because red-green was already a strong pretrained pattern.
The repository also removes unused skills instead of preserving every experiment. A skill collection
needs subtraction as an ongoing maintenance operation.

### Use failures to refine authority and state

Changelog fixes repeatedly sharpen who decides, where state lives, and which pointer is authoritative:

- grilling separates discoverable facts from user-owned decisions
- wayfinder classifies human-in-the-loop versus autonomous tickets
- tracker lookup follows the configured pointer instead of a hard-coded path
- repository standards override generic code-smell heuristics
- hard setup dependencies are explicit while soft ones remain optional

The stable lesson is to repair the underlying ownership or authority model, not add a local warning
where the symptom appeared.

## External stress-test extensions

Three independently developed Codex skill repositories were used as real-world test objects after
the repository-wide Matt Pocock study. They extend the design model in four useful ways.

### Capability manifests for large modular skills

`immersive-motion-ui` coordinates many conditional modules, references, optional tools, fallbacks,
and verifiers. A machine-readable manifest makes that graph testable: each capability declares its
status, triggers, references, dependencies, fallback, and verification exit. This pattern is valuable
once a routing table becomes too large for prose-only consistency checks. It is unnecessary ceremony
for a small linear skill.

### Multi-dimensional state for high-risk workflows

`project-verifier` keeps phase progress, evidence outcome, execution scope, and claim eligibility
separate. This prevents a completed phase from being mistaken for a positive result, or a pilot from
supporting a full claim. Its authorization envelope is bound to source revision and material limits,
and its preflight validates without making the live call. High-risk skills should model these states
explicitly rather than overloading one `status` field.

### Immutable ledgers and mode boundaries

`paper-review` distinguishes review, delta review, reference audit, and authorial polishing. Editing
requires an immutable ledger for claims, evidence boundaries, terminology, numbers, equations,
citations, and labels. Rechecks preserve finding IDs and exact status tokens. This generalizes to any
skill that both judges and rewrites an artifact: review is read-only, edit mode is explicit, and the
invariants are verified after modification.

### Platform support is part of the behavior contract

The stress tests exposed Windows failures caused by direct use of `new URL(..., import.meta.url).pathname`,
POSIX-only `bash` assumptions, `python3` command names, UTF-8 defaults, and unprivileged symbolic
links. Structural correctness does not prove runtime portability. Test every claimed platform, use
native path conversion and the active interpreter, and state unsupported runtime requirements
instead of letting platform errors masquerade as task failures.

## Codex translation

Matt's repository targets more than one harness and includes Claude-specific metadata and tool
vocabulary. Preserve the design intent while using Codex-native mechanics:

| Design intent | Codex implementation |
| --- | --- |
| Explicit-only skill | `policy.allow_implicit_invocation: false` in `agents/openai.yaml` |
| Skill trigger | Required `description` in `SKILL.md` frontmatter |
| Parallel independent work | Available subagent/collaboration tools when allowed; otherwise separated serial passes |
| Context pointer | Direct Markdown link plus a precise read condition in `SKILL.md` |
| Deterministic operation | Tested script in `scripts/` |
| Product UI metadata | `agents/openai.yaml`, generated against `references/openai_yaml.md` |

Avoid copying unsupported frontmatter such as `disable-model-invocation`. Avoid hard-coding another
harness's tool names into a general skill. State the required capability and use the tools available
in the active environment.

## Authoring review

Use these questions during a substantial skill review:

### Invocation

- Does the description name the outcome before implementation detail?
- Does each trigger phrase represent a distinct branch?
- Is the invocation mode correct for the cost of accidental activation?
- Does a caller or router need updating when this skill changes?

### Information hierarchy

- Can the agent see the active process without reading every reference?
- Is all-branch material inline and branch-only material conditional?
- Does every pointer say when and why to read its target?
- Does each meaning have one authoritative home?

### Control flow

- Are shared preconditions validated before expensive or parallel work?
- Is source precedence fixed where alternatives exist?
- Does each consequential step have a checkable finish line?
- Is the evidence demand exhaustive enough for the risk?
- Are independent judgment axes protected from interference?

### Language

- Does every sentence change behavior or supply non-obvious knowledge?
- Can a strong existing term replace repeated prose?
- Are vague qualities replaced by evidence or gates?
- Are hard prohibitions paired with the safe target behavior?
- Has each consequential omission been chosen deliberately rather than delegated accidentally?

### Verification

- Do local links resolve and scripts run?
- Does the skill trigger on every intended branch and reject near misses?
- Does a missing-input run stop at the intended gate?
- Can a fresh agent succeed from raw artifacts without being told the answer?

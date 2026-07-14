# Real-World Evaluation

[简体中文](./REAL_WORLD_EVALUATION.zh.md)

Three independently developed, public skill repositories were used as design studies while Skill
Creator Pro was built:

1. [`Conradgui/immersive-motion-ui-skill`](https://github.com/Conradgui/immersive-motion-ui-skill)
2. [`Conradgui/project-verifier-skill`](https://github.com/Conradgui/project-verifier-skill)
3. [`Conradgui/Academic-Paper-Review-Skill`](https://github.com/Conradgui/Academic-Paper-Review-Skill),
   containing `paper-review` and `latex-paper-review`

The source repositories remained unmodified. They served two purposes: expose architecture and
quality-control patterns that only became visible through iteration, and calibrate the Creator Pro
tooling against realistic artifacts. This research use does not make Creator Pro a general
existing-skill reviewer; that responsibility belongs to the planned Skill Review.

The author confirms that these projects were not designed with every mechanism upfront. Their
strongest structures emerged through repeated implementation, failure, review, and hardening. The
primary analysis therefore asks **what invariant did iteration make explicit?** Platform findings
remain secondary unless they change the skill's claimed behavior.

## Summary

| Skill system | Architecture made explicit through iteration | Quality-control invariant | Creation lesson adopted by Creator Pro |
|---|---|---|---|
| `immersive-motion-ui` | Capability graph, Core/optional-Library layers, audit/redesign modes | Every capability declares fallback and verifier ownership; evidence uses exact outcome tokens | Offer machine-readable capability contracts only when modular routing outgrows prose |
| `project-verifier` | Four-stage control plane, authorization envelope, separate state dimensions | Preflight has no live side effects; approval binds source revision and material limits; claims depend on evidence scope | Model progress, outcome, execution scope, and claim eligibility separately in high-risk skills |
| `paper-review` and `latex-paper-review` | Mode router, scientific/textual axes, evaluator/executor split, format adapters | Editing protects an immutable ledger; delta review preserves IDs; blind evaluation tests transfer | Separate review from mutation, protect invariants, and preserve traceability when rechecking |

Structural checks and platform findings were still recorded, but they do not outrank the architecture
that made the skills reliable.

## Calibration fixes made to Skill Creator Pro

The real repositories first revealed three defects in the evaluator itself.

### YAML block scalars

The original subset parser did not accept `>-` and `|-`, causing a valid Project Verifier
description to be misread. The parser now supports YAML chomping markers for the supported block
scalar subset.

### Aggregated negative-language lint

The first lint implementation emitted one warning per line. Safety-heavy skills could produce
dozens of nearly identical findings that hid broken links or metadata errors. The current lint emits
one aggregated finding with representative lines.

### Multilingual context pointers

The first context-pointer heuristic recognized only English terms such as `for`, `when`, `read`,
and `see`. It now recognizes Chinese conditions such as `详见` and `用于`, plus numbered workflow
links.

These corrections matter: a quality tool must distinguish unfamiliar but valid design from an
actual defect.

## Immersive Motion UI

### Architecture that emerged

- `capability-manifest.json` makes module status, triggers, references, dependencies, fallback, and
  verifier contracts machine-checkable.
- Core and optional Library behavior are separated: Library expands breadth but is not an implicit
  hard dependency for normal capability.
- `PASS`, `PASS WITH FINDINGS`, `FAIL`, and `NOT EXECUTED` distinguish execution evidence from a
  verbal completion claim.
- `audit` is read-only; `redesign` protects current content before surgical modification.

### Evidence executed

- Capability manifest validator: pass for all 14 capability records.
- Data-UI suite: 15/15 pass.
- UI audit fixture: `PASS_WITH_FINDINGS` with one P2 pure-black/white finding.
- Library query: returned `LIBRARY_NOT_FOUND` and correctly degraded to Core-only behavior.

### Secondary portability finding

Sixteen Node files used:

```js
new URL(..., import.meta.url).pathname
```

On Windows this can produce a `/C:/...` path that later resolves to a duplicated drive prefix. The
portable form is:

```js
import { fileURLToPath } from "node:url";
const here = fileURLToPath(import.meta.url);
```

Local paths should then be derived with `path.dirname` and `path.resolve`. Skill Creator Pro now
reports this pattern precisely when it appears inside a skill.

## Project Verifier

### Architecture that emerged

- A roughly 30-line `SKILL.md` holds the stable contract while four workflow files carry staged
  detail—a strong progressive-disclosure design.
- `phase_status`, `result_outcome`, `execution_scope`, and `claim_eligibility` are independent, so a
  completed phase cannot be misreported as a positive result.
- Profile, authorization envelope, receipt, source revision, and limits are bound together; material
  changes make authorization stale.
- Preflight validates the plan and boundaries without running models, APIs, scanners, or targets.

### Evidence and platform boundary

- Skill Creator Pro structural validation: pass.
- Quality lint: one aggregated Chinese hard-prohibition review signal; no broken-link, weak-pointer,
  or structural warning.
- Static core contracts: 10/10 pass.
- Broad suite: 27 of 105 tests ran successfully in the Windows environment; 73 failures and 5 errors
  were dominated by missing `bash` and a `python3` Microsoft Store alias that did not point at the
  installed interpreter.

This did not demonstrate a failure of the four-stage logic. It demonstrated that the maintenance
test harness was POSIX-first. The project should either declare Bash plus `python3` as its supported
maintainer runtime or call Python through `sys.executable` and provide a Windows-capable adapter.

## Academic Paper Review

### Architecture that emerged

- Scientific Review and Text Quality Review are distinct tracks; polishing cannot overwrite
  scientific judgment.
- The mode router separates Default Review, Delta Review, Reference Audit, and Authorial Polishing
  instead of letting the default mode silently expand authority.
- Authorial Polishing protects claims, data, equations, citations, symbols, and labels through an
  immutable content ledger.
- Delta Review preserves finding IDs and exact status tokens, making historical review traceable.
- DOCX review is limited to extractable content, and external retrieval is opt-in.

### Evidence executed

- `paper-review` static skill contracts: 28/28 pass.
- Proofing scanner under explicit UTF-8 mode: 10/10 pass.
- Broad suite: 92 of 95 tests pass; the remaining three fail at the Windows permission boundary for
  creating authentication symlinks in isolated Codex and blind-judge homes.

### Defects and recommendations

1. `paper-review/agents/openai.yaml` had a 65-character `short_description`; Codex accepts 25–64.
   A valid replacement is `Evidence-led manuscript review and protected polishing`.
2. The Chinese proofing subprocess used the Windows default code page. Explicit UTF-8 mode made all
   ten tests pass; subprocess boundaries should specify UTF-8.
3. Authentication symlinks require Windows Developer Mode or elevated privilege. The suite should
   skip with a precise reason or use a separately evaluated, permission-limited adapter rather than
   copying credentials by default.
4. The 337-line `paper-review/SKILL.md` is not a structural error. Real invocation traces should
   determine which sections are all-branch requirements before any disclosure refactor.

## General improvements fed back into Skill Creator Pro

1. Large modular skills may use a capability manifest for status, triggers, references,
   dependencies, fallback, and verification.
2. High-risk workflows should separate progress, outcome, scope, and claim eligibility and bind
   authorization to source revision and material parameters.
3. Skills that both review and edit should use distinct modes, establish an immutable ledger before
   mutation, and verify invariants afterward.
4. Stable IDs and exact status tokens matter when later processes refer to earlier findings.
5. Platform support is part of the behavior contract: use `fileURLToPath`, `sys.executable`, explicit
   UTF-8, and tested or declared symlink/Bash assumptions.
6. Quality lint must aggregate repetitive signals so actionable defects remain visible.

## Evolution lessons reserved for Skill Review

The field studies also define what the future Skill Review must do differently from Creator Pro:

1. Read changelogs, project records, manifests, test history, and archived designs before judging a
   mature snapshot.
2. Treat a control plane, ledger, stable token, or adapter as a possible learned safeguard, then find
   the failure or requirement that made it necessary.
3. Distinguish that invariant from sediment: duplicate guidance, superseded modes, stale adapters,
   and tests that no longer enforce the current contract.
4. Name architecture that exists implicitly instead of claiming it was planned from the start.
5. Rank findings by behavior and quality impact: contract, ownership, state, gates, evidence, and
   traceability before incidental platform mechanics.
6. Keep review read-only until the user authorizes an improvement patch, then regress against the
   historical failure that justified the change.

Creator Pro uses these studies to create better new skills. Skill Review will use their evolution to
understand and improve existing ones.

## Release-engineering case study: Skill Creator Pro

Creator Pro's own publication became the first complete release-engineering fixture:

- the derivative was renamed from `skill-creator` to `skill-creator-pro` so the bundled OpenAI skill
  could be restored and both identities could coexist;
- runtime files were isolated under `skills/skill-creator-pro`, while README, translations, tests,
  evaluation evidence, changelog, and contribution policy stayed outside the installable artifact;
- Apache-2.0 was preserved, source revisions were pinned, modified files were marked, and a `NOTICE`
  separated code derivation from methodological inspiration;
- English remained the runtime source of truth and Chinese documentation mirrored the human-facing
  structure;
- Windows and Linux CI ran structural validation, strict lint, regression tests, script compilation,
  and scaffold smoke tests;
- both the Codex installer and `npx skills` discovered the public remote as exactly one skill;
- source, global installation, and installer-local copies were compared by hash;
- a fenced-code false positive found during coexistence testing became a regression test before the
  release was considered current.

The canonical runtime procedure is
[Skill Release Engineering](../skills/skill-creator-pro/references/release-engineering.md).

## Evidence limits

- No test requiring real accounts, paid calls, or external production services was run.
- Several Motion UI root scripts could not start because of the same Windows file-URL issue; core
  behavior was exercised through independent validators and fixtures that could run.
- Project Verifier broad-suite results are platform-adaptation evidence, not a Linux/macOS logic
  regression result.
- The three Academic errors are precisely at a Windows symlink-privilege boundary and were not
  relabeled as skill-logic failures.

Structural validation, repository tests, and behavior evidence are reported separately throughout.

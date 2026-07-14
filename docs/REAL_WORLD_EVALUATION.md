# Real-World Evaluation

[简体中文](./REAL_WORLD_EVALUATION.zh.md)

Skill Creator Pro was used as an audit and validation tool against three independently developed,
public skill repositories:

1. [`Conradgui/immersive-motion-ui-skill`](https://github.com/Conradgui/immersive-motion-ui-skill)
2. [`Conradgui/project-verifier-skill`](https://github.com/Conradgui/project-verifier-skill)
3. [`Conradgui/Academic-Paper-Review-Skill`](https://github.com/Conradgui/Academic-Paper-Review-Skill),
   containing `paper-review` and `latex-paper-review`

The source repositories remained unmodified. They served two purposes: evaluate the skills and
calibrate the evaluator. When a valid skill exposed a false positive, Skill Creator Pro was fixed
before the result was recorded.

## Summary

| Skill | Structural validation | Quality signal | Repository tests | Main conclusion |
|---|---|---|---|---|
| `immersive-motion-ui` | Pass | Aggregated review of 27 hard prohibitions; one Node path portability risk | Capability manifest pass; data-ui 15/15 pass; Library fallback pass | Modular routing and fallback were strong; Windows file-URL conversion was a real defect |
| `project-verifier` | Pass | One aggregated Chinese hard-prohibition signal | 10/10 static core contracts pass; broad suite blocked by runtime assumptions | State dimensions and authorization were mature; platform support needed an explicit contract |
| `paper-review` | One failure | Aggregated review of 34 hard prohibitions; 337-line main file | 28/28 static contracts pass; proofing 10/10 under UTF-8 | One Codex UI string exceeded its limit by one character; mode and invariant design were strong |
| `latex-paper-review` | Pass | Aggregated review of 12 hard prohibitions | Covered by the same academic suite | Specialized triggering and technical-review boundaries were clear |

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

### Strong design observed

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

### Defect found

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

### Strong design observed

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

### Strong design observed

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

## Evidence limits

- No test requiring real accounts, paid calls, or external production services was run.
- Several Motion UI root scripts could not start because of the same Windows file-URL issue; core
  behavior was exercised through independent validators and fixtures that could run.
- Project Verifier broad-suite results are platform-adaptation evidence, not a Linux/macOS logic
  regression result.
- The three Academic errors are precisely at a Windows symlink-privilege boundary and were not
  relabeled as skill-logic failures.

Structural validation, repository tests, and behavior evidence are reported separately throughout.

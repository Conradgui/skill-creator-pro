<!-- Added by Skill Creator Pro in 2026; see the repository NOTICE. -->

# Skill Release Engineering

Use this reference only when the user asks to package, share, install, or publish a skill. The
runtime skill folder remains the behavioral source of truth; the repository makes that behavior
discoverable, attributable, testable, and installable.

## Contents

1. [Release contract](#release-contract)
2. [Identity and coexistence](#identity-and-coexistence)
3. [Repository boundary](#repository-boundary)
4. [Documentation contract](#documentation-contract)
5. [Licensing and attribution](#licensing-and-attribution)
6. [Release gates](#release-gates)
7. [Remote publication](#remote-publication)
8. [Post-publication verification](#post-publication-verification)

## Release contract

Before changing repository state, capture:

- **Artifact**: the exact skill directory users will install.
- **Identity**: skill name, folder name, display name, default prompt, repository name, and any
  upstream skill it must coexist with.
- **Audience and harness**: the supported agent platforms and translated platform metadata.
- **Distribution paths**: documented installers, manual copy target, and plugin form if one exists.
- **Release evidence**: structural validation, quality judgment, script tests, forward tests, CI,
  fresh-clone validation, and remote installation.
- **External mutations**: repository creation, visibility, push, topics, tag, release, marketplace,
  or system installation that require user authority.

Keep creation, publication, and installation state distinct. A local commit is not a remote release;
a pushed repository is not an installable artifact; an installed copy is not current merely because
the source changed.

## Identity and coexistence

Use lowercase hyphen-case for the skill and repository unless the hosting platform requires another
form. Update every identity surface together:

- `SKILL.md` frontmatter name;
- folder name;
- `agents/openai.yaml` display name and `$skill-name` prompt;
- repository name and README install paths;
- manifests, routers, callers, docs, lockfiles, and examples.

When a derivative would collide with a bundled or system skill, rename the derivative and preserve
the upstream installation. Back up the current state, verify exact paths and hashes, restore the
upstream copy, then install the derivative in the user skill directory. Report both final identities.

Choose descriptive independence over names that imply an official paid or endorsed edition. If the
user chooses a suffix such as `pro`, state what it means and explicitly disclaim official status.

## Repository boundary

Keep the distributable clean:

```text
repository/
├── README.md
├── README.zh.md              # optional human translation
├── LICENSE
├── NOTICE                    # when attribution or derivative notices apply
├── CHANGELOG.md
├── CONTRIBUTING.md
├── docs/                     # human evidence and project history
├── tests/                    # release and validator tests
└── skills/
    └── skill-name/           # exact installable runtime artifact
        ├── SKILL.md
        ├── agents/openai.yaml
        ├── scripts/
        ├── references/
        └── assets/
```

The runtime directory contains only files the agent needs while executing the skill. Keep README,
release history, evaluation reports, contribution policy, source clones, backups, caches, generated
local installs, and test workbenches outside it or excluded from publication.

Use one source language for runtime semantics. Translations mirror human documentation and do not
introduce independent rules. Link language variants in both directions and update them in the same
change.

## Documentation contract

A public README should let a new user answer, in order:

1. What is the project?
2. Why does it exist, and what observed problem does it solve?
3. What sources or ideas informed it, with attribution and interpretation boundaries?
4. What behavior changed from the baseline?
5. What evidence supports those claims?
6. How is it installed and invoked?
7. What is inside the repository?
8. What platforms and harnesses are supported?
9. Who maintains it, what is its license, and what is not officially endorsed?

Lead with the outcome and a compact principle map. Put full evidence and long case studies in linked
documents. Keep marketing claims narrower than the evidence. Report architecture, behavior, and
quality-control findings before incidental platform findings unless portability is the release's
primary question.

## Licensing and attribution

Inspect the upstream license before choosing the repository license. Preserve required copyright,
patent, trademark, and attribution notices. For an Apache-2.0 derivative:

- include the Apache license;
- mark modified files prominently;
- retain applicable upstream notices;
- add a readable `NOTICE` when attribution requires it;
- state that names such as `pro` do not imply upstream endorsement.

Credit methodological inspiration separately from code derivation. A linked study or public source
does not make its author a maintainer or endorser. Pin source revisions where claims or derivative
boundaries depend on a particular snapshot.

## Release gates

Run gates in this order:

1. **Identity gate**: all name, folder, prompt, manifest, router, and README surfaces agree.
2. **Cleanliness gate**: caches, credentials, backups, source clones, local installs, and unrelated
   work are absent or ignored.
3. **Structure gate**: the skill validator passes and local links resolve outside fenced examples.
4. **Mechanics gate**: every bundled script compiles and representative commands run on safe fixtures.
5. **Behavior gate**: risk-scaled forward tests cover triggers, near misses, branches, blocked states,
   and historical regressions.
6. **Documentation gate**: English source and human translations match in structure and claims.
7. **License gate**: license, notices, file modification marks, and independence statements are present.
8. **CI gate**: supported operating systems execute the same release checks from a clean checkout.

Record failures as evidence. Fix evaluator false positives before changing a valid skill to satisfy
them. Keep platform limitations separate from architecture or behavior failures.

## Remote publication

Create or mutate a remote only with user authority. After local gates pass:

- commit the smallest complete release;
- create the repository with intended visibility;
- push the canonical branch;
- set an accurate, optionally bilingual description and relevant topics;
- wait for remote CI and inspect job-level results;
- create a tag or release only when the project has a versioning policy and the user wants that
  external state.

Do not describe a release as complete while CI, authentication, remote state, or a documented
installer is still pending.

## Post-publication verification

Verify the public artifact rather than trusting the local worktree:

1. Clone the public repository into a clean location.
2. Compare the remote commit with the intended local commit.
3. Run structural validation, quality lint, script tests, and local-link checks from the fresh clone.
4. Run every documented installer against the remote URL.
5. Confirm the installer discovers only intended skills.
6. Compare source and installed hashes or an equivalent content identity.
7. Start a new agent turn when discovery is session-bound.
8. Confirm the upstream and renamed derivative coexist when that was part of the contract.

If installation creates local lockfiles or copied skill directories inside the repository, ignore
or remove those generated artifacts without adding them to the release.

**Release complete when:** local source, remote source, documented identity, CI evidence, and installed
artifact all describe the same tested skill.

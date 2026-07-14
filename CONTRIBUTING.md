# Contributing

Contributions are welcome when they improve predictable behavior, validation evidence, portability,
or source accuracy.

## Runtime language

English is the single source of truth for runtime instructions, scripts, references, and metadata.
Do not add translated runtime files. Human-facing Chinese documentation mirrors the English project
documentation and must not introduce new rules.

## Change discipline

For a behavior change:

1. Name the trigger branch or failure mode being changed.
2. Preserve unrelated behavior and OpenAI attribution notices.
3. Add or update a structural or forward-test case where the change is testable.
4. Run both validators and all modified scripts.
5. Update English documentation first, then its Chinese mirror.

## Required checks

```bash
python skills/skill-creator-pro/scripts/quick_validate.py skills/skill-creator-pro
python skills/skill-creator-pro/scripts/quality_lint.py skills/skill-creator-pro --strict
python -m compileall -q skills/skill-creator-pro/scripts
```

Review `NOTICE` whenever source attribution or derived files change.

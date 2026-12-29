# Professional Agent Skills

Professional Agent Skills (PAS) packages repeatable engineering and research workflows as independently installable Agent Skills.

Contributions follow the [authoring guide](docs/skill-authoring.md) and the [contribution process](CONTRIBUTING.md). See [security](SECURITY.md) for reporting and the [MIT License](LICENSE) for reuse terms.


## Software engineering

- [Systematic debugging](skills/systematic-debugging/SKILL.md)
- [Architecture review](skills/architecture-review/SKILL.md)
- [Codebase onboarding](skills/codebase-onboarding/SKILL.md)
- [Safe Git workflow](skills/git-safe-workflow/SKILL.md)
- [Cross-platform shell](skills/cross-platform-shell/SKILL.md)
- [Safe database migration](skills/safe-database-migration/SKILL.md)


## Knowledge and research

- [Knowledge ingestion](skills/knowledge-ingestion/SKILL.md)
- [Knowledge maintenance](skills/knowledge-maintenance/SKILL.md)
- [Context handoff](skills/context-handoff/SKILL.md)
- [Source verification](skills/source-verification/SKILL.md)
- [Reproducible experiments](skills/reproducible-experiment/SKILL.md)
- [Dataset validation](skills/dataset-validation/SKILL.md)

## Validation

Run from the repository root:

    python -m pip install -r requirements-dev.txt
    python tools/validate.py
    python -B -m unittest discover -s tests -v

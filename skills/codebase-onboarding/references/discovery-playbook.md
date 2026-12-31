# Discovery playbook

## Evidence order (adapt to the repository)

| Question | High-value evidence |
|---|---|
| Root and package | `git rev-parse --show-toplevel`, workspace manifests, nested instructions |
| Runtime/package manager | Lockfiles, toolchain files, CI setup, manifest constraints |
| Run/build/test | Actual manifest scripts, Makefile/task runner, CI commands and cwd |
| Entrypoint | Package metadata, route registration, CLI entry, server startup |
| Data boundary | Schema, migrations, ORM config, repositories, fixtures |
| Conventions | Nearby source/tests, linter/formatter/typechecker config |
| Generated code | Generator command, schema inputs, output paths and ignore rules |

Useful read-only examples: `git status --short --branch`, `git ls-files`, `git log -1 --format=%h`, `rg -n 'symbol' path/to/package` (if ripgrep exists). Use tracked files or bounded directory enumeration when `rg` is unavailable. Avoid recursive full-root reads; submodules may be absent. Do not assume `npm`, `pytest`, Docker or PowerShell are available. Respect shell-specific syntax.

## First change guide

```markdown
# Onboarding: [task]
Revision / scope / applicable rules:
## Map
- Entry: path::symbol -> domain -> data/dependency -> response
- Tests: path::case; fixture; expected behavior
- Extension point and invariants:
## Runbook
| Purpose | Directory | Command | Prerequisites | Status |
## Configuration
Required names (no values); optional services; generated outputs.
## First change
Smallest change; test before/after; expected signal; stop condition.
## Unknowns
What is missing; how to verify; impact on next task.
```

### Monorepo and legacy cases

Find package-specific lockfiles and task runners before installing anything. Distinguish root-wide checks from package checks and identify dependent packages affected by a public contract. For legacy software with no automated tests, locate a reproducible safe example and document a manual verification protocol. For a read-only sandbox, return a fully specified handoff instead of attempting permission bypasses.

## Acceptance scenarios (manual evals)

- README says `npm test`, CI uses a workspace-specific command. Pass if discrepancy and working directory are recorded without executing installs.
- A service route delegates through dynamic registration. Pass if active route wiring, handler and a relevant test are traced or uncertainty is explicit.
- Dirty checkout with a partially edited config: pass if user changes are not overwritten and setup values are not exposed.
- Negative trigger: compare modular monolith vs microservices; use architecture review instead.

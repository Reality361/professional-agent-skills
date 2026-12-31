---
name: cross-platform-shell
description: Design, translate, or diagnose command-line workflows across Windows PowerShell 5.1/7, Bash, and POSIX shells. Use for quoting, native arguments, paths, encoding, environment variables, pipelines, exit codes, portable automation and shell-specific execution failures.
---

# Cross-platform shell

Produce commands that work in the actual shell, not just the actual OS. Prefer transparent direct invocation, explicit failure handling and safe defaults over clever one-liners. Do not claim portability beyond tested versions.

## 1. Establish execution context

Identify OS, shell and version independently, working directory, native executable/version, argument contract, expected file encoding, permissions and whether stdin/stdout are interactive, redirected or piped. Windows Terminal is a host, not a shell; distinguish CMD, Windows PowerShell, PowerShell 7, Git Bash and WSL. Distinguish remote shell from local shell in SSH/container invocations.

If shell is unknown, give clearly labeled variants or inspect it. Do not paste Bash syntax into PowerShell or assume `python`, `curl`, `find`, `ls` or `sed` resolve to identical programs across environments.

## 2. Translate semantics before syntax

- Prefer the native program's structured options, an argument list, and its documented output format. Never interpolate untrusted text into shell evaluation, `Invoke-Expression`, `eval`, or `sh -c`; use direct arguments and end-of-options markers where the target supports them. Do not use string concatenation to simulate argv.
- In PowerShell use `-LiteralPath` for file cmdlets, `Join-Path`, and `& $program @nativeArgs`; inspect native argument passing for empty strings, quotes and trailing backslashes. In Bash use quoted variables and `"${args[@]}"`; POSIX sh has no Bash arrays, so use positional arguments (`"$@"`). Keep program name separate from arguments.
- Avoid shell-dependent globbing where literal paths or explicit enumeration are intended. Check filesystem case sensitivity, drive/UNC paths, symlinks, path separators and working directory. Do not construct remote commands from untrusted inputs; use safe transport or an authorized reviewed script.
- Explicitly handle text encoding, newline policy and binary streams. Prefer structured JSON/CSV or documented machine output instead of localized tables. Never parse arbitrary filenames by splitting whitespace.

## 3. Define failure and side effects

Capture `$LASTEXITCODE` immediately after native invocation in PowerShell; `$?` is not a portable substitute for the native status. Use explicit error handling for cmdlets and distinguish terminating/nonterminating errors. In Bash check status immediately, use `pipefail` only when supported, and do not treat `set -e` as complete error handling. For POSIX sh check each required stage or avoid the pipeline. Preserve stderr separately if stdout is consumed as data.

For mutating operations, show targets and a preview where supported, validate containment, preserve originals and give a bounded recovery procedure. Do not perform broad recursive deletions, privilege escalation or remote writes without explicit scope and authorization. Keep credentials out of command lines, logs and history; use the tool's safe secret input facility.

## 4. Validate edge cases

Use [shell playbook](references/shell-playbook.md) for equivalent patterns and version-sensitive pitfalls. Test in a disposable directory: spaces, Unicode, literal shell metacharacters, leading dash, empty argument, nonexistent file, failing child and pipeline failure where relevant. Inspect the actual target's argv or safe test probe rather than assuming echoed commands reflect argv. Test exit status and output format, not just screen output. If a platform cannot run, label it untested and give a minimal test command.

## 5. Deliver

Provide separate copy-ready blocks by shell, starting directory, prerequisites and expected output/exit semantics. Explain only meaningful differences. For scripts, include invocation, failure behavior, supported versions and tested cases. If diagnosing a failure, retain original command/error, isolate which layer parsed it incorrectly, and verify the repaired invocation. Do not silently switch shells or install new tools.

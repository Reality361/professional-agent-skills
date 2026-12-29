---
name: cross-platform-shell
description: Write or repair command workflows that must work across PowerShell and POSIX shells, including quoting, paths, encoding, and exit status. Use for command portability and shell-specific execution failures.
---
# Cross-platform shell

1. Identify the shell and version separately from the OS. Record starting directory, external tool versions, expected encoding, and whether output feeds another process. PowerShell 5.1 and PowerShell 7 can differ in native argument handling and text encoding.
2. Prefer direct program invocation with arguments passed as arguments. For shell-specific commands, provide separate examples with the expected working directory. Keep untrusted values out of command strings and evaluation functions. In PowerShell use `-LiteralPath` for literal file names and `& $program @args` for native invocation. In Bash quote array expansion as `"${args[@]}"`. Verify the target program sees the intended arguments when empty strings, quotes, leading dashes, or trailing separators matter.
3. For native PowerShell commands, capture `$LASTEXITCODE` immediately. For POSIX pipelines, use the supported shell's status behavior or check stages separately. Preserve stderr as diagnostics. Keep paths and output parsing independent of locale when a structured format exists. Set encoding explicitly at file boundaries.
4. Test the actual entry point with space and Unicode paths, shell metacharacters as literal data, and a failing tool. Use a disposable directory for mutation tests. Record which shell versions actually ran. Provide a safe preview and clear recovery for operations that modify user files.

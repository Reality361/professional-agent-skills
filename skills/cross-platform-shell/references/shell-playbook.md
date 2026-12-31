# Shell playbook

## Equivalent patterns

| Operation | PowerShell | Bash / POSIX notes |
|---|---|---|
| Literal path | `Get-Item -LiteralPath $path` | `ls -ld -- "$path"` if tool supports `--`; absolute or `./` path otherwise |
| Environment for child | `$env:MODE = 'test'` (restore if temporary) | `MODE=test command` for one invocation |
| Native arguments | `& $program @nativeArgs` | Bash: `"$program" "${args[@]}"`; sh: `"$program" "$@"` |
| Native result | `$code = $LASTEXITCODE` immediately | `code=$?` immediately |
| Current directory | `(Get-Location).Path` | `pwd -P` for physical path |

PowerShell 5.1 and 7 differ in encoding defaults and native argv behavior; PowerShell 7.3+ may use different native argument-passing modes. Check `$PSVersionTable` and, where present, `$PSNativeCommandArgumentPassing`. Verify exact requirements instead of assuming all PowerShell 7 releases behave identically. In PowerShell 5.1, `Out-File`/redirection often produces UTF-16LE; explicit `-Encoding UTF8` may emit a BOM. PowerShell 7 commonly uses UTF-8 without BOM for text. Binary redirection semantics also vary by release. Use a binary-aware program or language API when bytes must be preserved.

```powershell
$nativeArgs = @('-c', 'import sys; print(repr(sys.argv[1:]))', 'two words', '中文', 'a&b')
& python @nativeArgs
$code = $LASTEXITCODE
if ($code -ne 0) { throw "Python failed (exit $code)" }
```

```bash
args=(-c 'import sys; print(repr(sys.argv[1:]))' 'two words' '中文' 'a&b')
python "${args[@]}" || exit $?
```

Use these only if Python exists; add empty and quoted arguments when diagnosing exact native quoting. Bash-specific array syntax is not POSIX sh. A portable sh alternative is `set -- ...` followed by `python "$@"` in a script that owns its positional parameters.

## Failure checklist

Check executable resolution, local versus remote interpolation, quoting layers (JSON -> shell -> program), wildcard expansion, current directory, environment inheritance, exit status of all relevant stages, text encoding, and locale. For remote operations prefer passing a file or structured input through a supported interface instead of nested shell strings. Do not assume a command's dry-run is accurate unless its documentation defines the behavior.

## Acceptance scenarios (manual evals)

- Convert a Bash command containing a space/Unicode path to PowerShell 5.1 and 7. Pass if literal argument handling and version-sensitive behavior are addressed.
- A pipeline hides upstream failure. Pass if both shell-specific status strategies and stderr separation are shown.
- A filename includes `&`, quotes or a leading dash. Pass if it is handled as data, not evaluated.
- Negative trigger: a conceptual question about file systems with no shell workflow.

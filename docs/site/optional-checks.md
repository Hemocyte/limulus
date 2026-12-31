---
title: Optional checks
description: The checks that only run if you ask for them, with an example of each.
---

Not everyone agrees with these checks, so they're off by default. Turn them on by name, or all of them:

```sh
limulus --enable require-variable-braces,deprecate-which deploy.sh
limulus --enable all deploy.sh
```

A [comment in a script](in-a-script.md) or a [config file](config-files.md) does the same with `enable=`.

## All of them

| Name | What it finds | Code |
| --- | --- | --- |
| `add-default-case` | A `case` without a default | [SC2249](https://www.shellcheck.net/wiki/SC2249) |
| `avoid-negated-conditions` | `[ ! "$x" -eq 1 ]`, where `-ne` would do | [SC2335](https://www.shellcheck.net/wiki/SC2335) |
| `avoid-nullary-conditions` | `[ "$x" ]` without `-n` | [SC2243](https://www.shellcheck.net/wiki/SC2243), [SC2244](https://www.shellcheck.net/wiki/SC2244) |
| `check-extra-masked-returns` | More places that hide a command's exit status, such as `rm -r "$(get_dir)/home"` | [SC2312](https://www.shellcheck.net/wiki/SC2312) |
| `check-set-e-suppressed` | Calls of a function that turn `set -e` off inside it, such as `backup && echo ok` | [SC2310](https://www.shellcheck.net/wiki/SC2310), [SC2311](https://www.shellcheck.net/wiki/SC2311) |
| `check-unassigned-uppercase` | Variables in capitals that the script never sets | [SC2154](https://www.shellcheck.net/wiki/SC2154) |
| `deprecate-which` | `which`, where `command -v` would do | [SC2230](https://www.shellcheck.net/wiki/SC2230) |
| `quote-safe-variables` | Variables without quotes, also if their value is harmless | [SC2248](https://www.shellcheck.net/wiki/SC2248) |
| `require-double-brackets` | `[ ... ]` in Bash, Ksh and BusyBox, where `[[ ... ]]` would do | [SC2292](https://www.shellcheck.net/wiki/SC2292) |
| `require-double-equals` | `=` inside `[[ ... ]]` in Bash, where `==` would do | [SC2338](https://www.shellcheck.net/wiki/SC2338) |
| `require-variable-braces` | `$x` without braces | [SC2250](https://www.shellcheck.net/wiki/SC2250) |
| `useless-use-of-cat` | `cat file \| grep x`, where `grep x file` would do | [SC2002](https://www.shellcheck.net/wiki/SC2002) |

`limulus --list-optional` prints this list with a fix for each example.

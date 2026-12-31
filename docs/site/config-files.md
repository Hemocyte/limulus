---
title: Config files
description: Settings for a project in .shellcheckrc or .editorconfig, and where Limulus looks for them.
---

A `.shellcheckrc` has the settings for all scripts below it. If your project already has an `.editorconfig`, they
can also go there.

## .shellcheckrc

```sh title=".shellcheckrc"
# Files that the scripts include are next to them.
external-sources=true
source-path=SCRIPTDIR

# Our scripts are for dash.
shell=dash

disable=SC2059,SC2034
enable=check-extra-masked-returns
```

It has the same settings as [comments in a script](in-a-script.md), one or more on a line, except for `source`.
`external-sources=true` only works in a config file.

Limulus uses the file that `--rcfile` names, or the first of these that exists:

1. `.shellcheckrc` or `shellcheckrc` in the directory of the script, and then in each one above
2. `~/.shellcheckrc`
3. `shellcheckrc` in `$XDG_CONFIG_HOME`, or else in `~/.config`

So the one that's nearest to the script counts, and the ones above it don't.

## .editorconfig

Each setting has `shellcheck.` before its name. It goes in a section, whose pattern says which scripts it's for:

```ini title=".editorconfig"
[*.sh]
shellcheck.shell = dash
shellcheck.disable = SC2059,SC2034
```

Put all codes on one line, because only the last `shellcheck.disable` for a script counts in a file. A value can't
have a comment after it.

As usual for `.editorconfig`, Limulus reads the ones in all directories above the script, up to the first with
`root = true`. It also reads `editorconfig.ini` in `$XDG_CONFIG_HOME`, or else in `~/.config`.

## Mistakes in them

A mistake is a finding, whose place is in the config file:

| Code | What's wrong |
| --- | --- |
| SC1107 | There's no such setting. Limulus ignores it, and uses the others |
| SC1134 | A setting has a value that's wrong. Limulus uses nothing from that file |

## What wins

Codes and optional checks from the command line, the config files and the script are added together. When they
name different shells, this is [the order](use.md#name-the-shell). A `.shellcheckrc` wins over an `.editorconfig`,
and a nearer `.editorconfig` over one above.

`--norc` skips all of these files, also the one that `--rcfile` names.

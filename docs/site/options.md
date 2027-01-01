---
title: Options
description: Every option of the command line.
---

```text
limulus [options] [script...]
```

`limulus --help` prints a shorter version of this page. A long option takes its value after a space or a `=`, except
for `--color`, which needs the `=`. A short option takes it after a space or directly, as in `-fgcc`, except for `-C`,
which needs it directly, as in `-Calways`.

`limulus update` gets the newest version, and `limulus update --check` only says whether there is one.
[Install](install.mdx#update-it) has more about it.

## Scripts

| Option | What it does |
| --- | --- |
| `--files-from FILE` | Reads the names of scripts from a file, one on each line, or from standard input with `-`. It skips empty lines and those that start with `#` |
| `-s`, `--shell SHELL` | [Names the shell](use.md#name-the-shell), which is `sh`, `bash`, `dash`, `ksh` or `busybox` |

## Findings

| Option | What it does |
| --- | --- |
| `-e`, `--exclude CODES` | Leaves out these codes, such as `SC2086,SC2164` |
| `-i`, `--include CODES` | Only gives these codes. `--exclude` does nothing then |
| `-S`, `--severity SEVERITY` | Only gives findings that are at least this severe. It's `error`, `warning`, `info` or `style`, and `style` by default |
| `-o`, `--enable NAMES` | Runs these [optional checks](optional-checks.md), or `all` |
| `--extended-analysis MODE` | `false` turns data flow analysis off, which some findings need. `local` doesn't follow it into sourced files. It's `true` by default |

## Sourced files

| Option | What it does |
| --- | --- |
| `-x`, `--external-sources` | Reads the [files that a script includes](sourced-files.md), also if they aren't on the command line |
| `-P`, `--source-path PATHS` | Also looks for them here. `SCRIPTDIR` stands for the directory of the script. Put `:` between several |
| `-a`, `--check-sourced` | Also gives the findings in them |

## Config files

| Option | What it does |
| --- | --- |
| `--rcfile FILE` | Uses this file instead of looking for a [`.shellcheckrc`](config-files.md) |
| `--norc` | Uses no `.shellcheckrc` and no `.editorconfig` |

## Output

| Option | What it does |
| --- | --- |
| `-f`, `--format FORMAT` | Picks the [format](formats.md), which is `tty` by default |
| `-C`, `--color[=WHEN]` | Uses colors `always`, `never`, or with `auto` only in a terminal. `auto` is the default, and `--color` alone means `always` |
| `-W`, `--wiki-link-count NUMBER` | Shows this many links to the wiki in the format `tty`. It's 3 by default |

## Help

| Option | What it does |
| --- | --- |
| `--help` | Prints all options |
| `--list-optional` | Prints the [optional checks](optional-checks.md) with examples |
| `-V`, `--version` | Prints the version |

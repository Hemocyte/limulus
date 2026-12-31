---
title: Sourced files
description: How to let Limulus read the files that a script includes with source or a dot.
---

A script can include another one with `source` or `.`, and use its functions and variables. Limulus only reads
such a file if it's also on the command line, or if you allow it.

```sh title="scripts/deploy.sh"
#!/bin/sh
. ./settings.sh
cd "$target" || exit
```

Otherwise you get SC1091, and SC2154 for variables that seem to have no value:

```console
$ limulus -f gcc scripts/deploy.sh
scripts/deploy.sh:2:3: note: Not following: ./settings.sh was not specified as input (see shellcheck -x). [SC1091]
scripts/deploy.sh:3:5: warning: target is referenced but not assigned. [SC2154]
```

## Allow it

`--external-sources` allows every file that a script names. `external-sources=true` in a
[config file](config-files.md) does the same for a project. A comment in a script can't, because then a script
could make Limulus read any file.

```sh
limulus --external-sources scripts/deploy.sh
```

## Say where the files are

Limulus looks from the working directory, as the shell does. `--source-path` names other places. `SCRIPTDIR`
stands for the directory of the script that Limulus checks:

```sh
limulus --external-sources --source-path SCRIPTDIR scripts/deploy.sh
```

For a whole project, put both in a `.shellcheckrc`:

```sh title=".shellcheckrc"
external-sources=true
source-path=SCRIPTDIR
```

## When the name is a variable

Limulus can't know the value of every variable. A comment before the command names the file:

```sh
# shellcheck source=lib/settings.sh
. "$dir/settings.sh"
```

`source=/dev/null` means that there's no file to read, and that this is fine.

## Findings in the files themselves

Limulus reads a sourced file for its functions and variables, and doesn't report what's wrong in it. For that, add
`--check-sourced`, or name the file on the command line as well.

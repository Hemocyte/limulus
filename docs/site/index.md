---
title: Limulus
description: Finds mistakes in shell scripts, with the same findings as ShellCheck in a fraction of the time.
---

Limulus is a port of [ShellCheck](https://www.shellcheck.net) 0.12.0 to [Blood](https://blood-lang.org). It gives
the same findings, in the same formats, with the same options, in a [fraction of the time and memory](speed.md).

A script such as this one

```sh title="deploy.sh"
#!/bin/sh
target=$1
cd $target
rm -r build/*
```

gives these findings:

```console
$ limulus -f gcc deploy.sh
deploy.sh:3:1: warning: Use 'cd ... || exit' or 'cd ... || return' in case cd fails. [SC2164]
deploy.sh:3:4: note: Double quote to prevent globbing and word splitting. [SC2086]
```

[Install it](install.md), and then see how to [use it](use.md).

> [!NOTE]
> Coming from ShellCheck? Your `.shellcheckrc`, `# shellcheck` comments and `SHELLCHECK_OPTS` keep working. The
> [differences](differences.md) are few.

## A program and a library

The program needs nothing else. Other Blood programs can use Limulus as a [library](library.md). For example,
[Pagurus](/pagurus/) checks the scripts in Dockerfiles with it.

Limulus is named after the horseshoe crab, which has a shell, and whose blood is used to test vaccines for
contamination.

## Not an official project

The checks, their messages and most of the design are the work of Vidar Holen and ShellCheck's other
contributors. Limulus isn't an official ShellCheck project, so please
[report problems with it here](https://github.com/hemocyte/limulus/issues) and not there. It's licensed under
the GPL, version 3, like ShellCheck. The [README](https://github.com/hemocyte/limulus#license-and-credits) has
all credits, and the [changelog](https://github.com/hemocyte/limulus/blob/main/CHANGELOG.md) what's new in each
version.

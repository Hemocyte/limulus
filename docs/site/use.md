---
title: Use
description: How to check shell scripts, fix what's found, and choose what counts.
---

Give Limulus one script, or several:

```sh
limulus deploy.sh
limulus scripts/*.sh
```

With `-` it reads standard input:

```sh
limulus - < deploy.sh
```

## Read a finding

```console
$ limulus deploy.sh

In deploy.sh line 3:
cd $target
^--------^ SC2164 (warning): Use 'cd ... || exit' or 'cd ... || return' in case cd fails.
   ^-----^ SC2086 (info): Double quote to prevent globbing and word splitting.

Did you mean:
cd "$target" || exit

For more information:
  https://www.shellcheck.net/wiki/SC2164 -- Use 'cd ... || exit' or 'cd ... |...
  https://www.shellcheck.net/wiki/SC2086 -- Double quote to prevent globbing ...
```

A finding has the code of the check, the severity and what's wrong. The severities are `error`, `warning`, `info`
and `style`. For many findings Limulus also suggests a fix. The
[ShellCheck wiki](https://www.shellcheck.net/wiki/) explains each code.

## Fix what it can

The format `diff` has the fixes as a patch, which Git can apply:

```sh
limulus -f diff deploy.sh | git apply
```

Read the patch before you apply it, because a fix can change what the script does.

## Choose what counts

Leave out a code, or everything below a severity:

```sh
limulus --exclude SC2086 deploy.sh
limulus --severity warning deploy.sh
```

A [comment in the script](in-a-script.md) can also leave out a code, for the whole file or one command. A
[config file](config-files.md) does that for a whole project. The severity only goes on the command line or in
[`SHELLCHECK_OPTS`](environment-variables.md).

There are also [optional checks](optional-checks.md), which only run if you ask for them:

```sh
limulus --enable all deploy.sh
```

## Name the shell

What's right depends on the shell. Limulus knows `sh`, `bash`, `dash`, `ksh` and `busybox`, where `sh` means
only what POSIX has. It takes the first of these that says something:

1. the option `--shell`
2. a comment such as `# shellcheck shell=bash` in the script
3. `shell=bash` in a [config file](config-files.md)
4. the shebang, such as `#!/bin/bash`
5. the end of the file's name, which can be `.bash`, `.bats`, `.dash`, `.ksh` or `.envrc`

A script without any of these gets the finding SC2148. That includes one that ends in `.sh`, since any shell can
be meant.

## In CI

Limulus fails if there are findings, so a job only has to install and run it. [Exit status](exit-status.md) has the
details. This is a workflow for GitHub Actions:

```yaml title=".github/workflows/scripts.yml"
name: Scripts
on: [push, pull_request]
permissions:
  contents: read
jobs:
  limulus:
    runs-on: ubuntu-24.04
    steps:
      - uses: actions/checkout@v7
      - name: Install Limulus
        working-directory: ${{ runner.temp }}
        run: |
          version=0.1.4
          name=limulus-$version-linux-x64
          curl -fLO "https://github.com/hemocyte/limulus/releases/download/v$version/$name.tar.gz"
          curl -fLO "https://github.com/hemocyte/limulus/releases/download/v$version/SHA256SUMS"
          sha256sum --check --ignore-missing SHA256SUMS
          tar -xzf "$name.tar.gz"
          sudo install "$name/limulus" /usr/local/bin/
      - run: limulus scripts/*.sh
```

Other systems need the same commands.

## In other tools

Other programs can read the [formats](formats.md) `json1`, `checkstyle` and `gcc`.

Tools that let you choose the `shellcheck` program can run Limulus instead. For example,
[actionlint](https://github.com/rhysd/actionlint) checks the scripts in GitHub workflows with it:

```sh
actionlint -shellcheck limulus
```

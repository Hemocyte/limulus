---
title: In a script
description: Comments that leave out findings, name the shell or a sourced file, or turn on optional checks.
---

Comments that start with `# shellcheck` change what Limulus does with one script.

```sh title="deploy.sh"
#!/bin/sh
# shellcheck enable=require-variable-braces

target=${1}
# shellcheck disable=SC2086 # The options have spaces between them.
rsync ${OPTIONS} build/ "${target}"
```

A comment counts for the command after it, also if that's a whole function, loop or `if`. Before the first
command, it counts for the whole file. To have it count for only the first command, put both in `{ ... }`.

## What a comment can say

| Setting | What it does |
| --- | --- |
| `disable=SC2086,SC2164` | Leaves out these codes. It can also be a range such as `SC3000-SC4000`, or `all` |
| `enable=NAME` | Runs an [optional check](optional-checks.md), or `all` |
| `shell=bash` | [Names the shell](use.md#name-the-shell) |
| `source=FILE` | Names the [file that the next command includes](sourced-files.md) |
| `source-path=DIRECTORY` | Adds a place to look for sourced files. It can start with `SCRIPTDIR` |
| `external-sources=false` | Doesn't read [sourced files](sourced-files.md), even if the command line allows it |
| `extended-analysis=false` | Turns data flow analysis off, which some findings need. `local` keeps it, but doesn't follow it into sourced files |

`enable`, `shell` and `extended-analysis` only work for the whole file, so before the first command.

One comment can have several settings, with spaces between them. Put quotes around a path with spaces. A second
`#` starts a note for people.

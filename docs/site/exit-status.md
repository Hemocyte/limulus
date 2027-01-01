---
title: Exit status
description: What each exit status of Limulus means, for scripts and CI.
---

| Exit status | Meaning |
| ---: | --- |
| 0 | No findings |
| 1 | Findings |
| 2 | A script, a `.shellcheckrc` or the list for `--files-from` couldn't be read |
| 3 | The command line isn't right. For example, there's no such option, or no script |
| 4 | On the command line, a format, shell, severity, color or optional check doesn't exist. Or there's the finding SC1134 in an `.editorconfig` |

With several scripts, Limulus checks all of them. The status is 2 if one can't be read, even if others have
findings.

The format `quiet` is different. It stops at the first finding, and the status is 1 for a finding and also for a
script that can't be read.

## Fail for fewer findings

Any finding counts, also one of the severity `style`. With `--severity`, Limulus neither prints nor counts the
less severe ones:

```sh
limulus --severity error scripts/*.sh
```

## `limulus update`

`limulus update` ends with 0 if it updated Limulus or had nothing to do, and with 2 if it failed.
`limulus update --check` ends with 0 if you have the newest version, 1 if there's a newer one, and 2 if it
couldn't find out.

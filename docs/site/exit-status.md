---
title: Exit status
description: What each exit status of Limulus means, for scripts and CI.
---

| Exit status | Meaning |
| ---: | --- |
| 0 | No findings |
| 1 | Findings |
| 2 | A file couldn't be read |
| 3 | The command line isn't right. For example, there's no such option, or no script |
| 4 | A format, shell, severity or optional check doesn't exist, or an `.editorconfig` has a bad setting |

With several scripts, Limulus checks all of them. The status is 2 if one can't be read, even if others have
findings.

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

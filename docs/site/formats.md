---
title: Formats
description: The formats that Limulus can print its findings in, and what reads them.
---

`--format` picks one of these:

| Format | For |
| --- | --- |
| `tty` | People. It's the default, and shows the lines of the script and suggested fixes |
| `gcc` | Editors and other programs that read messages of compilers |
| `json1` | Scripts and other programs |
| `json` | The same as `json1`, but older. It's a list without an object around it, and counts a tab as up to 8 columns |
| `checkstyle` | Programs that read the XML of Checkstyle |
| `diff` | `git apply` and `patch`. It only has the findings that Limulus can fix |
| `quiet` | Only the [exit status](exit-status.md). It prints nothing, and stops at the first finding |

`gcc` has no `info` and `style`, so it calls both `note`.

## An example of JSON

```console
$ limulus --format json1 deploy.sh | jq '.comments[1]'
{
  "file": "deploy.sh",
  "line": 3,
  "endLine": 3,
  "column": 4,
  "endColumn": 11,
  "level": "info",
  "code": 2086,
  "message": "Double quote to prevent globbing and word splitting.",
  "fix": {
    "replacements": [
      {
        "column": 4,
        "endColumn": 4,
        "endLine": 3,
        "insertionPoint": "afterEnd",
        "line": 3,
        "precedence": 7,
        "replacement": "\""
      },
      {
        "column": 11,
        "endColumn": 11,
        "endLine": 3,
        "insertionPoint": "beforeStart",
        "line": 3,
        "precedence": 7,
        "replacement": "\""
      }
    ]
  }
}
```

`fix` is `null` for a finding without one.

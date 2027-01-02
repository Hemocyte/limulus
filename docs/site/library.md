---
title: Library
description: How to check shell scripts from your own Blood program, with the packages of Limulus.
---

The package `limulus` finds problems in a script. It does no I/O and needs no capabilities.

## Add it

This command adds it to a Blood project:

```sh
blood pkg add https://github.com/hemocyte/limulus.git --tag v0.4.1 --path packages/limulus
```

It adds this line to the `deps` in `package.blood`, and locks the exact commit in `package.lock`. If you write
the line yourself, run `blood pkg lock` after it.

```blood
Dep { name: "limulus", source: .Git { url: "https://github.com/hemocyte/limulus.git", tag: "v0.4.1", path: "packages/limulus" } }
```

This version is built and tested with Blood 0.0.30.

## Check a script

This prints the findings in a script:

```blood
let options = limulus.Options { filename: "deploy.sh", shell: .Some(.Sh), excluded: [2086] }
let found = provide { limulus.ScriptFiles.Absent } { limulus.check(script, options) }
for f in found {
    std.sys.Stdio.write_out("${f.start.line}:${f.start.column} ${f.severity} SC${f.code} ${f.message}\n")?
}
```

`limulus.Options` has the choices about findings that the [command line](options.md) has, such as `severity`,
`included` and `optional_checks`.

- `check` needs the service `ScriptFiles`, which finds the `.shellcheckrc` for a script and the files that it
  sources. `ScriptFiles.Absent` is the layer without any files. Write another layer to read them from wherever
  they are.
- `check_counted` gives the same findings, and the steps that the parser and the data flow took. That shows how
  much work a script was. The number is the same on every computer, and most scripts take 1 to 4 steps for each
  character. The checks that run after the data flow don't count.
- `check_with` does the same without a service. It gives either the findings or the list of files that it
  needs, for callers that find files themselves.
- `start`, `settle` and `finish` are the steps of `check_with`. They only parse a script again when there's a
  file to include. The `limulus` program uses them, on several threads for several scripts.
- Columns count a tab as up to 8 columns, as ShellCheck's own positions do.
  `finding.on_characters(limulus.lines_of(script))` gives the columns of the `json1` format, in which a tab is
  one character.
- `limulus.decode` turns the bytes of a file into text the way ShellCheck does.

## The other packages

You can use these too:

| Package | What it does |
| --- | --- |
| [shell](https://github.com/hemocyte/limulus/tree/main/packages/shell) | Parses a script. `shell.parse_script` gives a tree with exact positions, and the parser's findings |
| [formats](https://github.com/hemocyte/limulus/tree/main/packages/formats) | Turns findings into any of the seven [formats](formats.md), and applies fixes |
| [editorconfig](https://github.com/hemocyte/limulus/tree/main/packages/editorconfig) | Reads ShellCheck's settings from `.editorconfig` files |
| [unicode](https://github.com/hemocyte/limulus/tree/main/packages/unicode) | Tells which class a character is in |

A Blood package can only name packages that it depends on itself. If your code uses `shell` or `unicode`
directly, for example for the type `shell.Severity`, add them in the same way. Take them all from the same
tag, since `limulus` uses the ones from its own commit.

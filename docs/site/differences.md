---
title: Differences from ShellCheck
description: Where Limulus does something else than ShellCheck 0.12.0 on purpose.
---

The output and the exit status are the same, byte for byte. Before each release, a comparison covers 2,600
scripts from ShellCheck's own tests, 4,052 scripts from public repositories, 3,843 from Dockerfiles, and
random changes of those. It only allows these differences:

- `--help`, `--version` and the errors that name the program say Limulus, which has a version number of its own.
- Errors about files have the same words on every platform. ShellCheck's own programs say `Symbolic link loop` on
  Linux on x86-64, and `Too many levels of symbolic links` on arm64 and macOS.
- `limulus update` [gets the newest version](install.mdx#update-it), unless there's a file called `update`.
- A script that is nested too deeply gets one finding, SC1072, that says so. The limit is about 300 command
  substitutions inside each other, or 2,400 `&&` in one list. ShellCheck goes on, and needs gigabytes of
  memory for scripts nested a few thousand levels.
- Functions and subshells can run 700 deep inside each other. Beyond that, the script gets the same finding.
  ShellCheck goes on. For functions that each call the next one, it takes 2 seconds for 1,000 of them, and
  45 seconds and 3.3 GB of memory for 5,000.
- The same goes for scripts that take the parser too long, such as 18 nested `$((` that could each also be a
  subshell in a command substitution. ShellCheck takes a minute for 15 of those, and about three times as long
  for each level more.
- It also goes for scripts whose data flow takes more than 3 million steps to follow, such as 10 functions
  that each call all the others. ShellCheck ran out of memory at 12 GB for those. But it does finish 4
  separate groups of 9 in one script, in 29 seconds and with 5.5 GB, where Limulus stops too. With
  [`--extended-analysis=false`](options.md), Limulus runs the checks that don't need the data flow.
- ShellCheck crashes on `return ""`, on `--exclude SC`, and on lists of files that aren't UTF-8. Limulus
  reports the problem or goes on.
- Sourced files can have 10 MB of text together, where a file counts each time it's sourced. Beyond that, the
  script gets the finding for one that takes the parser too long. ShellCheck goes on, and needs 27 seconds and
  2.5 GB of memory for 0.7 MB. It only takes 4 seconds for 12.5 MB that are almost only comments. It never
  finishes for files that source each other in a way that doubles on each level.
- ShellCheck runs out of memory on some scripts of a few hundred kB, such as large `configure` scripts.
- ShellCheck crashes on an escape for a character that doesn't exist, such as in `[[ $'\U110000' == x ]]`, and
  on a section of `.editorconfig` with a range that runs backwards, such as `[[z-a].sh]`. Limulus goes on, and
  that section matches no file.
- Limulus can't read a file whose name isn't valid UTF-8. It says that the file doesn't exist, and ends with
  exit status 2. ShellCheck checks it, but crashes when it has to write the name in the formats `tty` and `gcc`.
- Half of a surrogate pair, which isn't valid UTF-8, becomes U+FFFD.

[known-differences.toml](https://github.com/hemocyte/limulus/blob/main/docs/known-differences.toml) has the
cause and evidence for each. If you find another one, please
[report it](https://github.com/hemocyte/limulus/issues/new?template=differs.yml).

<img src="docs/logo.svg" width="128" alt="The logo of Limulus, a horseshoe crab">

# Limulus

Limulus finds mistakes in shell scripts. It's a port of [ShellCheck](https://www.shellcheck.net) 0.12.0 to
[Blood](https://blood-lang.org) that gives the same findings, in the same formats, with the same options. It
takes a fraction of the time and memory, and other Blood programs can use it as a library.

Limulus is named after the horseshoe crab, which has a shell, and whose blood is used to test vaccines for
contamination.

```console
$ cat deploy.sh
#!/bin/sh
target=$1
cd $target
rm -r build/*
$ limulus -f gcc deploy.sh
deploy.sh:3:1: warning: Use 'cd ... || exit' or 'cd ... || return' in case cd fails. [SC2164]
deploy.sh:3:4: note: Double quote to prevent globbing and word splitting. [SC2086]
```

The checks, their messages and most of the design are the work of Vidar Holen and ShellCheck's other
contributors. Limulus isn't an official ShellCheck project, so please
[report problems with it here](https://github.com/hemocyte/limulus/issues) and not there. It's licensed
under the GPL, version 3, like ShellCheck. Blood is pre-alpha, so each version of Limulus needs one exact
version of Blood if you build it yourself.

## Install

There are programs for Linux on x86-64 and arm64, which run on any distribution, and for Macs with Apple
silicon and macOS 15 or newer. Set `platform` to `linux-x64`, `linux-arm64` or `macos-arm64`:

<!-- x-release-please-start-version -->

```sh
version=0.1.3
platform=linux-x64
curl -fLO "https://github.com/hemocyte/limulus/releases/download/v$version/limulus-$version-$platform.tar.gz"
curl -fLO "https://github.com/hemocyte/limulus/releases/download/v$version/SHA256SUMS"
```

<!-- x-release-please-end -->

Check the download before you use it. The first command compares its SHA-256. The second needs the
[GitHub CLI](https://cli.github.com), and checks that a workflow of this repository built it:

```sh
sha256sum --check --ignore-missing SHA256SUMS   # on a Mac: shasum -a 256 --check --ignore-missing SHA256SUMS
gh attestation verify "limulus-$version-$platform.tar.gz" --repo hemocyte/limulus
```

Then unpack it, and put the program in a directory that's in your `PATH`:

```sh
tar -xzf "limulus-$version-$platform.tar.gz"
mkdir -p ~/.local/bin
install -m 755 "limulus-$version-$platform/limulus" ~/.local/bin/
```

The program for macOS isn't notarized. If you download it with a browser, macOS blocks it until you run
`xattr -d com.apple.quarantine` on it.

To build it yourself, install Blood 0.0.28 and `clang`, and run `scripts/build` in a clone of this repository.
It writes `build/limulus`.

## Use

```sh
limulus script.sh                      # one script, or several
limulus - < script.sh                  # standard input
limulus -s sh -e SC2086 script.sh      # as POSIX sh, without SC2086
limulus -S warning script.sh           # only warnings and errors
limulus -x script.sh                   # also reads files that the script sources
limulus -f diff script.sh | git apply  # fixes what it can
limulus -o all script.sh               # with all optional checks
```

`limulus --help` lists every option, and `limulus --list-optional` the optional checks. The formats are
`checkstyle`, `diff`, `gcc`, `json`, `json1`, `quiet` and `tty`. The dialects are `sh`, `bash`, `dash`, `ksh`
and `busybox`, and `bats` files are recognized.

| Exit status | Meaning |
| ---: | --- |
| 0 | No findings |
| 1 | Findings |
| 2 | A file couldn't be read |
| 3 | The command line isn't right |
| 4 | An option has a value that Limulus doesn't know, or an `.editorconfig` has a bad setting |

Everything that configures ShellCheck works the same:

- directives in the script, such as `# shellcheck disable=SC2086`
- `.shellcheckrc` in the script's directory or one above, in the home directory, or named with `--rcfile`
- `shellcheck.disable = SC2086` and the like in `.editorconfig`
- options in the environment variable `SHELLCHECK_OPTS`

The [ShellCheck wiki](https://www.shellcheck.net/wiki/) explains each code. Tools that let you choose the
`shellcheck` program can run Limulus instead. For example, [actionlint](https://github.com/rhysd/actionlint)
does with `actionlint -shellcheck limulus`.

## Speed

Limulus and ShellCheck 0.12.0 on the same scripts, with the same findings:

<!-- benchmark -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/speed-dark.svg">
  <img src="docs/speed-light.svg" width="720" alt="Time to check scripts. A typical script, 54 lines: ShellCheck 12.4 ms, Limulus 1.13 ms. A large script, 1,633 lines: ShellCheck 1.45 s, Limulus 22.2 ms. 202 scripts, 27,820 lines: ShellCheck 11.7 s, Limulus with one thread 205 ms, Limulus with 6 threads 76.3 ms.">
</picture>

| Scripts | | ShellCheck | Limulus | Limulus is |
| --- | --- | ---: | ---: | ---: |
| An empty script | Time | 1.79 ms | 0.68 ms | 2.6x faster |
| | Processor time | 1.71 ms | 0.60 ms | 2.8x less |
| | Memory | 8.9 MiB | 2.6 MiB | 3.4x less |
| A typical script, 54 lines | Time | 12.4 ms | 1.13 ms | 11x faster |
| | Processor time | 12.3 ms | 1.03 ms | 12x less |
| | Memory | 12.7 MiB | 2.6 MiB | 4.8x less |
| A large script, 1,633 lines | Time | 1.45 s | 22.2 ms | 65x faster |
| | Processor time | 1.46 s | 22.1 ms | 66x less |
| | Memory | 204 MiB | 9.2 MiB | 22x less |
| 202 scripts, 27,820 lines | Time, one thread | 11.7 s | 205 ms | 57x faster |
| | Processor time, one thread | 11.7 s | 205 ms | 57x less |
| | Memory, one thread | 553 MiB | 23.2 MiB | 24x less |
| | Time | 11.7 s | 76.3 ms | 154x faster |
| | Processor time | 11.7 s | 243 ms | 48x less |
| | Memory | 553 MiB | 33.5 MiB | 17x less |
| Size of the program | | 8.0 MiB | 3.0 MiB | 2.7x smaller |

Checking each of those 202 scripts alone was 4.4 to 106 times as fast with Limulus, with a median of 16.

Measured on 2026-12-26 on an Intel Core i5-9500T with 6 cores and Ubuntu 26.04.1 LTS. ShellCheck is the
official program of release 0.12.0, and Limulus 0.1.0 was built with Blood 0.0.23 in the same way as the
released programs. Both ran with `--norc -f json1`.
<!-- /benchmark -->

Data flow analysis is one reason for the difference. Without it (`--extended-analysis=false`), those 202
scripts take ShellCheck 6.7 s instead of 11.7 s, and Limulus 162 ms instead of 205 ms on one thread. Limulus
also checks several scripts at once, and ShellCheck one after the other.

The scripts are from public repositories, which [corpus/scripts.tsv](corpus/scripts.tsv) lists. The typical
one has the median size, and the large one is larger than 99% of the others. `scripts/benchmark` measures the
table again, except for the numbers without data flow analysis.

## Differences from ShellCheck

The output and the exit status are the same, byte for byte. Before each release, a comparison covers 2,600
scripts from ShellCheck's own tests, 4,052 scripts from public repositories, 3,843 from Dockerfiles, and
random changes of those. It only allows these differences:

- `--help`, `--version` and one error message name Limulus, which has a version number of its own.
- A script that is nested too deeply gets one finding, SC1072, that says so. The limit is about 300 command
  substitutions inside each other, or 2,400 `&&` in one list. ShellCheck goes on, and needs gigabytes of
  memory for scripts nested a few thousand levels.
- The same goes for scripts that take the parser too long, such as 18 nested `$((` that could each also be a
  subshell in a command substitution. ShellCheck takes a minute for 15 of those, and about three times as long
  for each level more.
- ShellCheck crashes on `return ""`, on `--exclude SC`, and on lists of files that aren't UTF-8. Limulus
  reports the problem or goes on.
- ShellCheck runs out of memory on some scripts of a few hundred kB, such as large `configure` scripts.
- Half of a surrogate pair, which isn't valid UTF-8, becomes U+FFFD.

[docs/known-differences.toml](docs/known-differences.toml) has the cause and evidence for each. If you find
another one, please [report it](https://github.com/hemocyte/limulus/issues/new?template=differs.yml).

## Library

The package `limulus` finds problems in a script. It does no I/O and needs no capabilities. Add it to a Blood
project with this command:

<!-- x-release-please-start-version -->

```sh
blood pkg add https://github.com/hemocyte/limulus.git --tag v0.1.3 --path packages/limulus
```

It adds this line to the `deps` in `package.blood`, and locks the exact commit in `package.lock`. If you write
the line yourself, run `blood pkg lock` after it.

```blood
Dep { name: "limulus", source: .Git { url: "https://github.com/hemocyte/limulus.git", tag: "v0.1.3", path: "packages/limulus" } }
```

<!-- x-release-please-end -->

This version is built and tested with Blood 0.0.28. This prints the findings in a script:

```blood
let options = limulus.Options { filename: "deploy.sh", shell: .Some(.Sh), excluded: [2086] }
let found = provide { limulus.ScriptFiles.Absent } { limulus.check(script, options) }
for f in found {
    std.sys.Stdio.write_out("${f.start.line}:${f.start.column} ${f.severity} SC${f.code} ${f.message}\n")?
}
```

- `check` needs the service `ScriptFiles`, which finds the `.shellcheckrc` for a script and the files that it
  sources. `ScriptFiles.Absent` is the layer without any files. Write another layer to read them from wherever
  they are.
- `check_with` does the same without a service. It gives either the findings or the list of files that it
  needs, for callers that find files themselves.
- `start`, `settle` and `finish` are the steps of `check_with`. They only parse a script again when there's a
  file to include. The `limulus` program uses them, on several threads for several scripts.
- Columns count a tab as 8 columns, as ShellCheck's own positions do.
  `finding.on_characters(limulus.lines_of(script))` gives the columns of the `json1` format, in which a tab is
  one character.
- `limulus.decode` turns the bytes of a file into text the way ShellCheck does.

You can use these packages too:

| Package | What it does |
| --- | --- |
| [shell](packages/shell) | Parses a script. `shell.parse_script` gives a tree with exact positions, and the parser's findings. |
| [formats](packages/formats) | Turns findings into any of the seven formats, and applies fixes. |
| [editorconfig](packages/editorconfig) | Reads ShellCheck's settings from `.editorconfig` files. |
| [unicode](packages/unicode) | Tells which class a character is in. |

A Blood package can only name packages that it depends on itself. If your code uses `shell` or `unicode`
directly, for example for the type `shell.Severity`, add them in the same way. Take them all from the same
tag, since `limulus` uses the ones from its own commit.

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) explains how to build, test and change Limulus. Please report security
problems [in private](SECURITY.md).

## License and credits

Limulus is licensed under the [GNU GPL, version 3](LICENSE). It's a derivative work of
[ShellCheck](https://github.com/koalaman/shellcheck) by Vidar Holen and contributors, which has the same
license. The grammar, the checks, their messages, the formats and the tests come from it.

The released programs contain parts of Blood, and data from Unicode, under the licenses below. The ones for
Linux also contain the [GNU C library](https://www.gnu.org/software/libc/), under the LGPL, version 2.1 or
newer.

<details>
<summary>License of Blood</summary>

```text
MIT License

Copyright (c) 2026 Anomaly

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

</details>

<details>
<summary>License of the Unicode data</summary>

```text
UNICODE LICENSE V3

COPYRIGHT AND PERMISSION NOTICE

Copyright © 1991-2026 Unicode, Inc.

NOTICE TO USER: Carefully read the following legal agreement. BY
DOWNLOADING, INSTALLING, COPYING OR OTHERWISE USING DATA FILES, AND/OR
SOFTWARE, YOU UNEQUIVOCALLY ACCEPT, AND AGREE TO BE BOUND BY, ALL OF THE
TERMS AND CONDITIONS OF THIS AGREEMENT. IF YOU DO NOT AGREE, DO NOT
DOWNLOAD, INSTALL, COPY, DISTRIBUTE OR USE THE DATA FILES OR SOFTWARE.

Permission is hereby granted, free of charge, to any person obtaining a
copy of data files and any associated documentation (the "Data Files") or
software and any associated documentation (the "Software") to deal in the
Data Files or Software without restriction, including without limitation
the rights to use, copy, modify, merge, publish, distribute, and/or sell
copies of the Data Files or Software, and to permit persons to whom the
Data Files or Software are furnished to do so, provided that either (a)
this copyright and permission notice appear with all copies of the Data
Files or Software, or (b) this copyright and permission notice appear in
associated Documentation.

THE DATA FILES AND SOFTWARE ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY
KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT OF
THIRD PARTY RIGHTS.

IN NO EVENT SHALL THE COPYRIGHT HOLDER OR HOLDERS INCLUDED IN THIS NOTICE
BE LIABLE FOR ANY CLAIM, OR ANY SPECIAL INDIRECT OR CONSEQUENTIAL DAMAGES,
OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION,
ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THE DATA
FILES OR SOFTWARE.

Except as contained in this notice, the name of a copyright holder shall
not be used in advertising or otherwise to promote the sale, use or other
dealings in these Data Files or Software without prior written
authorization of the copyright holder.
```

</details>

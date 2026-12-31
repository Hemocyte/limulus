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

If you use ShellCheck, your `.shellcheckrc`, `# shellcheck` comments and `SHELLCHECK_OPTS` keep working.

**[The documentation](https://hemocyte.github.io/limulus/)** has every option and setting, how to use the
[library](https://hemocyte.github.io/limulus/library/), how [fast](https://hemocyte.github.io/limulus/speed/)
Limulus is, and the few [differences from ShellCheck](https://hemocyte.github.io/limulus/differences/).

The checks, their messages and most of the design are the work of Vidar Holen and ShellCheck's other
contributors. Limulus isn't an official ShellCheck project, so please
[report problems with it here](https://github.com/hemocyte/limulus/issues) and not there. It's licensed
under the GPL, version 3, like ShellCheck.

## Install

There are programs for Linux on x86-64 and arm64, which run on any distribution, and for Macs with Apple
silicon and macOS 15 or newer. Set `platform` to `linux-x64`, `linux-arm64` or `macos-arm64`:

<!-- x-release-please-start-version -->

```sh
version=0.1.3
platform=linux-x64
curl -fLO "https://github.com/hemocyte/limulus/releases/download/v$version/limulus-$version-$platform.tar.gz"
curl -fLO "https://github.com/hemocyte/limulus/releases/download/v$version/SHA256SUMS"
sha256sum --check --ignore-missing SHA256SUMS   # on a Mac: shasum -a 256 --check --ignore-missing SHA256SUMS

tar -xzf "limulus-$version-$platform.tar.gz"
mkdir -p ~/.local/bin
install -m 755 "limulus-$version-$platform/limulus" ~/.local/bin/
```

<!-- x-release-please-end -->

[Install](https://hemocyte.github.io/limulus/install/) also explains how to check where a program was built, and
how to build it yourself.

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

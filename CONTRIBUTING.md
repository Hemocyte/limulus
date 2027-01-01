# Contributing

Limulus does what ShellCheck 0.12.0 does, byte for byte. So a check that ShellCheck doesn't have, or a better
message, belongs in [ShellCheck](https://github.com/koalaman/shellcheck) first. These help most here:

- a script or command line for which the two differ, in
  [an issue](https://github.com/hemocyte/limulus/issues/new?template=differs.yml)
- a fix for such a difference
- less time or memory for the same output

## Set up

You need Linux on x86-64 or arm64, or a Mac with Apple silicon, and these:

- Blood 0.0.30, which its [install script](https://github.com/anomalyco/blood/tree/v0.0.30/tools/install) can
  get for you
- `clang`, which has to be version 18 or newer on arm64, or 17 or newer if it's Apple's
- `git`, `curl` and Python 3.11 or newer
- for `scripts/benchmark` and the full check, GNU `time` in `/usr/bin/time`

`scripts/check --quick` downloads everything else to `.tools/`: ShellCheck's program and source, and the
scripts to compare on. Each download is pinned by its checksum or commit. The first run takes a few minutes,
and later ones about one.

## Make a change

1. Run `scripts/build` and try your change with `build/limulus`.
2. Add a test beside the code. A difference from ShellCheck needs a script that shows it.
3. Run `scripts/check --quick`.
4. Open a pull request. Its title becomes the commit message, so it has to be a
   [conventional commit](https://www.conventionalcommits.org): `fix: ...`, `feat: ...`, `perf: ...`,
   `docs: ...`, `test: ...`, `refactor: ...`, `build: ...`, `ci: ...`, `chore: ...`, `style: ...` or
   `revert: ...`. A `!` before the colon marks a breaking change.

CI runs the quick check on every platform, and builds the site with the pages in `docs/site`. If you haven't
contributed before, or aren't a collaborator, it waits for a maintainer to approve the run.

If GitHub has no Mac free for 15 minutes, that check fails, and starts again by itself.

If the comparison finds a difference, assume that Limulus is wrong. Please don't weaken a test or widen
[known-differences.toml](docs/known-differences.toml) to get past it. An entry there needs a cause in
ShellCheck's source and evidence.

Never run a script from the corpus. The scripts are other people's, and Limulus only reads them.

## Where things are

```
             limulus_cli ─► formats, editorconfig
                  │
 script ─► limulus ─► checks ─► analysis ─► shell ─► unicode
```

| Package | What it does |
| --- | --- |
| [unicode](packages/unicode) | Classes of characters. |
| [shell](packages/shell) | The parser, with its `SC1xxx` findings, and the syntax tree. |
| [analysis](packages/analysis) | What a script does with variables, the control-flow graph, and data flow through it. |
| [posix_regex](packages/posix_regex) | Regular expressions that match like ShellCheck's. |
| [checks](packages/checks) | The checks, grouped by topic with their tests beside them. [registry.blood](packages/checks/registry.blood) lists all of them. |
| [limulus](packages/limulus) | The library. |
| [formats](packages/formats) | The output formats, and applying fixes. |
| [editorconfig](packages/editorconfig) | Settings from `.editorconfig`. |
| [limulus_cli](packages/limulus_cli) | The program. Only this package reads files. |

- [docs/site](docs/site) has the pages of [hemocyte.github.io/limulus](https://hemocyte.github.io/limulus/). A
  change to them is on the site after the next release. To look at it before,
  [run the site](https://github.com/hemocyte/hemocyte.github.io#look-at-it) with your copy.
- [docs/decisions.md](docs/decisions.md) has the reasons behind the design.
- [docs/measurements.md](docs/measurements.md) has what made Limulus faster, and what didn't.
- Comments that start with `Blood:` explain where the code works around Blood. Our
  [issues with the label `blood`](https://github.com/hemocyte/.github/issues?q=label%3Ablood) have an example of
  each problem.
- [docs/upstream-tests.md](docs/upstream-tests.md) accounts for each of ShellCheck's own tests.
- [docs/releasing.md](docs/releasing.md) explains versions and releases.
- [AGENTS.md](AGENTS.md) and [.claude/skills](.claude/skills) have the rules for coding agents. All projects of
  Hemocyte share most of them, and those come from [hemocyte/.github](https://github.com/hemocyte/.github). CI
  fails if you change that part here.

## Checks

| Command | What it does |
| --- | --- |
| `scripts/check` | Everything below, which takes more than an hour, because ShellCheck is slow on some scripts. `--quick` does a part of the comparisons, and `--job 2/8` the second of eight parts of everything. |
| `blood check`, `blood lint`, `blood test` | Types, lints and unit tests |
| `scripts/check-version` | Whether all files have the same version, and the pages name the version of Blood in `workspace.blood` |
| `scripts/test-docs` | Compares the README and the pages of the site with the program: the lists, the examples and the numbers |
| `scripts/test-install` | The installer, `limulus update` and `limulus update --check`, with a made-up release and without the network |
| `scripts/check-workflows` | actionlint and zizmor on the GitHub workflows, and Limulus on the shell scripts here |
| `scripts/test-consumer` | Builds a small project that has Limulus as a Git dependency. It takes the last commit, so commit first. |
| `scripts/port-tests --check` | Whether the tests that are converted from ShellCheck's are up to date |
| `scripts/compare` | Compares with ShellCheck on its own test scripts, `--real` on scripts from public repositories, `--run` on those in Dockerfiles, `--mutate N` on random changes |
| `scripts/compare-options` | Compares command lines, configuration files, sourced files and environments, `--random N` on random projects |
| `scripts/compare-codes` | Whether Limulus has every `SC` code that's in ShellCheck's source |
| `scripts/test-limits` | Extremely nested, long and ambiguous scripts |
| `scripts/benchmark` | Speed and memory next to ShellCheck, `--against FILE` also next to another build of Limulus |

CI does the full check every night and for each release. ShellCheck's answers stay in `.tools/cache`, which
makes later runs faster.

## A newer ShellCheck

Change the version, commit and checksums in `scripts/setup`, run `scripts/port-tests`, which converts the new
tests, and then `scripts/check`, which shows what differs.

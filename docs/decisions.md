# Decisions

Choices made while porting, with the reason for each. Where Limulus does something else than ShellCheck,
[known-differences.toml](known-differences.toml) has the details.

## What it's compared with

- **ShellCheck 0.12.0**, the official binary of the release for each platform. A few error messages differ
  between those binaries, and there the one for Linux on x86-64 wins. When the binary and the source disagree,
  the binary wins.
- **Versions of the Haskell libraries.** The binary contains `parsec-3.1.18.0`, `regex-tdfa-1.3.2.7`,
  `Diff-2.0.1`, `fgl-5.8.3.1`, `containers-0.7` and `aeson-2.3.3.0`. Parts of its output depend on how those
  behave. `scripts/setup --library` fetches the sources of the ones that matter.
- **Standard output and the exit status have to be the same byte for byte.** Standard error only has to mean
  the same, but in practice it's the same text too. The few exceptions are in known-differences.toml.

## Where the code started

[Pagurus](https://github.com/hemocyte/pagurus), called Hemolint before 0.1.2, is a linter for Dockerfiles in
Blood, by the author of Limulus.

- `packages/shell` and `packages/unicode` started as Pagurus' parser. Now Pagurus takes them from a
  release of Limulus, together with the checks.
- `scripts/lib/haskell.py`, the small Haskell interpreter that converts tests, came from there too.
- `corpus/dockerfiles.tsv` is Pagurus' list of Dockerfiles, for the scripts in `RUN`.

## Parser

- **Two kinds of state.** `Parser.hs` keeps most notes in Parsec's user state, which goes back when the parser
  backtracks. "Problems" are in a state monad outside Parsec and stay. The Blood parser has the same two:
  `Mark` and `reset` cover the first, and nothing resets the second.
- **The rules for failing are Parsec's.** An alternative is only tried when the one before consumed nothing,
  and errors at the same place merge in Parsec's way. SC1072 and SC1073 quote those errors.
- **Sourced files.** The parser does no I/O. When it reaches a `source` that it has no answer for, it lists
  the request and goes on. The caller finds the file and parses again. That costs one extra parse for each
  level of sourcing, and keeps the library free of capabilities. If none of the files can be used, which is
  usual without `-x`, `ParseResult.settle` only fills in the reasons for SC1091.
- **Looking ahead has to leave the same traces.** ShellCheck tries alternatives in order, and most fail at the
  first character. The Blood parser skips those with `choice_among`, and reads runs of characters at once.
  Both still count the same steps and leave the same error, since SC1072 quotes it.
- **Limits.** Nesting is limited to 620 levels, where a `$(` counts as two, and the tree to a height of 2500,
  since each `&&` in a list adds a level. A script at those limits needs about half of the usual 8 MB of
  stack. Functions and subshells can run 700 deep inside each other. That takes half of the stack in
  `blood test`, and a sixth in a program. Real scripts get to 23.
  The parser takes at most 2,000,000 steps and 50 more for each character. Real scripts take 1 to 4 for each.
  A script beyond a limit gets one finding, SC1072, that says so. ShellCheck has no such limits, but
  takes gigabytes for scripts nested a few thousand levels.
- **Each node owns its lists and texts.** In a trial, words and literal text, 44% of all nodes, went into one
  list and one text that the whole tree shares. That took 5% off the allocations. Big scripts got 1 to 2%
  faster and tiny ones 1 to 2% slower. Building the whole tree twice only takes 3 to 8% longer, so doing the
  same for every kind of node can't give much more, and it would change the interface of `shell`.
- **`shell.parse(text)` is a short form** for a caller that only wants the tree. It takes the text after the
  shebang line. Its limit is 500 levels, so 250 command substitutions inside each other, because a test build
  needs more stack for each level than a program. So it also has enough in `blood test`. The full entry point
  is `shell.parse_script`.
- **Sourced files have a limit together.** A file is parsed again each time it's sourced, as in ShellCheck, so
  files that source each other twice double the work on each level. The limit is 10 MB for one parse. All the
  parses that it takes to find the files can have 100 MB, since each level of files takes another one. A file
  also counts 50 bytes, as an empty one takes time and memory too. At the limit, the parser asks for no more
  files.

## Analysis

- **Versioned maps are persistent tries.** `CFGAnalysis.hs` gives each map a version number to compare states
  without looking at them. The Blood version keeps variables in an 8-way trie whose nodes are shared, so equal
  maps are mostly the same number.
- **Properties are bits.** ShellCheck keeps a set of sets of variable properties. There are 5 properties, so
  32 bits hold any set of sets.
- **Literal values stay**, although no check reads them. Their order decides which of two conflicting
  dependencies a cached function result keeps, and that shows in findings.
- **The graph is built with its steps in order**, so there's no renumbering afterwards.
- **Post-dominators follow a quirk of `fgl`.** `ufold` visits nodes from the highest number down, which
  decides how subshells are put inline in the graph for post-dominators.
- **Runs are only merged for what a check asks.** A function is analyzed again for each different state it's
  called in, and ShellCheck merges the results of all those runs before the checks start. Limulus keeps the
  runs, and merges what they say about one variable at one step when a check asks for it.
- **The data flow and the checks have a limit on steps.** Together they take at most 3,000,000, and real
  scripts get to 700,000. Beyond that, the script gets one finding, SC1072, that says so. Of the checks, only
  what compares many things in a script with each other counts, and a step is about as much work there. In the
  data flow, a result that is reused counts for what looking it up and merging it takes. Counting steps and not
  time gives the same findings on every computer. The code of ShellCheck stops with an error after 1,000,000
  steps in one function.
- **An analysis remembers its lookups and merges.** A lookup outside the current function gives the same
  answer until that function ends, and so does a merge of two map nodes.

## Checks

- **One table.** [registry.blood](../packages/checks/registry.blood) lists every check with its name upstream,
  its dialects and its optional name. A check is a function that adds notes. The files group checks by topic,
  and the tests of a file are in the file beside it.
- **Checks say what they look at.** A check names the kinds of nodes, the dialects or the commands that it's
  for, and [plan.blood](../packages/checks/plan.blood) skips it everywhere else. The tests run every check on
  every node, and fail if one finds something at a kind that it doesn't name.
- **Regular expressions** go through `posix_regex`. In ShellCheck's `regex-tdfa`, `^` and `$` match at every
  line and `[^a]` doesn't match a newline. Blood's `regex` has a mode for lines, but not for POSIX syntax, and
  the groups in a match aren't the ones that POSIX wants. Patterns that run for nearly every word are written
  out as functions.

## Library

- **Files come through the service `ScriptFiles`.** `ScriptFiles.Absent` is the answer for a caller without
  files. No package except `limulus_cli` has a capability, and the one
  that it gets from [plasma](https://github.com/hemocyte/plasma) for `limulus update`.
- **Columns count a tab as 8**, as ShellCheck's own positions do. `Finding.on_characters` converts to the
  columns of the `json1` format, in which a tab is one character.

## Program

- **`limulus update` is a command only without a file called `update`.** So a command line that works with
  ShellCheck still does the same. The command is in the package `update` of plasma, which our other programs
  can share. It starts `curl` for the downloads, so Limulus has no TLS of its own. The names of the archives in
  a release can't change, because the programs that people have look for them.
- **`--version`, `--help` and the errors that name the program say Limulus.** The version is Limulus's own. The
  README says which version of ShellCheck it matches, because the two change for different reasons.
- **Output is UTF-8 in every locale.**
- **Bytes that aren't valid UTF-8** become the characters with the same number, one by one, as in ShellCheck.
- **Without `HOME`**, the home directory comes from `/etc/passwd`, like in ShellCheck.
- **Several scripts are checked at the same time**, on as many threads as there are cores. Only the program
  does that. The library checks one script on the thread that calls it, so its callers can choose. The program
  reads and prints everything in order, and reads about 2 MB of scripts ahead.
- **Configuration files are looked up once per directory.** An `.editorconfig` that can't be read is tried
  again for each script, because ShellCheck warns each time.
- **No profile-guided build.** Blood can tune a build with a recorded run. That made ordinary scripts 8%
  faster, but takes `llvm-profdata` and a run on a corpus before each release, and programs that use the
  library wouldn't have it.
- **The Linux programs are static and for any x86-64 or arm64 processor.** A dynamic one built on a new system
  doesn't start on an older one. The static one also starts sooner, 0.6 instead of 0.8 ms for an empty script.
  Using AVX2 doesn't make Limulus faster. Blood can build with musl too, but Pagurus got slower with it.
- **Fixes are applied in groups.** Fixes that don't touch each other are applied together. The others go one
  at a time, as in ShellCheck, because their order shows in the result.

## Tests

- **Ported tests are generated.** `scripts/port-tests` evaluates the `prop_` definitions and writes Blood
  tests, which are in the repository. `--check` fails when they're out of date.
  [upstream-tests.md](upstream-tests.md) lists every one.
- **The corpus is a list of commits and SHA-256 sums**, not the files, which have many licenses.
- **Held-out scripts.** `scripts/compare --real` leaves them out.
- **Large scripts run one at a time**, with at most 9 GB of memory and 5 minutes for ShellCheck. It needs more
  for some `configure` scripts. Those are compared again without data flow analysis.

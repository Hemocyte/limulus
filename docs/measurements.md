# Measurements

[Speed](https://hemocyte.github.io/limulus/speed/) compares Limulus with ShellCheck. Here is what each version of
Limulus gained over the one before, and what was tried without a gain. Ideas that shaped the design, such as shared
lists for the tree, AVX2 and builds with a recorded run, are in [decisions.md](decisions.md).

To compare two builds, run `scripts/benchmark --against FILE`. Also compare a build with a copy of itself, which
shows how large the noise is. Everything here was measured on an Intel Core i5-9500T with 6 cores and Ubuntu 26.04,
and the programs took turns. They had the same output for all 10,533 scripts of the corpus.

## After 0.2.0

Measured on 2027-01-01. The noise was up to 1%.

| Scripts | 0.2.0 | With Blood 0.0.30 | With the changes below |
| --- | ---: | ---: | ---: |
| An empty script | 0.58 ms | 0.58 ms | 0.58 ms |
| A typical script, 54 lines | 0.89 ms | 0.89 ms | 0.89 ms |
| A large script, 1,633 lines | 20.7 ms | 20.5 ms | 19.5 ms |
| 202 scripts, one thread | 191 ms | 190 ms | 182 ms |
| 202 scripts, 6 threads | 73 ms | 72 ms | 49 ms |
| Memory for 202 scripts, one thread | 23.0 MiB | 23.1 MiB | 22.9 MiB |
| Memory for 202 scripts, 6 threads | 32.9 MiB | 32.7 MiB | 27.6 MiB |
| Size of the program | 3.08 MiB | 2.96 MiB | 2.98 MiB |

- **The largest scripts are checked first.** This gives the gain with several threads. The time no longer depends on
  the order of the command line.
- **Less text is copied**, for names, lines and JSON. This gives the gain on one thread.
- **Long lists and scripts with many functions** no longer take much more time for each item. A `for` loop over
  20,000 words went from 331 to 126 ms, and a script with 2,000 functions from 238 to 77 ms. The 202 scripts
  don't gain from that.

### Tried without a gain

- **Freeing findings and the text of sourced files earlier.** The memory stayed the same: 27.4 and 27.5 MiB for 202
  scripts, and 58.1 and 57.7 MiB for 1,000.
- **Keeping the lists of changes between steps of `-f diff`.** A fix with 10,000 changed lines took 504 instead of
  495 ms.
- **One question to the system instead of two for each place of a config file.** A script 13 folders deep took 0.71
  instead of 0.74 ms, and one at the usual depth the same as before.

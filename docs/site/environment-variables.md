---
title: Environment variables
description: How to set options with SHELLCHECK_OPTS, and what else Limulus reads from the environment.
---

`SHELLCHECK_OPTS` has options for each run, for example in CI:

```sh
export SHELLCHECK_OPTS="--severity warning --exclude SC2059"
```

They go before those on the command line. Most options that can have only one value take the last one, so the
command line wins. `--format` takes the first one, so there `SHELLCHECK_OPTS` wins.

Spaces separate the options. Quotes don't do anything, so a value can't have a space in it.

## Others

| Variable | What it does |
| --- | --- |
| `HOME`, `XDG_CONFIG_HOME` | Say where your own [config files](config-files.md) are |
| `TERM` | Turns colors off if it's `dumb` or empty. `--color` wins over it |

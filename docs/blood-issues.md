# Blood issues

Bugs and limits of Blood 0.0.23 found while writing Limulus, and the way around each. None have been reported
upstream.

## Bugs

### A recursive function as a callback in its own cycle doesn't link

A recursive function that is passed to a function which also calls it back from within the same cycle type
checks, but fails to build with `[solve] unsupported link: bad_callback`.

```blood
namespace cb

pub struct P { pub pos: u64 = 0, pub depth: u64 = 0 }

pub fn P.nested<T>(mut p: P, body: (mut P) -> Option<T> from { body }) -> Option<T> {
    p.depth += 1
    let result = body(mut p)
    p.depth -= 1
    result
}

pub fn P.pair<T>(mut p: P, body: (mut P) -> Option<T> from { body }) -> Option<T> {
    body(mut p)?
    body(mut p)
}

pub fn expr(mut p: P) -> Option<u64> {
    p.pos += 1
    if p.pos < 5 { return p.nested(expr) }
    .Some(p.pos)
}

pub fn list(mut p: P) -> Option<u64> { p.pair(expr) }

test "a" {
    let p = P {}
    assert list(mut p) == Option<u64>.Some(6)
}
```

Way around it: mark the combinators `@inline`, and call the callback at one place in each.
[input.blood](../packages/shell/input.blood) does that.

## Limits

These work as documented but needed a way around them.

- **`regex` has no mode for lines.** It takes the longest match, as POSIX wants, and with `Dialect.PosixEre`
  `\d` is a plain `d`. But `^b` doesn't match in `a\nb`, and `[^a]` matches a newline. ShellCheck's
  `regex-tdfa` does the opposite in both cases, so [posix_regex](../packages/posix_regex) does what ShellCheck
  needs.
- **`std.sys.Fs.stat` doesn't follow links**, and gives the kind `Symlink` for a link to nothing.
  `stat_follow_os` follows them.
- **`BLOOD_PKG_ALLOW_LOCAL=1` is needed for more than `blood pkg lock`.** With a Git dependency at a `file://`
  address whose package depends on others in its workspace, `check`, `test` and `build` need it too.
- **The consumer lists each package it uses.** A Git dependency on `limulus` doesn't make `shell` available to
  the package that has it. That package needs its own `Dep` for `shell`.
- **`blood test` with package names refuses to run more than 500 tests** unless it has `--all-reaching`.
  Limulus always passes that flag.
- **A test build needs more stack for each call** than a program. A script with 300 nested `$(` takes 3 MB of
  stack in a program, debug or release, and overflows 8 MB in `blood test`. Tests of the limit on nesting set
  a lower one, and so does `shell.parse`.
- **A package without a `version` gets 0.1.0** in the `package.lock` of a project that uses it. So each
  package states the version of Limulus.
- **`blood build` doesn't download what `package.lock` names.** It stops until `blood pkg fetch` has run,
  which `scripts/build` does.
- **There's no function that panics.** Test helpers use `std.test.assert_msg(false, ..)` and then return some
  value.

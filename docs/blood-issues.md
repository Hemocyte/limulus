# Blood issues

Limits of Blood 0.0.28 found while writing Limulus, and the way around each. None have been reported upstream.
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
- **A test build needs more stack for each call** than a program. A script with 300 nested `$(` takes 1.5 MB of
  stack in a program, debug or release, and between 7 and 8 MB in `blood test`. Tests of the limit on nesting
  set a lower one, and so does `shell.parse`.
- **A package without a `version` gets 0.1.0** in the `package.lock` of a project that uses it. So each
  package states the version of Limulus.
- **There's no function that panics.** Test helpers use `std.test.assert_msg(false, ..)` and then return some
  value.

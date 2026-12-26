"""The differences from ShellCheck that docs/known-differences.toml allows."""
import pathlib, re, tomllib

import versions

FILE = pathlib.Path(__file__).resolve().parent.parent.parent / "docs/known-differences.toml"
ALLOWED = tomllib.loads(FILE.read_text())["difference"]


def matches(patterns, output):
    parts = {"stdout": output.out, "stderr": output.err, "exit": str(output.status).encode()}
    return all(re.search(pattern.encode("latin-1"), parts[part], re.S) for part, pattern in patterns.items())


def renamed(difference, output):
    """What ShellCheck prints, with the names of Limulus."""
    for old, new in difference["renames"]:
        output = re.sub(old.encode(), new.replace("{version}", versions.current()).encode(), output)
    return output


def explain(shellcheck, limulus):
    """The name of the difference that explains why the two outputs aren't the same."""
    for difference in ALLOWED:
        if "renames" in difference:
            same = [renamed(difference, x) == y for x, y in ((shellcheck.out, limulus.out), (shellcheck.err, limulus.err))]
            if shellcheck.status == limulus.status and all(same):
                return difference["id"]
            continue
        when = difference["when"]
        if matches(when["shellcheck"], shellcheck) and matches(when["limulus"], limulus):
            return difference["id"]
    return None

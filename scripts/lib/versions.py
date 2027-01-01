"""The version of Limulus, which several files have to state and Birgus changes, and the one of Blood."""
import pathlib, re, tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
PROGRAM = ROOT / "packages/limulus_cli/main.blood"
NUMBER = r"\d+\.\d+\.\d+(?:-[a-z]+\.\d+)?"


def current():
    """What `limulus --version` prints."""
    return re.search(rf'const VERSION: str = "({NUMBER})"', PROGRAM.read_text())[1]


def blood():
    """The version of Blood that this is built with."""
    return re.search(r'toolchain: "(.*?)"', (ROOT / "workspace.blood").read_text())[1]


def stated():
    """Each place that birgus.toml names, with the version that it has."""
    found = []
    for entry in tomllib.loads((ROOT / "birgus.toml").read_text())["files"]:
        if entry.get("stable") and "-" in current():
            continue  # In a prerelease, these still have the last stable version.
        for path in sorted(ROOT.glob(entry["path"])):
            for text in entry["text"] if isinstance(entry["text"], list) else [entry["text"]]:
                before, after = map(re.escape, text.split("{version}"))
                versions = re.findall(f"{before}({NUMBER}){after}", path.read_text())
                found += [(path.relative_to(ROOT), version) for version in versions or [None]]
    return found

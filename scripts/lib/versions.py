"""The version of Limulus, which several files have to state. release-please changes all of them."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
PROGRAM = ROOT / "packages/limulus_cli/main.blood"
MANIFEST = ROOT / ".release-please-manifest.json"
NUMBER = r"\d+\.\d+\.\d+"


def current():
    """What `limulus --version` prints."""
    return re.search(rf'const VERSION: str = "({NUMBER})"', PROGRAM.read_text())[1]


def stated():
    """Each place that has the version, with the version that it has."""
    found = [(PROGRAM, current())]
    for path in sorted(ROOT.glob("packages/*/package.blood")):
        # Without a version, Blood takes 0.1.0.
        version = re.search(rf'(?m)^    version: "({NUMBER})" // x-release-please-version$', path.read_text())
        found.append((path, version and version[1]))
    for path in ROOT / "README.md", ROOT / "docs/site/install.mdx", ROOT / "docs/site/library.md":
        # A comment is <!-- --> in Markdown and {/* */} in MDX.
        for block in re.findall(r"(?s)x-release-please-start-version(.*?)x-release-please-end", path.read_text()):
            found += [(path, version) for version in re.findall(NUMBER, block)]
    # The manifest has the last release, so it's empty before the first.
    if released := json.loads(MANIFEST.read_text()).get("."):
        found.append((MANIFEST, released))
    return [(path.relative_to(ROOT), version) for path, version in found]

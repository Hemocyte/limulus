"""The scripts to compare on: from ShellCheck's own tests, and random changes of those."""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SOURCE = ROOT / ".tools/src/shellcheck"
CORPUS = ROOT / ".tools/corpus"
ESCAPE = re.compile(r"\\(?:\s+\\|([abfnrtv\\\"'&])|(\d+)|x([0-9a-fA-F]+))")
SIMPLE = dict(zip("abfnrtv\\\"'", "\a\b\f\n\r\t\v\\\"'"), **{"&": ""})


def decode(literal):
    """The text of a Haskell string literal."""

    def one(m):
        if m[1]:
            return SIMPLE[m[1]]
        if m[2]:
            return chr(int(m[2]))
        return chr(int(m[3], 16)) if m[3] else ""

    return ESCAPE.sub(one, literal)


# Scripts for codes that the ones in ShellCheck's own tests don't give.
MORE = [
    "[[ \\( a == b \\) ]]\n",
    "if a; then b; elif c; then; d; fi\n",
    "cat <<E\nfoo\nE; echo\nE\n",
    "if a; then b\n# shellcheck disable=SC2086\nelse c; fi\n",
    "case x in\n# shellcheck disable=SC2086\nx) echo ;;\nesac\n",
    "cat <<(ls)\n",
    "for ( ( i=0; i<3; i++ ) ); do :; done\n",
    "[ \\( a = b\\) ]\n",
    "[ –f x ]\n",
    "while: ; do x; done\n",
    "[[ a -a b ]]\n[ -v a{b,c} ]\n[ -v x[0] ]\n",
    "echo ${${x}%a} ${${x}}\nexpr a b* c d\n",
    "#!/bin/sh\nf() { :; }\nxargs f\nsudo -n f\nfind . -exec f {} +\nalias g=x\ntimeout -s 9 5 g\nssh host f\n",
    "cat <<E\nfoo\nE # comment\n",
    "cat <<E\nfoo\nE # comment\nE\n",
    "while read x; do echo $x; done <(ls)\n",
    "for x in y; do echo; done <(ls) | cat\n",
    "# shellcheck external-sources=true\necho $1\n",
    "# shellcheck external-sources=maybe\necho $1\n",
    "# shellcheck extended-analysis=maybe\necho $1\n",
    "# shellcheck extended-analysis=local\nx='a b'; echo $x\n",
]


def from_tests():
    """The string literals in the `prop_` definitions of ShellCheck's sources."""
    found = []
    for path in sorted((SOURCE / "src").rglob("*.hs")):
        for definition in re.findall(r"^prop_\w+ *=(.*(?:\n[ \t]+.*)*)", path.read_text(), re.M):
            for text in re.findall(r'"((?:[^"\\]|\\\s+\\|\\\S)*)"', definition):
                found.append(decode(text))
    return list(dict.fromkeys(found))


def chosen(real, held_out, run):
    """The scripts to compare on, by name. ShellCheck's own unless others are asked for."""
    held = set((ROOT / "corpus/held-out.txt").read_text().split())
    rows = [x.split("\t") for x in (ROOT / "corpus/scripts.tsv").read_text().splitlines()[1:]]
    found = {}
    for identity, _, _, path, _ in rows if real or held_out else []:
        if held_out if identity in held else real:
            data = (CORPUS / "scripts" / identity).read_bytes()
            # Without a shebang, the name tells the dialect.
            found[identity if data.startswith(b"#!") else f"{identity}/{path.split('/')[-1]}"] = data
    if run:
        found |= {p.name: p.read_bytes() for p in sorted((CORPUS / "run").iterdir())}
    if not (real or held_out or run):
        found = {f"{i:06}": x.encode() for i, x in enumerate(from_tests() + MORE)}
    return found


def mutations(rng, scripts, count):
    """Random changes of scripts, of which large ones give only a part."""
    texts = [x.decode(errors="surrogateescape") for x in scripts]
    out = {}
    for i in range(count):
        text = rng.choice(texts)
        if len(text) > 3000:
            lines = text.splitlines(keepends=True)
            at = rng.randrange(len(lines))
            text = "".join(lines[at : at + rng.randint(5, 80)])[:6000]
        out[f"m{i:06}"] = mutate(rng, text, texts).encode(errors="surrogateescape")
    return out


PIECES = ["'", '"', "`", "$", "(", ")", "{", "}", "[", "]", "$(", "${", "$((", "))", "[[", "]]", "\\", "\n", " ",
          ";", ";;", "&", "&&", "|", "||", "<", ">", "<<", "<<<", "<<E", ">&", "=", "+=", "!", "#", "*", "?", "@(",
          "if ", "then ", "fi", "for ", "do ", "done", "case ", "in ", "esac", "while ", "function ", "-a ", "-f ",
          "\r", "\u00a0", "\u201c", "\u2019", "\t", "elif ", "else ", "until ", "select ", "coproc ", "# shellcheck ",
          "disable=SC2086 ", "$'", '$"', "${!", "[@]", "((", "~", "%", "=~ ", "-n ", "|&", "<(", "\u2013", "\ufeff"]


def mutate(rng, s, scripts):
    """A script with a few pieces removed, doubled, inserted or taken from another."""
    for _ in range(rng.randint(1, 3)):
        at, to = sorted((rng.randint(0, len(s)), rng.randint(0, len(s))))
        to = min(to, at + 6)
        kind = rng.randrange(4)
        if kind == 0:
            s = s[:at] + s[to:]
        elif kind == 1:
            s = s[:at] + rng.choice(PIECES) + s[at:]
        elif kind == 2:
            s = s[:to] + s[at:]
        else:
            other = rng.choice(scripts)
            from_ = rng.randint(0, len(other))
            s = s[:at] + other[from_ : from_ + 3000]
    return s

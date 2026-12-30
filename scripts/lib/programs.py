"""Runs ShellCheck and Limulus on the same scripts."""
import functools, hashlib, json, os, pathlib, platform, re, resource, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SHELLCHECK = ROOT / ".tools/bin/shellcheck"
LIMULUS = ROOT / "build/limulus"
SOURCE = ROOT / ".tools/src/shellcheck"
CACHE = ROOT / ".tools/cache"
# Nothing from the user's own configuration, and UTF-8 output.
ENV = {"LC_ALL": "en_US.UTF-8" if platform.system() == "Darwin" else "C.UTF-8", "HOME": "/nonexistent", "PATH": "/usr/bin:/bin"}
WORKERS = max(1, (os.cpu_count() or 2) - 1)
TIMEOUT = 300
# ShellCheck takes gigabytes for scripts of this many bytes, so those run one at a time, with
# at most this many bytes of memory.
HEAVY = 250_000
MOST_MEMORY = 9 << 30


class Output:
    def __init__(self, out, err, status):
        self.out, self.err, self.status = out, err, status


def build():
    subprocess.run([ROOT / "scripts/build"], check=True, stdout=subprocess.DEVNULL)


def execute(program, args, cwd, stdin=b"", env=None, limited=False):
    limit = (lambda: resource.setrlimit(resource.RLIMIT_DATA, (MOST_MEMORY, MOST_MEMORY))) if limited else None
    # Python can't open a directory as a file, but a shell can.
    place = os.open(stdin, os.O_RDONLY) if isinstance(stdin, pathlib.Path) else None
    source = {"input": stdin} if place is None else {"stdin": place}
    try:
        run = subprocess.run([program, *args], cwd=cwd, **source, capture_output=True, env=env or ENV, timeout=TIMEOUT, preexec_fn=limit)
    except subprocess.TimeoutExpired:
        return Output(b"", b"timed out", -1000)
    finally:
        if place is not None:
            os.close(place)
    if limited and b"Unable to commit" in run.stderr:
        return Output(b"", b"out of memory", -9)
    return Output(run.stdout, run.stderr, run.returncode)


@functools.cache
def shellcheck_sum():
    return hashlib.sha256(SHELLCHECK.read_bytes()).digest()


def reference(args, names, cwd, stdin=b""):
    """What ShellCheck prints. The answer is kept, by the content of the scripts."""
    key = hashlib.sha256(json.dumps([args, names]).encode())
    key.update(shellcheck_sum())
    for name in names:
        data = pathlib.Path(cwd, name).read_bytes()
        key.update(len(data).to_bytes(8) + data)
    key.update(stdin)
    at = CACHE / key.hexdigest()[:2] / key.hexdigest()
    if at.exists():
        head, rest = at.read_bytes().split(b"\n", 1)
        status, length = map(int, head.split())
        return Output(rest[:length], rest[length:], status)
    heavy = len(names) == 1 and is_heavy(names[0], cwd)
    got = execute(SHELLCHECK, [*args, *names], cwd, stdin, limited=heavy)
    # A heavy script that it can't do would only take as long the next time.
    if got.status != -1000 or heavy:
        at.parent.mkdir(parents=True, exist_ok=True)
        # Renamed into place, so that an interrupted run leaves no half file.
        with tempfile.NamedTemporaryFile(dir=at.parent, delete=False) as f:
            f.write(b"%d %d\n" % (got.status, len(got.out)) + got.out + got.err)
        os.rename(f.name, at)
    return got


def both(args, names, cwd, stdin=b""):
    return reference(args, names, cwd, stdin), execute(LIMULUS, [*args, *names], cwd, stdin)


def is_heavy(name, cwd):
    return pathlib.Path(cwd, name).stat().st_size > HEAVY


def in_batches(work, names, size, cwd):
    """`work` on each batch of names, some at once, in order. A batch has at most `size` files
    and not much more than 100 kB, so that they take about as long."""
    batches, total = [], 0
    for name in names:
        length = pathlib.Path(cwd, name).stat().st_size
        if not batches or length > HEAVY or len(batches[-1]) == size or total + length > 100_000:
            batches.append([])
            total = 0
        batches[-1].append(name)
        total += length
    heavy = [b for b in batches if len(b) == 1 and is_heavy(b[0], cwd)]
    batches = [b for b in batches if b not in heavy]
    with ThreadPoolExecutor(WORKERS) as pool:
        yield from zip(batches, pool.map(work, batches))
    yield from ((b, work(b)) for b in heavy)


def codes_done():
    """The codes that Limulus reports."""
    found = set()
    for path in (ROOT / "packages").rglob("*.blood"):
        if not path.name.endswith("_tests.blood"):
            found |= {int(c) for c in re.findall(r"\b([123]\d{3}),", path.read_text())}
    return found


def parser_codes():
    """The codes that only the parser reports."""
    used = lambda name: set(re.findall(r"\b([123]\d{3})\b", (SOURCE / "src/ShellCheck" / name).read_text()))
    parser = {int(c) for c in used("Parser.hs")}
    for path in (SOURCE / "src/ShellCheck").rglob("*.hs"):
        if path.name != "Parser.hs":
            text = "\n".join(l for l in path.read_text().splitlines() if not l.startswith("prop_"))
            parser -= {int(c) for c in re.findall(r"\b([123]\d{3})\b", text)}
    return parser

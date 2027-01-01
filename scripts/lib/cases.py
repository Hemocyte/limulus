"""Files, command lines, configuration and environments for scripts/compare-options."""
import random

SCRIPTS = {
    "a.sh": "#!/bin/sh\necho $1 `date`\n[ $x == 1 ]\n",
    "clean.sh": "#!/bin/sh\necho hello\n",
    "bash": "#!/usr/bin/env bash\nlocal=1\nfor f in $(ls *.txt); do echo $f; done\narr=(1 2)\necho $arr\n",
    "broken": "#!/bin/sh\nif true; then\necho $x\n",
    "none": "echo $1\n",
    "zsh": "#!/bin/zsh\necho $1\n",
    "empty": "",
    "-dash": "#!/bin/dash\nlocal x=$1\necho -n $x\n",
    "with space.sh": "#!/bin/sh\necho $1\n",
    "crlf.sh": "#!/bin/sh\r\necho $1\r\n",
    "tabs.sh": "#!/bin/sh\nif true\nthen\n\techo\t$1\t\"$2\" $3\nfi\n",
    "wide.sh": "#!/bin/sh\necho 'æøå 漢字 😀' $1 \"é\" $2 # ü\n",
    "ksh.ksh": "#!/bin/ksh\nprint $1\n",
    "bats.bats": "#!/usr/bin/env bats\n@test \"x\" {\n  run foo\n  [ $status -eq 0 ]\n  ! true\n}\n",
    "busy": "#!/bin/busybox sh\nlocal x\nread -d '' y\n",
    "ext.bash": "local x=1\n[[ $x == y ]]\n",
    "optional.sh": "#!/bin/bash\nf() { echo $1; }\nvar=1\ncat < $var | grep x\nif [ -n $var ]; then echo ${var}; fi\ncase $var in a) ;; esac\n",
    "many.sh": "#!/bin/sh\n" + "".join(f"echo $a{i}\n" for i in range(12)),
    "fixes.sh": "#!/bin/sh\necho $a$b `foo $c` \nx=$[1+2]\ncd $d\nrm -rf $d/*\n",
    "src.sh": "#!/bin/bash\n. ./lib/one.sh\nsource lib/two.sh\n. $1\n. lib/missing.sh\necho $from_one $from_two $nowhere\n",
    "src2.sh": "#!/bin/bash\n# shellcheck source=lib/one.sh\n. \"$x\"\n# shellcheck source=/dev/null\n. \"$y\"\n# shellcheck source-path=lib\n. two.sh\necho \"$from_one\" $from_two\n",
    "src3.sh": "#!/bin/bash\n# shellcheck external-sources=true\n. lib/one.sh\n# shellcheck source-path=SCRIPTDIR/lib\n. two.sh\n. \"$(dirname \"$0\")/lib/one.sh\"\n",
    "src4.sh": "#!/bin/sh\n. lib/broken.sh\n. lib/loop.sh\n. lib\n. lib/deep.sh\necho $deep $x\n",
    "sub/in.sh": "#!/bin/sh\n. ./near.sh\n. ../lib/one.sh\n. SCRIPTDIR/near.sh\n# shellcheck source=SCRIPTDIR/near.sh\n. \"$x\"\necho $near $from_one\n",
    "sub/near.sh": "near=1\necho $1\n",
    "lib/one.sh": "from_one='a b'\necho $from_one $z\n",
    "lib/two.sh": "from_two=1\ncd x\n",
    "lib/broken.sh": "if true; then\n",
    "lib/loop.sh": "x=1\n. lib/loop.sh\n",
    "lib/deep.sh": "#!/bin/bash\n. lib/deeper.sh\n",
    "lib/deeper.sh": "deep=1\n[[ $deep = 1 ]]\n",
    "dir.sh": "#!/bin/sh\n# shellcheck disable=SC2086,SC2154 enable=require-variable-braces shell=bash\n[[ $x == $1 ]]\necho $y\n",
    "dir2.sh": "#!/bin/sh\necho $1 # comment\n# shellcheck disable=SC2086\necho $1\n# shellcheck disable=all\nx=`foo`\n# shellcheck disable=SC2000-SC2100 foo=bar\necho $1 $x\n# shellcheck disable=SC9 shell=fish\necho hi\n",
    "dir3.sh": "#!/bin/sh\n# shellcheck extended-analysis=false\nx='a b'; echo $x\nf() { return; echo hi; }\n",
    "list": "a.sh\n  clean.sh  \n# comment\n\nbash\n",
    "list2": "missing.sh\na.sh\n",
    "zero.sh": "#!/bin/sh\n# shellcheck disable=SC0-SC1000\n\n. lib/one.sh\necho $1\n",
    "cfg/zero/.shellcheckrc": "disable=SC0-SC1000\n",
    "cfg/zero/x.sh": "#!/bin/sh\n. lib/one.sh\n. lib/two.sh\n",
    "latin.sh": b"#!/bin/sh\necho '\xe6\xf8\xe5' $1 \xff\n",
    "bom.sh": b"\xef\xbb\xbf#!/bin/sh\necho $1\n",
    "utf16.sh": "#!/bin/sh\necho $1\n".encode("utf-16"),
    "nul.sh": b"#!/bin/sh\necho \x00 $1\n",
    "rc.txt": "disable=SC2086\n",
    "rcbad.txt": "disable=\nfoo\n",
    "cfg/.shellcheckrc": "disable=SC2086\nenable=quote-safe-variables\n",
    "cfg/x.sh": "#!/bin/sh\necho $1 `x`\n",
    "cfg/deep/y.sh": "#!/bin/sh\necho $1 `x`\n",
    "cfg/deep/.editorconfig": "root = true\n[*.sh]\nshellcheck.disable = SC2006\n",
    "cfg/range/.editorconfig": "root = true\n[*.sh]\nshellcheck.disable = SC2006\n[[z-a].sh]\nshellcheck.disable = SC2086\n",
    "cfg/range/w.sh": "#!/bin/sh\necho $1 `x`\n",
    "character.sh": "#!/bin/bash\n[[ $'\\U110000' == x ]]\necho $1\n",
    "cfg/other/shellcheckrc": "shell=bash\nsource-path=../../lib\nexternal-sources=true\n",
    "cfg/other/z.sh": "[[ $1 ]]\n. one.sh\necho $from_one\n",
    "home/.shellcheckrc": "disable=SC2006\n",
    "home/.config/shellcheckrc": "disable=SC2046\n",
    "home2/.config/shellcheckrc": "disable=SC2086\n",
    "home2/.config/editorconfig.ini": "[*]\nshellcheck.disable = SC2006\n",
    "xdg/shellcheckrc": "disable=SC2154\n",
    "xdg/editorconfig.ini": "[*.sh]\nshellcheck.enable = all\n",
}
SCRIPTS |= {f"chain/{i}.sh": f"#!/bin/sh\n. chain/{i + 1}.sh\necho $x{i}\n" for i in range(110)}
# It includes itself by another name, a hundred times.
SCRIPTS["same/a.sh"] = "#!/bin/sh\n# shellcheck source-path=SCRIPTDIR\n. a.sh\necho $1\n"
# Several files that include the same library.
SCRIPTS |= {f"parts/{i}.sh": f"#!/bin/sh\n. parts/library.sh\ncall{i} $x\n" for i in range(12)}
SCRIPTS["parts/library.sh"] = "".join(f"call{i}() {{\n  if [ -n \"$1\" ]; then echo $1 \"$y{i}\"; fi\n}}\n" for i in range(200))
SCRIPTS["parts.sh"] = "#!/bin/sh\n" + "".join(f". parts/{i}.sh\n" for i in range(12)) + "call3 \"$1\"\n"
SCRIPTS |= {
    "deep.sh": "#!/bin/sh\n" + "$(" * 350 + "x" + ")" * 350 + "\n",
    "chain.sh": "#!/bin/sh\na" + " && a" * 2600 + "\n",
    "ambiguous.sh": "#!/bin/bash\n" + "$((" * 13 + "x" + ") )" * 13 + "\n",
    "surrogate.sh": b"#!/bin/sh\necho \xed\xa0\x80 $1\n",
}
LINKS = {"link.sh": "a.sh", "dead.sh": "nowhere", "self.sh": "self.sh", "cfg/link/.shellcheckrc": "nowhere", "linked": "sub",
         "cfg/deep/link.sh": "../../a.sh"}
UNREADABLE = ["secret.sh", "cfg/locked/.shellcheckrc", "cfg/locked2/.editorconfig"]
MORE = {"cfg/link/l.sh": "#!/bin/sh\necho $1\n", "cfg/locked/k.sh": "#!/bin/sh\necho $1\n", "cfg/locked2/k.sh": "#!/bin/sh\necho $1\n",
        "cfg/dir/.shellcheckrc/x": "", "cfg/dir/d.sh": "#!/bin/sh\necho $1\n", "secret.sh": "echo $1\n",
        "cfg/locked/.shellcheckrc": "", "cfg/locked2/.editorconfig": "",
        # Without this file, `update` is a command of Limulus.
        "update": "#!/bin/sh\necho $1\n"}

FORMATS = ["checkstyle", "diff", "gcc", "json", "json1", "quiet", "tty"]
SHELLS = ["sh", "bash", "dash", "ksh", "bats", "busybox"]

# Longer than the 255 bytes that a file name can have, so opening it gives another error than a missing file.
LONG_NAME = "x" * 300

# One command line each. `NAME=value` in front sets the environment, `< file` standard input, also from a
# directory. On Linux, `/proc/self/attr/exec` opens but can't be read.
# `$PWD` is the directory of the project and `$LONG_NAME` the name above.
COMMAND_LINES = r"""
update
update --check
update -f gcc
a.sh update
--help
--version
-V
--list-optional
--help --version
--version --help
--version nonexist.sh
-V --bad

-
- < a.sh
- - < a.sh
- < empty
- < sub
- a.sh < clean.sh
-- a.sh
-- -dash
-dash
./-dash
nonexist.sh
nonexist.sh a.sh
a.sh nonexist.sh clean.sh
clean.sh
clean.sh clean.sh
a.sh a.sh
sub
. a.sh
secret.sh
dead.sh
self.sh
$LONG_NAME
link.sh
a.sh/x
nodir/x.sh
/proc/self/attr/exec
'with space.sh'
''
'' a.sh
broken
broken a.sh
empty
none
none -s sh
none -s bash
zsh
zsh -s bash
ext.bash
ksh.ksh
bats.bats
busy
crlf.sh
bom.sh
utf16.sh
nul.sh
latin.sh
latin.sh -f json
deep.sh
deep.sh -f json1
chain.sh -f gcc
ambiguous.sh
surrogate.sh
surrogate.sh -f gcc
latin.sh -f checkstyle
wide.sh
tabs.sh
tabs.sh -f json
tabs.sh -f json1
many.sh
many.sh -W 0
many.sh -W 1
many.sh -W 3 a.sh optional.sh
many.sh -W 100 a.sh optional.sh
many.sh -W -1
many.sh -W x
many.sh -W SC4
many.sh -W ''
--wiki-link-count=2 fixes.sh
-C a.sh
-Calways a.sh
-Cnever a.sh
-Cauto a.sh
-C always a.sh
--color a.sh
--color=always a.sh
--color=always wide.sh fixes.sh
--color=never a.sh
--color=bad a.sh
--color= a.sh
-Cbad a.sh
--color=always -f diff fixes.sh
--color=always -f gcc fixes.sh
-f diff fixes.sh
-f diff fixes.sh a.sh clean.sh
-f diff clean.sh
-f diff crlf.sh
-f diff nonexist.sh a.sh
-f quiet a.sh
-f quiet clean.sh
-f quiet nonexist.sh
-f quiet a.sh nonexist.sh
-f gcc nonexist.sh a.sh
-f json nonexist.sh a.sh
-f json1 nonexist.sh a.sh
-f checkstyle nonexist.sh a.sh
-f checkstyle 'with space.sh' clean.sh
-f checkstyle ''
-f json
-f json clean.sh
-f json1 clean.sh
-f JSON a.sh
-f bad a.sh
-f '' a.sh
-f
-f json -f tty a.sh
-f tty -f json a.sh
-fjson a.sh
-f=json a.sh
--format=json a.sh
--format json a.sh
--form gcc a.sh
--fo=gcc a.sh
--f gcc a.sh
--s sh a.sh
--e SC2086 a.sh
--ex SC2086 a.sh
--ext false a.sh
--exte false a.sh
--format
--format=
--norc=x a.sh
--norc a.sh
--unknown a.sh
--unknown -Z -q a.sh
-Z a.sh
-aZ a.sh
-ax src.sh
-xa src.sh
-xaf gcc src.sh
-xafgcc src.sh
--unknown --f gcc -s
-Z --f gcc --norc=x --unknown a.sh -s
--files-from latin.sh
--files-from - --files-from - < list
--files-from - --files-from list -- - < list
-e 2086 a.sh
-e SC2086 a.sh
-e SC2086,2006 a.sh
-e SC2086 -e SC2006 a.sh
-e SCSC2086 a.sh
-e sc2086 a.sh
-e ,, a.sh
-e '' a.sh
-e x a.sh
-e SC2086, a.sh
-e 'SC2086, SC2006' a.sh
-e SC1072 broken
-e SC1072,SC1073 broken
-e 99999999999999999999 a.sh
-e 002086 a.sh
-i SC2086 a.sh
-i SC2086 -i SC2006 a.sh
-i SC2086 -e SC2086 a.sh
-i '' a.sh
-i , a.sh
-i x a.sh
-i SC1072 broken
-i SC2250 a.sh
-i 1000 a.sh
-S error a.sh
-S warning a.sh
-S info a.sh
-S style a.sh
-S bad a.sh
-S '' a.sh
-S error -S style a.sh
-S error broken
-s fish a.sh
-s '' a.sh
-s bash -s sh bash
-s bats bash
-s busybox bash
-s ash bash
-s ksh88 bash
-s dash bash
-s zsh bash
-o all optional.sh
-o all a.sh
-o bad optional.sh
-o bad,worse,all optional.sh
-o '' optional.sh
-o , optional.sh
-o quote-safe-variables optional.sh
-o quote-safe-variables,require-variable-braces optional.sh
-o quote-safe-variables -o require-variable-braces optional.sh
-o add-default-case,check-extra-masked-returns,check-set-e-suppressed optional.sh
-o avoid-negated-conditions,avoid-nullary-conditions optional.sh
-o deprecate-which,useless-use-of-cat,require-double-brackets optional.sh
-o check-unassigned-uppercase optional.sh
-o ALL optional.sh
--extended-analysis=true bash
--extended-analysis=false bash
--extended-analysis=local bash
--extended-analysis=full bash
--extended-analysis=none bash
--extended-analysis=bad bash
--extended-analysis= bash
--extended-analysis=false dir3.sh
--extended-analysis=true dir3.sh
--extended-analysis=local -x src.sh
--extended-analysis=none -x -a src.sh
src.sh
src.sh lib/one.sh
src.sh lib/one.sh lib/two.sh
src.sh ./lib/../lib/one.sh
-a src.sh lib/one.sh lib/two.sh
-x src.sh
-x -a src.sh
-x src2.sh
-x -a src2.sh
src2.sh lib/two.sh
src3.sh
-a src3.sh
-x src3.sh
-x src4.sh
-x -a src4.sh
-x -a -f json src4.sh
-x -a -f diff src.sh src2.sh
-x -a src.sh src2.sh src3.sh
-x sub/in.sh
-a -x sub/in.sh
-x linked/in.sh
-x chain/0.sh
-x -a chain/0.sh
-x same/a.sh
-x -a same/a.sh
-x parts.sh
-x -a parts.sh
-P lib src2.sh -x
-P SCRIPTDIR sub/in.sh -x
-P SCRIPTDIR/../lib sub/in.sh -x
-P lib:sub src.sh -x
-P ':' src.sh -x
-P '' src.sh -x
-P lib -P sub src.sh -x
-P /nonexistent src.sh -x
--source-path=SCRIPTDIR/lib src3.sh -x
dir.sh
dir2.sh
dir3.sh
-i SC2250 dir.sh
--files-from list
--files-from list2
--files-from=list clean.sh
--files-from list --files-from list2
--files-from nonexist
--files-from sub
--files-from empty
--files-from /dev/null
--files-from - < list
--files-from - - < list
--files-from secret.sh
--rcfile rc.txt a.sh
--rcfile rcbad.txt a.sh
--rcfile rcbad.txt a.sh clean.sh
--rcfile nonexist a.sh
--rcfile nonexist a.sh clean.sh
--rcfile sub a.sh
--rcfile secret.sh a.sh
--rcfile dead.sh a.sh
--rcfile rc.txt --norc a.sh
--norc cfg/x.sh
--rcfile rc.txt cfg/x.sh
--rcfile rc.txt cfg/deep/y.sh
--rcfile rc.txt --rcfile rcbad.txt a.sh
cfg/x.sh
cfg/deep/y.sh
cfg/deep/link.sh
cfg/other/z.sh
cfg/x.sh a.sh cfg/deep/y.sh cfg/other/z.sh
cfg/link/l.sh
cfg/link/l.sh a.sh
cfg/locked/k.sh
cfg/locked/k.sh a.sh
cfg/locked2/k.sh
zero.sh
cfg/zero/x.sh
-x zero.sh cfg/zero/x.sh
zero.sh lib/one.sh cfg/zero/x.sh
cfg/locked2/k.sh cfg/locked2/k.sh cfg/x.sh cfg/locked2/k.sh
cfg/deep/y.sh cfg/deep/link.sh ./cfg/deep/y.sh cfg/../cfg/deep/y.sh cfg/x.sh cfg/deep/y.sh
HOME=$PWD/home2 cfg/x.sh a.sh cfg/x.sh cfg/deep/y.sh
sub/in.sh linked/near.sh ./lib/../lib/one.sh
linked/in.sh sub/near.sh lib/one.sh
src.sh sub/../lib/one.sh $PWD/lib/two.sh
src.sh dead.sh self.sh linked lib/ lib/one.sh
cfg/dir/d.sh
cfg/range/w.sh
character.sh
-e SC2006 cfg/x.sh
-f json cfg/x.sh
HOME=$PWD/home a.sh bash
HOME=$PWD/home2 a.sh
HOME=$PWD/home2 cfg/x.sh cfg/deep/y.sh
HOME=home2 a.sh
HOME= a.sh
HOME=$PWD/home --norc a.sh
XDG_CONFIG_HOME=$PWD/xdg a.sh bash
XDG_CONFIG_HOME=$PWD/xdg HOME=$PWD/home a.sh bash
XDG_CONFIG_HOME=xdg HOME=$PWD/home2 a.sh
XDG_CONFIG_HOME= HOME=$PWD/home2 a.sh
SHELLCHECK_OPTS='-e SC2086' a.sh
SHELLCHECK_OPTS='-e SC2086 -f gcc' a.sh
SHELLCHECK_OPTS='  -f   gcc  ' a.sh
SHELLCHECK_OPTS='-f gcc' -f json a.sh
SHELLCHECK_OPTS='a.sh' clean.sh
SHELLCHECK_OPTS='--bad' a.sh
SHELLCHECK_OPTS='-- -f' a.sh
SHELLCHECK_OPTS='-f' gcc a.sh
SHELLCHECK_OPTS='' a.sh
SHELLCHECK_OPTS="-f'gcc'" a.sh
SHELLCHECK_OPTS='-P	lib' a.sh
TERM=dumb a.sh
TERM=xterm a.sh
NO_COLOR=1 --color=always a.sh
a.sh --norc -f gcc
a.sh -- -f gcc
a.sh -s
a.sh -s bash -x -a -o all -e SC2086 -S info -W 1 --color=always
a.sh --help
--list-optional --bad
-f bad --help
-S bad --help
--help -S bad
"""

RC_LINES = ["disable=SC2086", "disable=SC0-SC1000", "disable=2006", "disable=SC2000-SC2100", "disable=all", "disable=SC2086,SC2006", "disable=", "disable",
            "enable=all", "enable=require-variable-braces", "enable=bad", "enable=quote-safe-variables,bad", "shell=bash", "shell=sh",
            "shell=fish", "shell=busybox", "source-path=lib", "source-path=SCRIPTDIR", "source-path=\"lib\"", "source=lib/one.sh",
            "external-sources=true", "external-sources=false", "external-sources=maybe", "extended-analysis=false",
            "extended-analysis=local", "extended-analysis=true", "extended-analysis=x", "unknown=1", "# comment", "", "   ",
            "disable=SC2086 # comment", "disable=SC2086 enable=all", " disable=SC2006", "disable = SC2086", "disable=\"SC2086\"",
            "disable='SC2006'", "disable=SC2086\r", "\ufeffdisable=SC2086", "æ=ø", "disable=SC1090,SC1091", "garbage here", "=", "'",
            "disable=SC2086;enable=all", "\tenable=all", "disable=SC20860", "disable=SC2086-", "# shellcheck disable=SC2086"]
EDITOR_LINES = ["root = true", "root=false", "root = maybe", "ROOT = TRUE", "[*]", "[*.sh]", "[*.{sh,bash}]", "[{a.sh,bash}]", "[a.sh]", "[**.sh]",
                "[lib/**]", "[/a.sh]", "[?.sh]", "[[abc].sh]", "[[!b].sh]", "[*.{sh", "[sub/*.sh]", "[{1..3}.sh]", "[]", "[*.sh] # c",
                "shellcheck.disable = SC2086", "shellcheck.disable = SC2006", "shellcheck.disable=SC2086,SC2154", "shellcheck.enable = all",
                "shellcheck.shell = bash", "shellcheck.shell = fish", "shellcheck.external-sources = true", "shellcheck.source-path = lib",
                "shellcheck.extended-analysis = false", "shellcheck.unknown = 1", "shellcheck.disable =", "shellcheck.disable = unset",
                "SHELLCHECK.DISABLE = SC2006", "indent_style = space", "# comment", "; comment", "", "garbage", "  shellcheck.disable = SC2086  ",
                "shellcheck.disable = SC2086 ; c", "shellcheck.disable = SC2086 # c", "shellcheck.disable = \"SC2086\"", "shellcheck.disable: SC2006",
                "= x", "shellcheck. = x", "[", "]", "\ufeffroot = true", "indent_size = 4\r", "shellcheck.disable = SC2086\r"]
DIRECTIVES = ["", "# shellcheck disable=SC2086", "# shellcheck disable=SC0-SC1092", "# shellcheck disable=SC0-SC1000", "# shellcheck disable=SC2086,SC2154", "# shellcheck source=lib/one.sh", "# shellcheck source=/dev/null",
              "# shellcheck source-path=lib", "# shellcheck source-path=SCRIPTDIR:lib", "# shellcheck shell=bash", "# shellcheck shell=ksh",
              "# shellcheck enable=all", "# shellcheck enable=bad", "# shellcheck external-sources=true", "# shellcheck external-sources=false",
              "# shellcheck extended-analysis=false", "# shellcheck extended-analysis=true", "# shellcheck disable=all", "#shellcheck disable=SC2006",
              "# shellcheck disable=SC2086 # why", "# shellcheck", "# shellcheck bad", "# shellcheck disable=SC2000-SC2200", "# comment"]
COMMANDS = ["echo $1", "x=`date`", "echo $x", ". lib/one.sh", ". lib/two.sh", ". ./lib/deep.sh", ". \"$x\"", "source one.sh", "echo $from_one", "[[ $x ]]",
            "[ $x == 1 ]", "local y=1", "f() { echo $1; }", "f a", "if true; then echo $FOO; fi", "cat x | grep y", "case $x in a) ;; esac",
            "echo ${arr[@]}", "exit", ". /etc/nonexistent", ". near.sh", "cd $x", "read x", "for i in $x; do echo $i; done", "{ echo $1", "which foo"]
SHEBANGS = ["#!/bin/sh", "#!/bin/bash", "#!/usr/bin/env bash", "#!/bin/dash", "#!/bin/ksh", "#!/bin/busybox sh", "", "#!/bin/bash -e", "#!/usr/bin/env fish"]
FLAGS = [[], [], [], ["-x"], ["-a"], ["-x", "-a"], ["-o", "all"], ["-e", "SC2086"], ["-i", "SC2086,SC1090,SC1091,SC2154"], ["-S", "warning"],
         ["-S", "error"], ["-s", "bash"], ["-s", "sh"], ["-P", "lib"], ["-P", "SCRIPTDIR"], ["--extended-analysis=local"], ["--norc"], ["-W", "2"],
         ["--rcfile", "rc"], ["--color=always"], ["-o", "quote-safe-variables"], ["--extended-analysis=false"]]


def some(rng, lines, most):
    return "\n".join(rng.choice(lines) for _ in range(rng.randint(1, most))) + "\n"


def random_case(rng):
    """The files and the command line of a random project."""
    files = {name: SCRIPTS[name] for name in SCRIPTS if name.startswith(("lib/", "sub/near"))}
    names = rng.sample(["a.sh", "bash", "sub/in.sh", "sub/b.sh"], rng.randint(1, 3))
    for name in names:
        lines = [rng.choice(SHEBANGS)]
        for _ in range(rng.randint(1, 6)):
            lines += [x for x in (rng.choice(DIRECTIVES), rng.choice(COMMANDS)) if x]
        files[name] = "\n".join(lines) + "\n"
    for where in "", "sub/":
        if rng.random() < 0.5:
            files[where + rng.choice([".shellcheckrc", "shellcheckrc"])] = some(rng, RC_LINES, 3)
        if rng.random() < 0.5:
            files[where + ".editorconfig"] = some(rng, EDITOR_LINES, 6)
    args = [x for _ in range(rng.randint(0, 3)) for x in rng.choice(FLAGS)]
    if "--rcfile" in args:
        files["rc"] = some(rng, RC_LINES, 3)
    return files, [*args, "-f", rng.choice(FORMATS), *names]

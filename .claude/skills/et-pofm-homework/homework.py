#!/usr/bin/env python3
"""Helper of the /et-pofm-homework command.

  homework.py read <assignment.pdf> <out-folder>   text and one PNG per page
  homework.py build <folder>                       check the sheets, build the PDFs and page images

`build` handles partie<N>-enonces.md, partie<N>-indices.md, partie<N>-corrige.md and
solutions.md. The PDFs land next to the sources, the page images in build/homework/.
It stops before building when a check fails.
"""

import contextlib
import io
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))
import vm  # noqa: E402

EXERCISE = re.compile(r"^\*\*(\d+\.\d+)\*\*", re.M)
REFERENCE = re.compile(r"\b[Ee]xercices?\s+(\d+\.\d+)")
LIST_ITEM = re.compile(r"^(\d+\.|-) ")
# Symbols seen to print correctly outside maths. Others may come out as an empty box.
SAFE_SYMBOLS = set("★+=<>|~^`×→≥≤−°")

READ_PDF = """
import pathlib, sys, pymupdf
out = pathlib.Path(sys.argv[2])
for i, page in enumerate(pymupdf.open(sys.argv[1]), start=1):
    print("=== page", i)
    print(page.get_text())
    page.get_pixmap(dpi=130).save(out / ("page-%d.png" % i))
"""


def read(pdf, out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    done = subprocess.run(
        ["uv", "run", "--no-project", "--with", "pymupdf", "python", "-I", "-c", READ_PDF, str(pdf), str(out)])
    if done.returncode == 0:
        print("page images:", ", ".join(str(p) for p in sorted(out.glob("page-*.png"))))
    return done.returncode


def check_text(name, text):
    problems = []
    prose = re.sub(r"\$\$.*?\$\$|\$[^$]*\$", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    for n, line in enumerate(prose.split("\n"), start=1):
        for char in line:
            if unicodedata.category(char) in ("So", "Sm") and char not in SAFE_SYMBOLS:
                problems.append("%s:%d: the symbol %s may print as an empty box, use words" % (name, n, char))
    lines = text.split("\n")
    for n, (before, line) in enumerate(zip(lines, lines[1:]), start=2):
        if not before.strip() or not line.strip() or line.startswith(" "):
            continue
        if LIST_ITEM.match(line) and not LIST_ITEM.match(before) and not before.startswith(" "):
            problems.append("%s:%d: a list needs a blank line before it" % (name, n))
        if LIST_ITEM.match(before) and not LIST_ITEM.match(line):
            problems.append("%s:%d: a blank line is missing after the list" % (name, n))
    for n, line in enumerate(lines, start=1):
        if re.match(r"^\*\*\d+\.\d+\*\*\s+(★+\s+)?1\. ", line):
            problems.append("%s:%d: put the first item of the list on its own line" % (name, n))
    return problems


def check(sheets):
    problems, ids = [], {}
    for path, text in sheets.items():
        problems += check_text(path.name, text)
        ids[path.name] = EXERCISE.findall(text)
    known = {i for found in ids.values() for i in found}
    for path, text in sheets.items():
        for ref in sorted(set(REFERENCE.findall(text)) - known):
            problems.append("%s: refers to exercise %s, which does not exist" % (path.name, ref))
    for name in [n for n in ids if n.endswith("-enonces.md")]:
        if len(set(ids[name])) != len(ids[name]):
            problems.append("%s: an exercise number is used twice" % name)
        for other in ("indices", "corrige"):
            twin = name.replace("enonces", other)
            if twin not in ids:
                problems.append("%s is missing" % twin)
            elif ids[twin] != ids[name]:
                odd = sorted(set(ids[twin]) ^ set(ids[name])) or ["same numbers, other order"]
                problems.append("%s and %s do not match: %s" % (name, twin, ", ".join(odd)))
    return problems, ids


def build(folder):
    folder = Path(folder).resolve()
    if ROOT not in folder.parents:
        sys.exit("%s is not inside the repository" % folder)
    paths = sorted(folder.glob("partie[0-9]*-*.md")) + sorted(folder.glob("solutions.md"))
    if not paths:
        sys.exit("no partie<N>-*.md or solutions.md in %s" % folder)
    sheets = {p: p.read_text(encoding="utf-8") for p in paths}
    problems, ids = check(sheets)
    sources = {}
    for path, text in sheets.items():
        warnings = io.StringIO()
        with contextlib.redirect_stderr(warnings):
            body = vm.md_to_typst(text, folder)
        problems += ["%s: %s" % (path.name, w) for w in warnings.getvalue().splitlines() if w.strip()]
        sources[path] = vm.typst_head() + body
    if problems:
        print("\n".join(problems))
        return 1
    images = ROOT / "build" / "homework" / folder.name
    images.mkdir(parents=True, exist_ok=True)
    for old in images.glob("*.png"):
        old.unlink()
    for path, source in sources.items():
        typ = images / (path.stem + ".typ")
        vm.compile_typst(source, path.with_suffix(".pdf"), typ_path=typ)
        subprocess.run(
            ["typst", "compile", "--root", str(ROOT), "--ppi", "90", str(typ), str(images / (path.stem + "-{p}.png"))],
            check=True)
        print("%s: %d page(s), %d exercise(s)" % (
            path.with_suffix(".pdf").name, len(list(images.glob(path.stem + "-*.png"))), len(ids[path.name])))
    print("page images:", images)
    return 0


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "read":
        sys.exit(read(sys.argv[2], sys.argv[3]))
    if len(sys.argv) == 3 and sys.argv[1] == "build":
        sys.exit(build(sys.argv[2]))
    sys.exit(__doc__)

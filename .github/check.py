#!/usr/bin/env python3
"""Checks the rules of CONTRIBUTING.md that a program can check, and writes the table in README.md.

Run in the top directory:

    python3 .github/check.py           check
    python3 .github/check.py --write   write the table in README.md, then check
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = "TetrationForum"
FIELDS = ["Theorem by", "Lean by", "Statement read by", "Wiki", "Forum"]
SECTIONS = ["What is proved", "What is not proved"]
START, END = "<!-- table: start -->", "<!-- table: end -->"
TEMPLATE = f"{ROOT}/Introduction"
failed = False


def report(kind, file, text):
    global failed
    failed |= kind == "error"
    print(f"::{kind} file={file}::{text}")


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8")
    return r.stdout if r.returncode == 0 else ""


def theorems(readme):
    """The names in the first column of the first table of 'What is proved'."""
    part = readme.partition("## What is proved\n")[2].partition("\n## ")[0]
    table = re.search(r"^\|.*(?:\n\|.*)*", part, re.M)
    rows = table.group().split("\n")[2:] if table else []
    return [m.group(1) for row in rows if (m := re.match(r"\|\s*`([^`]+)`", row))]


def main():
    lean = git("ls-files", "--cached", "--others", "--exclude-standard", "*.lean").split("\n")
    files = {}
    for f in filter(None, lean):
        if f.startswith(".github/") or not Path(f).exists():
            continue
        parts = f.split("/")
        if parts[0] != ROOT or len(parts) < 3:
            report("error", f, f"{f}: put Lean files into the folder of an entry, {ROOT}/YourEntry/")
            continue
        files.setdefault(parts[1], []).append(f)

    names = sorted(d.name for d in Path(ROOT).iterdir() if d.is_dir())
    uses = {n: set() for n in names}
    rows = []
    for n in names:
        folder, readme = f"{ROOT}/{n}", f"{ROOT}/{n}/README.md"
        if not re.fullmatch(r"[A-Z][A-Za-z0-9]*", n):
            report("error", folder, f"{n}: the name of an entry has only letters and digits, for example KneserUniqueness")
        source = ""
        for f in files.get(n, []):
            text = Path(f).read_text(encoding="utf-8")
            source += text
            if not re.search(r"^Authors: *\S", "\n".join(text.split("\n")[:10]), re.M):
                report("error", f, f"{f}: the line 'Authors: ...' is missing at the top. Copy the first lines of {TEMPLATE}/Tetration.lean")
            for other in re.findall(rf"^[a-z ]*import +(?:all +)?{ROOT}\.(\w+)", text, re.M):
                if other != n:
                    uses[n].add(other)
        if not Path(readme).exists():
            report("error", readme, f"{readme} is missing. Copy the one of {TEMPLATE}")
            continue
        text = Path(readme).read_text(encoding="utf-8")
        title = re.match(r"# +(.+)", text)
        if not title:
            report("error", readme, f"{readme}: the first line must be a title, '# ...'")
        field = {}
        for x in FIELDS:
            m = re.search(rf"^- \*\*{x}:\*\* *(\S.*)$", text, re.M)
            if not m:
                report("error", readme, f"{readme}: the line '- **{x}:** ...' is missing. Write – if there is nothing to say")
            field[x] = m.group(1).strip() if m else ""
        for s in SECTIONS:
            if f"\n## {s}\n" not in text:
                report("error", readme, f"{readme}: the section '## {s}' is missing")
        listed = theorems(text)
        if not listed:
            report("error", readme, f"{readme}: 'What is proved' needs a table with the names of the theorems in the first column")
        for t in listed:
            if not re.search(rf"\b(theorem|lemma|def|structure)\s+(\S+\.)?{re.escape(t.split('.')[-1])}(?![\w'.])", source):
                report("error", readme, f"{readme}: there is no theorem {t} in {folder}")
        for t in theorems(git("show", f"origin/main:{readme}")):
            if t not in listed:
                report("warning", readme, f"{readme}: {t} was listed before. Theorems that others may cite should stay")
        if not list(Path(folder, "text").glob("*.pdf")):
            report("notice", readme, f"{n}: a classical proof in the folder 'text', LaTeX and PDF, would help readers")
        rows.append((n, title.group(1) if title else n, field))

    for old in git("ls-tree", "-d", "--name-only", "origin/main", f"{ROOT}/").split():
        if not Path(old).is_dir():
            report("error", old, f"{old} exists on main. Entries are never renamed or removed, because others link to them")

    done = set()
    while ready := {n for n in names if n not in done and uses[n] & set(names) <= done}:
        done |= ready
    if rest := [n for n in names if n not in done]:
        report("error", ROOT, f"these entries use each other in a circle: {', '.join(rest)}. Put the new part into an entry of its own")

    table = ["| Entry | Theorem by | Lean by | Statement read by | Builds on | Wiki |", "|---|---|---|---|---|---|"]
    for n, title, field in rows:
        builds = ", ".join(f"[{u}]({ROOT}/{u}/README.md)" for u in sorted(uses[n])) or "–"
        table.append(f"| [**{n}**]({ROOT}/{n}/README.md): {title} | {field['Theorem by']} | {field['Lean by']} "
                     f"| {field['Statement read by']} | {builds} | {field['Wiki']} |")
    wanted = "\n".join([START, *table, END])
    readme = Path("README.md").read_text(encoding="utf-8")
    new = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda _: wanted, readme, flags=re.S)
    if START not in readme or END not in readme:
        report("error", "README.md", f"README.md: the lines {START} and {END} are missing")
    elif new != readme:
        if "--write" in sys.argv:
            Path("README.md").write_text(new, encoding="utf-8")
            print("README.md: table written")
        else:
            report("error", "README.md", "README.md: the table is not up to date. Run 'python3 .github/check.py --write', "
                   "or replace the table by the lines below")
            print("\n".join(table))
    if not failed:
        print(f"Everything is fine. Entries: {len(names)}")
    return failed


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

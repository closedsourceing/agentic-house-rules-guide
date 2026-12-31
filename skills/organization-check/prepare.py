"""Copies only approved documents into a new folder, so that an agent cannot read the others.

  python3 prepare.py approve ORGANIZATION      a person runs this, after reading the documents
  python3 prepare.py ORGANIZATION NEW_FOLDER   copies what is approved, still valid and unchanged

ORGANIZATION contains approved-documents.md, a table with: document (a link), owner, checked, valid until.
It can contain public/, with saved public pages.
"approve" writes a fingerprint of each document. If somebody changes the document later, it is left out.
"""
import datetime
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote

LIST = "approved-documents.md"
FINGERPRINTS = "fingerprints.json"
ROW = re.compile(r"^\|\s*\[[^\]]+\]\(([^)]+)\)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|\s*$")


def date(text: str) -> datetime.date | None:
    try:
        return datetime.date.fromisoformat(text.strip())
    except ValueError:
        return None


def fingerprint(document: Path) -> str:
    # Windows and git may change the line endings. That is not a change of the document.
    return hashlib.sha256(document.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def read_list(source: Path) -> list[tuple[str, re.Match | None]]:
    """Every line of the list, with its four cells if it names a document."""
    if not (source / LIST).is_file():
        raise FileNotFoundError(f"There is no {LIST} in {source}. Write this list first. An empty table is allowed.")
    return [(line, ROW.match(line)) for line in (source / LIST).read_text("utf-8").splitlines()]


def read_fingerprints(source: Path) -> dict:
    return json.loads((source / FINGERPRINTS).read_text("utf-8")) if (source / FINGERPRINTS).is_file() else {}


def exists(source: Path, name: str) -> bool:
    document = (source / name).resolve()
    return document.is_relative_to(source.resolve()) and document.is_file()


def approve(source: Path) -> dict[str, str]:
    """Remembers what each document looks like now. A changed document needs a new date of the check."""
    known, result, new = read_fingerprints(source), {}, {}
    for _, row in read_list(source):
        if not row:
            continue
        name, checked = unquote(row[1]), row[3].strip()
        if not exists(source, name):
            result[name] = "not found in this organization"
            continue
        now, before = {"checked": checked, "sha256": fingerprint(source / name)}, known.get(name)
        same_check = before and before["checked"] == checked and before["sha256"] != now["sha256"]
        new[name] = before if same_check else now
        result[name] = (f"changed since the check of {checked}. Read it again, and write the new date in the list"
                        if same_check else "")
    (source / FINGERPRINTS).write_text(json.dumps(new, indent=2, ensure_ascii=False) + "\n", "utf-8")
    return result


def why_not(source: Path, name: str, owner: str, checked: str, until: str, known: dict, today: datetime.date) -> str:
    """Empty if the document may be used. In doubt, it may not."""
    if not exists(source, name):
        return "not found in this organization"
    if not owner.strip():
        return "no owner"
    if not date(checked) or date(checked) > today:
        return "no valid date of the check"
    if not date(until):
        return "no valid end date"
    if date(until) < today:
        return f"only valid until {until.strip()}"
    if name not in known:
        return "no fingerprint, so nobody can see whether it changed"
    return "changed after it was approved" if known[name]["sha256"] != fingerprint(source / name) else ""


def prepare(source: Path, target: Path, today: datetime.date) -> dict[str, str]:
    """Returns every document of the list, with the reason if it was left out."""
    if target.exists():
        raise FileExistsError(f"{target} exists already. Use a new folder, so that nothing old stays in it.")
    lines, known, result = read_list(source), read_fingerprints(source), {}
    for line, row in lines:
        if row:
            name = unquote(row[1])
            result[name] = "listed twice" if name in result else why_not(source, name, row[2], row[3], row[4], known, today)
        elif line.startswith("|") and "](" in line:
            result[line] = "the row is not complete"
    kept = [line for line, row in lines if not result.get(unquote(row[1]) if row else line)]
    approved = [name for name, reason in result.items() if not reason]

    # A link in public/ could bring in a file that nobody approved.
    public = source / "public"
    pages = sorted(public.rglob("*")) if public.is_dir() else []
    links = [path for path in [public, *pages] if path.is_symlink()]
    result |= {path.relative_to(source).as_posix(): "a link, not a file" for path in links}
    pages = [] if public in links else [path for path in pages if path.is_file() and path not in links]

    target.mkdir(parents=True)
    for file in [*(source / name for name in approved), *pages]:
        copy = target / file.relative_to(source)
        copy.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(file, copy)
    left_out = [f"- {Path(name).name}: {reason}" for name, reason in result.items() if reason]
    kept += ["", "Left out:", "", *left_out] if left_out else []
    (target / LIST).write_text("\n".join(kept) + "\n", "utf-8")
    return result


def main(arguments: list[str]) -> int:
    if len(arguments) != 2:
        print(__doc__)
        return 2
    first, second = arguments
    try:
        done = "approved" if first == "approve" else "copied"
        result = approve(Path(second)) if first == "approve" else prepare(Path(first), Path(second), datetime.date.today())
    except (FileNotFoundError, FileExistsError) as error:
        print(error, file=sys.stderr)
        return 1
    for name, reason in result.items():
        print(f"{'left out: ' if reason else done + ': '}{name}{', ' + reason if reason else ''}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

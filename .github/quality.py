"""Quality checks for this repository. Settings are in quality.json.

  python3 .github/quality.py                    all checks that need no network
  python3 .github/quality.py changed BASE       did code change without its page? (compares with a commit)
  python3 .github/quality.py signals BASE       what a person should look at closely. It never fails
  python3 .github/quality.py weekly             old facts and dead external links
  python3 .github/quality.py seal FILE VERSION  records a new version of an agent file, after testing it
"""
import datetime
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINK = re.compile(r"\]\(([^)\s]+)\)")
SITE_LINK = re.compile(r'(?:href|src)="([^"]+)"|url\(([\w./-]+)\)')
ON_GITHUB = re.compile(r"https://github\.com/[\w-]+/[\w-]+/blob/main/(.+)")
CODE = re.compile(r"```.*?```", re.DOTALL)
VERSION = re.compile(r"\d+\.\d+\.\d+")
EMAIL = re.compile(r"[\w.%+-]+@(?:[\w-]+\.)+[A-Za-z]{2,}")
INVENTED = re.compile(r"[@.](?:example\.(?:com|net|org)|example|invalid|test)$")
SECRET = re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY|\bgh[pousr]_\w{30,}|\bgithub_pat_\w{30,}|\bsk-ant-[\w-]{20,}|\bAKIA[0-9A-Z]{16}\b")
SOON = 14  # days before a limit
EXCUSE = re.compile(r"^Docs-not-needed: (\S+\.md): \S+", re.MULTILINE)


def settings(root: Path) -> dict:
    return json.loads((root / "quality.json").read_text("utf-8"))


def pages(root: Path) -> list[Path]:
    return sorted(p for p in root.rglob("*.md") if not {"node_modules", "bin", "obj"} & set(p.parts))


def links(page: Path) -> list[str]:
    return LINK.findall(CODE.sub("", page.read_text("utf-8")))


def is_external(link: str) -> bool:
    return link.startswith(("http://", "https://", "mailto:"))


def anchors(page: Path) -> set[str]:
    headings = re.findall(r"^#+ (.+)$", CODE.sub("", page.read_text("utf-8")), re.MULTILINE)
    return {re.sub(r"[^\w\- ]", "", h.lower()).replace(" ", "-") for h in headings}


def number(version: str) -> tuple[int, ...]:
    return tuple(map(int, version.split(".")))


def check_links(root: Path) -> list[str]:
    """Every internal link leads to a file and a heading that exist."""
    errors = []
    for page in pages(root):
        for link in filter(lambda l: not is_external(l), links(page)):
            path, _, anchor = link.partition("#")
            target = (page.parent / path).resolve() if path else page
            name = f"{page.relative_to(root)}: {link}"
            if not target.exists():
                errors.append(f"{name} (file not found)")
            elif target.is_dir() and (target / "README.md").exists():
                errors.append(f"{name} (link to README.md, so that Obsidian can follow it)")
            elif anchor and target.suffix == ".md" and anchor not in anchors(target):
                errors.append(f"{name} (heading not found)")
    return errors


def check_site(root: Path) -> list[str]:
    """Every link of the website leads to a file and a heading that exist here, or to an address outside."""
    errors = []
    site = root / "site/index.html"
    text = site.read_text("utf-8")
    for link in sorted({a or b for a, b in SITE_LINK.findall(text)}):
        on_github = ON_GITHUB.fullmatch(link)
        if not on_github and is_external(link) or link.startswith("data:"):
            continue
        path, _, anchor = (on_github[1] if on_github else link).partition("#")
        target = (root if on_github else site.parent) / path if path else site
        if not target.is_file():
            errors.append(f"site/index.html: {link} (file not found)")
        elif anchor and (anchor not in anchors(target) if target.suffix == ".md" else f'id="{anchor}"' not in text):
            errors.append(f"site/index.html: {link} (heading not found)")
    return errors


def check_graph(root: Path) -> list[str]:
    """Every page can be reached from the README. The knowledge graph has no islands."""
    reached, waiting = set(), [root / "README.md"]
    while waiting:
        page = waiting.pop()
        if page in reached or page.suffix != ".md" or not page.is_file():
            continue
        reached.add(page)
        waiting += [(page.parent / link.partition("#")[0]).resolve() for link in links(page) if not is_external(link)]
    ignored = {root / path for path in settings(root)["not_in_graph"]}
    return [f"{page.relative_to(root)}: no page links to it" for page in pages(root) if page not in reached | ignored]


def check_agent_files(root: Path) -> list[str]:
    """An agent file cannot change without a new version. Its fingerprint would not match."""
    errors = []
    for entry in settings(root)["agent_files"]:
        text = (root / entry["path"]).read_text("utf-8")
        if hashlib.sha256(text.encode()).hexdigest() != entry["sha256"]:
            errors.append(f"{entry['path']}: changed since version {entry['version']}. Run its tests, then: "
                          f"python3 .github/quality.py seal {entry['path']} NEW_VERSION")
        if (lines := len(text.splitlines())) > entry["max_lines"]:
            errors.append(f"{entry['path']}: {lines} lines, the limit is {entry['max_lines']}")
        if entry.get("check_paths"):
            for path in re.findall(r"`([\w./-]+/|[\w./-]+\.(?:md|json|py))`", text):
                if not (root / path).exists() and not list(root.rglob(path.rstrip("/"))):
                    errors.append(f"{entry['path']}: names {path}, which does not exist")
    return errors


def check_versions(root: Path, tag: str = "") -> list[str]:
    """The changelog has valid versions, the newest first. A release tag matches the newest one."""
    found = re.findall(r"^## (\S+) - (\d{4}-\d{2}-\d{2})$", (root / "CHANGELOG.md").read_text("utf-8"), re.MULTILINE)
    if not found or not all(VERSION.fullmatch(version) for version, _ in found):
        return ["CHANGELOG.md: needs headings like '## 1.2.0 - 2027-01-31'"]
    versions = [number(version) for version, _ in found]
    errors = [] if versions == sorted(set(versions), reverse=True) else ["CHANGELOG.md: the newest version must come first"]
    if tag and tag != f"v{found[0][0]}":
        errors.append(f"Tag {tag} does not match the newest version {found[0][0]} in CHANGELOG.md")
    return errors


def check_lessons(root: Path) -> list[str]:
    """Every lesson names the test that catches the mistake now, or admits that there is none."""
    rows = [[cell.strip() for cell in line.strip("|").split("|")]
            for line in (root / "LESSONS.md").read_text("utf-8").splitlines() if re.match(r"\| \d{4}-", line)]
    errors = [] if rows else ["LESSONS.md: has no lessons in the expected form"]
    for date, mistake, *_, caught_by in rows:
        if caught_by == "No check yet":
            continue
        proof = re.fullmatch(r"\[[^\]]+\]\(([^)]+)\) `([^`]+)`", caught_by)
        if not proof:
            errors.append(f"LESSONS.md: '{mistake}' needs a link to a test and its name, or 'No check yet'")
        elif not (root / proof[1]).is_file() or proof[2] not in (root / proof[1]).read_text("utf-8"):
            errors.append(f"LESSONS.md: '{mistake}' names {proof[2]} in {proof[1]}, which does not exist")
    return errors


def check_numbers(root: Path) -> list[str]:
    """A number on a page matches the data it was counted from."""
    errors = []
    for rule in settings(root)["numbers"]:
        items = json.loads((root / rule["data"]).read_text("utf-8"))
        actual = sum(all(item[key] in values for key, values in rule.get("where", {}).items()) for item in items)
        pattern = re.escape(rule["text"]).replace(r"\{\}", r"(\d+)")
        found = re.findall(pattern, (root / rule["page"]).read_text("utf-8"))
        if not found:
            errors.append(f"{rule['page']}: the text '{rule['text']}' is gone. Update it in quality.json")
        errors += [f"{rule['page']}: '{rule['text']}' says {number}, but the data has {actual}"
                   for number in found if int(number) != actual]
    return errors


def check_private(root: Path) -> list[str]:
    """No credentials, and no e-mail addresses except invented ones. The report never repeats what it found."""
    errors = []
    for path in sorted(p for p in root.rglob("*") if p.is_file() and not {".git", "node_modules", "bin", "obj"} & set(p.parts)):
        for line, text in enumerate(path.read_bytes().decode("utf-8", "ignore").splitlines(), 1):
            if SECRET.search(text):
                errors.append(f"{path.relative_to(root)}: line {line} looks like a credential. Revoke it first, then remove it")
            if any(not INVENTED.search(address) for address in EMAIL.findall(text)):
                errors.append(f"{path.relative_to(root)}: line {line} has an e-mail address. Use one that ends in example.com")
    return errors


def check_settings(root: Path) -> list[str]:
    """Everything that quality.json names exists. Otherwise a rename would switch a check off."""
    config = settings(root)
    named = list(config["facts"]) + config["evidence"] + config["not_in_graph"] + [entry["path"] for entry in config["agent_files"]]
    for rule in config["describes"]:
        named += [rule["page"], *rule["code"]]
    for rule in config["numbers"]:
        named += [rule["page"], rule["data"]]
    return [f"quality.json: {path} does not exist" for path in named if not (root / path).exists()]


def check_changed(root: Path, changed: list[str], messages: str) -> list[str]:
    """Code changed, so the page that describes it must change too, or somebody says why not, for each page."""
    excused = set(EXCUSE.findall(messages))
    return [f"{rule['page']}: describes code that changed ({', '.join(hits[:3])}). Update the page, "
            f"or add a line 'Docs-not-needed: {rule['page']}: reason' to the commit message"
            for rule in settings(root)["describes"]
            if (hits := [path for path in changed if path.startswith(tuple(rule["code"])) and path != rule["page"]])
            and rule["page"] not in excused | set(changed)]


def loosened(before: dict, after: dict) -> list[str]:
    """What the settings in quality.json check less strictly than before."""
    found = []
    for part, limit in (("facts", "valid_days"), ("agent_files", "max_lines")):
        old, new = ({e["path"]: e for e in c[part]} if part == "agent_files" else c[part] for c in (before, after))
        found += [f"{name} is no longer in {part}" for name in old if name not in new]
        found += [f"{limit} of {name} went from {old[name][limit]} to {new[name][limit]}"
                  for name in old if name in new and new[name][limit] > old[name][limit]]
    pairs = [{(rule["page"], code) for rule in config["describes"] for code in rule["code"]} for config in (before, after)]
    found += [f"{page} no longer describes {code}" for page, code in sorted(pairs[0] - pairs[1])]
    found += [f"the number in '{rule['text']}' is no longer checked" for rule in before["numbers"] if rule not in after["numbers"]]
    found += [f"{path} no longer counts as evidence" for path in before.get("evidence", []) if path not in after["evidence"]]
    found += [f"{path} may now be a page that nobody links to" for path in after["not_in_graph"] if path not in before["not_in_graph"]]
    return [f"quality.json: {text}" for text in found]


def signals(root: Path, removed: dict[str, int], before: dict) -> list[str]:
    """Changes that are allowed, but that a tired reviewer should not miss. "removed" has every changed file."""
    config = settings(root)
    found = [f"{path}: old lines removed or changed: {count}. Is this test, check or recorded result weaker now?"
             for path, count in removed.items() if count and path.startswith(tuple(config["evidence"]))]
    found += sorted({f"{rule['data']}: changed together with the number on {rule['page']}. The check cannot see whether both are wrong"
                     for rule in config["numbers"] if rule["data"] in removed and rule["page"] in removed})
    return found + loosened(before, config)


def facts_soon(root: Path, today: datetime.date) -> list[str]:
    """Facts that are still valid, but not for long."""
    left = {page: fact["valid_days"] - (today - datetime.date.fromisoformat(fact["checked"])).days
            for page, fact in settings(root)["facts"].items()}
    return [f"{page}: check it again within {days} days" for page, days in left.items() if 0 <= days <= SOON]


def show(found: list[str]) -> None:
    """A signal is a yellow note at the pull request, and a line in the summary of the run."""
    mark = "::warning title=Look closely::" if os.environ.get("GITHUB_ACTIONS") else "Look closely: "
    print("\n".join(mark + text for text in found) or "No signals.")
    if found and (summary := os.environ.get("GITHUB_STEP_SUMMARY")):
        with open(summary, "a", encoding="utf-8") as file:
            file.write("## Look closely\n\n" + "".join(f"- {text}\n" for text in found))


def check_facts(root: Path, today: datetime.date) -> list[str]:
    """Facts that age were checked recently enough."""
    errors = []
    for page, fact in settings(root)["facts"].items():
        age = (today - datetime.date.fromisoformat(fact["checked"])).days
        if age > fact["valid_days"]:
            task = fact.get("task", "Check the facts")
            errors.append(f"{page}: checked {age} days ago, the limit is {fact['valid_days']}. "
                          f"{task}, and change the date in quality.json")
    return errors


def check_external(root: Path) -> list[str]:
    """External pages still exist. A page that only refuses robots is not an error."""
    errors = []
    for link in sorted({l.partition("#")[0] for page in pages(root) for l in links(page) if l.startswith("http")}):
        request = urllib.request.Request(link, headers={"User-Agent": "Mozilla/5.0 (link check)"})
        try:
            urllib.request.urlopen(request, timeout=20).close()
        except urllib.error.HTTPError as error:
            if error.code in (404, 410):
                errors.append(f"{link}: {error.code}")
        except (urllib.error.URLError, TimeoutError) as error:
            errors.append(f"{link}: {error}")
    return errors


def seal(root: Path, path: str, version: str) -> list[str]:
    config = settings(root)
    entry = next((e for e in config["agent_files"] if e["path"] == path), None)
    if entry is None:
        return [f"{path} is not an agent file in quality.json"]
    if not VERSION.fullmatch(version) or number(version) <= number(entry["version"]):
        return [f"{version} must be higher than {entry['version']}"]
    entry |= {"version": version, "sha256": hashlib.sha256((root / path).read_bytes()).hexdigest()}
    (root / "quality.json").write_text(json.dumps(config, indent=2, ensure_ascii=False) + "\n", "utf-8")
    print(f"{path} is now version {version}. Write in quality.json how you tested it.")
    return []


def git(*arguments: str) -> str:
    return subprocess.run(["git", "-C", str(ROOT), *arguments], check=True, capture_output=True, text=True).stdout


def main(arguments: list[str]) -> int:
    match arguments:
        case []:
            tag = os.environ.get("GITHUB_REF_NAME", "") if os.environ.get("GITHUB_REF_TYPE") == "tag" else ""
            errors = check_settings(ROOT) or (check_links(ROOT) + check_site(ROOT) + check_graph(ROOT) + check_agent_files(ROOT)
                                              + check_versions(ROOT, tag) + check_lessons(ROOT) + check_numbers(ROOT)
                                              + check_private(ROOT))
        case ["changed", base]:
            errors = check_changed(ROOT, git("diff", "--name-only", f"{base}...HEAD").splitlines(), git("log", "--format=%B", f"{base}..HEAD"))
        case ["signals", base]:
            start = git("merge-base", base, "HEAD").strip()
            rows = [line.split("\t") for line in git("diff", "--numstat", "--no-renames", start, "HEAD").splitlines()]
            # Git counts no lines in a binary file, so any change of it counts as one.
            removed = {path: 1 if old == "-" else int(old) for _, old, path in rows}
            show(signals(ROOT, removed, json.loads(git("show", f"{start}:quality.json"))))
            return 0
        case ["weekly"]:
            show(facts_soon(ROOT, datetime.date.today()))
            errors = check_facts(ROOT, datetime.date.today()) + check_external(ROOT)
        case ["seal", path, version]:
            errors = seal(ROOT, path, version)
        case _:
            print(__doc__)
            return 2
    print("\n".join(errors) or "Everything is in order.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

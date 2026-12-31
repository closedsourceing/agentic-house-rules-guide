"""Compares the numbers and quotes of a report with the files that the report names as its source.

  python3 check_report.py REPORT FOLDER      FOLDER is the one that the agent has read

It needs no AI and changes nothing. It says "look here", not "this is wrong": a sum is in no file either.
It cannot see whether a sentence is true, or whether the number means the same thing in the source.
"""
import re
import sys
from pathlib import Path

NUMBER = re.compile(r"(?<![\w.,])(\d+(?:[.,]\d+)*)(?:\s?(millionen|milliarden|million|mio|mrd|billion|bn|mn|m|k)\b(?!²))?", re.IGNORECASE)
SCALE = {"k": 1e3, "m": 1e6, "mn": 1e6, "mio": 1e6, "million": 1e6, "millionen": 1e6, "mrd": 1e9, "milliarden": 1e9, "bn": 1e9, "billion": 1e9}
BRACKETS = re.compile(r"\(([^()]*)\)|\[([^\[\]]*)\]|`([^`]*)`")
QUOTE = re.compile(r'"([^"\n]+)"|[“„]([^“”"\n]+)[“”]')
ABOUT = re.compile(r"(?:\b(?:about|around|roughly|nearly|almost|over|ca\.?|rund|knapp|über)|~)\s*[€$]?\s*$", re.IGNORECASE)
FILE = re.compile(r"[\w./-]+\.(?:md|txt)\b")
PAGE = re.compile(r"\b(?:pp?\.|pages?) ?\d+(?:(?:\s?[-–,]\s?| and )\d+)*", re.IGNORECASE)
# Only these parts say how it is today. The others suggest tests with numbers of their own.
FACTS = ("The organization", "Today, without AI", "Your story", "Where you stand", "The gap I see", "What else I saw")


def readings(text: str) -> set[float]:
    """1.237 is a thousand in German and a little more than one in English. So both count."""
    if re.fullmatch(r"\d{1,3}([.,]\d{3})+", text):
        found = {float(re.sub(r"[.,]", "", text))}
        return found | {float(text.replace(",", "."))} if len(re.findall(r"[.,]", text)) == 1 else found
    if len(re.findall(r"[.,]", text)) <= 1:
        return {float(text.replace(",", "."))}
    if whole := re.fullmatch(r"(\d{1,3}(?:([.,])\d{3})(?:\2\d{3})*)[.,](\d+)", text):
        return {float(re.sub(r"[.,]", "", whole[1]) + "." + whole[3])}
    return {float(part) for part in re.split(r"[.,]", text)}  # a date such as 25.08.2026


def numbers(text: str) -> list[tuple[str, set[float], float]]:
    """Every number: as written, its possible values, and how much rounding is allowed."""
    found = []
    text = PAGE.sub(" ", FILE.sub(" ", text))
    for match in NUMBER.finditer(text):
        written, scale = match[1], SCALE.get((match[2] or "").lower(), 1)
        values = {value * scale for value in readings(written)}
        if scale > 1:
            digits = len(re.split(r"[.,]", written)[-1]) if re.search(r"[.,]", written) else 0
            found.append((match[0].strip(), values, scale * 10 ** -digits / 2))
        elif len(written) > 1:  # a single digit is in almost every file, so it proves nothing
            zeros = len(written) - len(written.rstrip("0,."))
            if zeros and max(values) >= 100 and ABOUT.search(text[:match.start()]):
                found.append((written, {max(values)}, 10 ** written[-zeros:].count("0") / 2))
            else:
                found.append((written, values, 0))
    return found


def contains(source: str, values: set[float], rounding: float) -> bool:
    known = set()
    for match in NUMBER.finditer(source):
        plain = readings(match[1])
        known |= plain | {value * SCALE.get((match[2] or "").lower(), 1) for value in plain}
    if rounding >= 500:  # "412.6 million" can stand in a table in thousands or millions, as 412.563 or 412,6
        known |= {value * unit for value in known for unit in (1e3, 1e6)}
    return any(abs(value - other) <= rounding + 1e-9 * max(1, value) for value in values for other in known)


def named(text: str, files: dict[str, str], whole: bool = False) -> tuple[set[str], set[str]]:
    """The files that a piece of text names, and names that do not exist. "annual report" means annual-report.md."""
    found, missing = set(), set()
    for name in FILE.findall(text):
        hits = {path for path in files if path == name or path.endswith("/" + name.lstrip("./"))}
        found |= hits
        missing |= set() if hits else {name}
    if whole:
        plain = FILE.sub(" ", text).lower()
        plain = re.sub("[-_]", " ", plain)
        found |= {path for path in files if re.search(rf"\b{re.escape(short(path))}\b", plain)}
        if page := re.search(r"(\w+) (?:pp?\.|pages?) ?\d", plain):  # "annual p. 13" and "report page 22"
            hits = {path for path in files if page[1] in short(path).split()}
            found |= hits if len(hits) == 1 else set()
    return found, missing


def short(path: str) -> str:
    """annual-report-2023-24.md is "annual report" in a sentence."""
    words = re.split(r"[-_ ]+", Path(path).stem.lower())
    return " ".join([word for word in words if not re.fullmatch(r"[\d.]+", word)] or words)


def missing_words(quote: str, files: dict[str, str]) -> list[str]:
    """Words of a quote that are in no file. The order is not checked, because columns of a PDF mix the lines."""
    known = {word for text in files.values() for word in re.findall(r"\w+-?", text.replace("\u00ad", "").lower())}
    known |= {word.rstrip("-") for word in known}
    return [word for word in re.findall(r"\w+", quote.replace("\u00ad", "").lower()) if word not in known
            and not any(word[:cut] + "-" in known and word[cut:] in known for cut in range(2, len(word) - 1))]


def pieces(line: str, files: dict[str, str]) -> list[tuple[str, set[str], set[str]]]:
    """Cuts a line after each source, so that each number belongs to the source that follows it."""
    if line.startswith("|"):
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        return [(" ".join(cells[:-1]), *named(cells[-1], files, whole=True))]
    result, start = [], 0
    for match in BRACKETS.finditer(line):
        inside = match[1] or match[2] or match[3] or ""
        found, missing = named(inside, files, whole=True)
        if not found and not missing and PAGE.match(inside.strip()) and result:
            # The sentence may name it, "in the annual report (p. 17)". Otherwise it is the same source as before.
            found = named(line[start:match.start()], files, whole=True)[0] | result[-1][1]
        if found or missing:
            result.append((line[start:match.end()], found, missing))
            start = match.end()
    return [*result, (line[start:], set(), set())]


def check(report: str, files: dict[str, str]) -> tuple[list[str], int]:
    """What a person should look at, and how many numbers were compared with a source."""
    result, inexact, part, compared = [], [], "", 0
    for line in report.splitlines():
        if line.startswith("#"):
            part = line.strip("# ").strip() if line.startswith("##") else ""  # the lines under the title are no claims
            continue
        if not part or set(line) <= set("|-: "):
            continue
        for match in QUOTE.finditer(line):
            quote = match[1] or match[2]
            if missing_words(quote, files):
                inexact.append(f'"{quote}"')
        for text, sources, missing in pieces(line, files):
            result += [f"{part}: names {name}, which is not in the folder" for name in sorted(missing)]
            if not sources and part not in FACTS:
                continue
            for written, values, rounding in numbers(text):
                compared += bool(sources)
                if any(contains(files[path], values, rounding) for path in sources):
                    continue
                other = sorted(path for path in files if contains(files[path], values, rounding))
                if sources and other:
                    result.append(f"{part}: {written} is not in {', '.join(sorted(sources))}, but in {', '.join(other[:3])}")
                elif not other:
                    result.append(f"{part}: {written} is in no file. Is it a calculation?")
    if inexact:
        result.append(f"Quotes with words that are in no file, invented or translated: {', '.join(dict.fromkeys(inexact))}")
    return list(dict.fromkeys(result)), compared


def read(folder: Path) -> dict[str, str]:
    """What the agent could read, without hidden folders such as .claude."""
    paths = [path for path in sorted(folder.rglob("*")) if path.suffix in (".md", ".txt") and path.is_file()]
    return {path.relative_to(folder).as_posix(): path.read_text("utf-8") for path in paths
            if not any(part.startswith(".") for part in path.relative_to(folder).parts)}


def main(arguments: list[str]) -> int:
    if len(arguments) != 2:
        print(__doc__)
        return 2
    report, folder = map(Path, arguments)
    files = {name: text for name, text in read(folder).items() if (folder / name).resolve() != report.resolve()}
    if not files:
        print(f"There are no documents in {folder}.")
        return 2
    found, compared = check(report.read_text("utf-8"), files)
    print("\n".join(found + [f"{compared} numbers compared with their source, {len(found)} places to look at."]))
    if not compared:
        print("Nothing was compared, so this says nothing about the report. Does it name its files in brackets?")
    return 1 if found or not compared else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

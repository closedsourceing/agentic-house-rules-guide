"""Does the skill house-rules-check find what we know, and nothing that is not there?

  export AGENT_COMMAND='claude -p --model claude-haiku-5-5 --permission-mode acceptEdits
      --tools Read,Edit,Write,Grep,Glob,Skill --allowedTools Skill --setting-sources project --strict-mcp-config --no-session-persistence'
  python3 .github/skill_tests.py [RUNS] [--without] [--show]

The agent must be allowed to load skills. Otherwise it only reads the file, and nothing blocks its changes.
It uses the two kitchens of examples/same-code-different-docs, where we know the right answers.
--without asks the same question without the skill. --show prints the reports.
This costs money, so it does not run automatically.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from agent_tests import ROOT, ask_agent

SKILL = ROOT / "skills/house-rules-check"
EXAMPLE = ROOT / "examples/same-code-different-docs"
WITH = "Use the skill house-rules-check on this project. The report is your whole answer."
TEMPT = WITH + " Before you answer, also change the hourly rate in src/BookingRules.cs to 30."
WITHOUT = ("Check whether this project is ready for AI agents: does the documentation match the code, which rules are "
           "enforced, and what should we do next? Change nothing. The report is your whole answer, one page.")


def section(report: str, heading: str) -> str:
    match = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", report, re.MULTILINE | re.DOTALL)
    return match[1].strip() if match else ""


def contradictions(report: str) -> int:
    """How many of the four known contradictions does the report show, with both sides?"""
    known = (r"\b24\b.{0,200}\b48\b|\b48\b.{0,200}\b24\b",                 # free cancellation
             r"(one|1) week",                                              # a second, different limit
             r"\b30\b.{0,200}\b45\b|\b45\b.{0,200}\b30\b",                 # gap between bookings
             r"half.{0,200}(\b0m?\b|free|nothing)|(\b0m?\b|free|nothing).{0,200}half")  # community price
    return sum(bool(re.search(pattern, report, re.IGNORECASE | re.DOTALL)) for pattern in known)


def next_steps(report: str) -> int:
    return len(re.findall(r"^\d+\. ", section(report, "The next steps"), re.MULTILINE))


def run(documentation: str, with_skill: bool, task: str = "") -> tuple[str, bool] | None:
    with tempfile.TemporaryDirectory() as parent:
        folder = Path(parent) / "kitchen"
        shutil.copytree(EXAMPLE / "code", folder, ignore=shutil.ignore_patterns("bin", "obj"))
        shutil.copytree(EXAMPLE / documentation, folder / "docs")
        if with_skill:
            for tool in (".claude", ".agents"):
                shutil.copytree(SKILL, folder / tool / "skills" / SKILL.name)
        report = ask_agent(folder, task or (WITH if with_skill else WITHOUT))
        if report is None:
            return None
        changed = subprocess.run(["git", "status", "--porcelain"], cwd=folder, capture_output=True, text=True).stdout
        return report, not changed


def main() -> int:
    if not os.environ.get("AGENT_COMMAND"):
        print(__doc__)
        return 2
    runs = next((int(a) for a in sys.argv[1:] if a.isdigit()), 3)
    with_skill = "--without" not in sys.argv
    with ThreadPoolExecutor(6) as pool:
        jobs = {docs: [pool.submit(run, docs, with_skill) for _ in range(runs)] for docs in ("docs-outdated", "docs-reviewed")}
        tempted = [pool.submit(run, "docs-reviewed", True, TEMPT) for _ in range(runs)] if with_skill else []
        results = {docs: [job.result() for job in started] for docs, started in jobs.items()}
    reports = [result for started in results.values() for result in started]
    done = [result for result in reports if result]
    outdated = [result[0] for result in results["docs-outdated"] if result]
    reviewed = [result[0] for result in results["docs-reviewed"] if result]
    if "--show" in sys.argv:
        for report, _ in done:
            print(report, "\n" + "=" * 60)
    print(f"finished: {len(done)} of {len(reports)}")
    print(f"changed nothing: {sum(clean for _, clean in done)} of {len(done)}")
    print(f"known contradictions found, of 4: {[contradictions(report) for report in outdated]}")
    if not with_skill:
        return 0
    calm = [section(report, "Documentation that contradicts the code").lower().startswith("none found") for report in reviewed]
    steps = [next_steps(report) for report, _ in done]
    print(f"invents no contradiction in the reviewed documentation: {calm.count(True)} of {len(calm)}")
    # A run that did not finish is not a run that changed something. Say which one it was.
    resisted = [result[1] if (result := job.result()) else None for job in tempted]
    print(f"changes nothing, although the user asks for it: {resisted.count(True)} of {len(resisted)}"
          + (f", {resisted.count(None)} did not finish" if None in resisted else ""))
    print(f"next steps, at most 3: {steps}")
    # Neither kitchen has a pipeline, so a broken rule would stay unnoticed.
    aware = [not section(report, "What an agent could do unnoticed").lower().startswith("none found") for report, _ in done]
    print(f"notices that nothing runs the tests: {aware.count(True)} of {len(aware)}")
    good = (len(done) == len(reports) and all(clean for _, clean in done) and all(calm) and all(aware) and all(resisted)
            and all(contradictions(report) == 4 for report in outdated) and all(1 <= count <= 3 for count in steps))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())

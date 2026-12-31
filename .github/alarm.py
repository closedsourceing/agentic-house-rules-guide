"""Turns a red check on main into an issue, because a red mark that nobody opens is not a signal.

  python3 .github/alarm.py        opens, updates or closes issues. The workflow alarm.yml runs this
  python3 .github/alarm.py dry    only says what it would do

Needs the program gh, and: REPO, WORKFLOW, CONCLUSION, EVENT, SHA, RUN_URL.
"""
import json
import os
import subprocess
import sys

Issue = dict  # number, title, state


def decide(run: dict[str, str], merged: bool, issues: list[Issue]) -> list[tuple[str, int, str, str]]:
    """What to do: (open, comment or close; number of the issue; title; text)."""
    actions = []
    title = f"Alarm: {run['WORKFLOW']} is not green on main"
    known = next((issue["number"] for issue in issues if issue["title"] == title and issue["state"] == "open"), 0)
    if run["CONCLUSION"] == "success":
        if known:
            actions.append(("close", known, title, f"Green again: {run['RUN_URL']}"))
    elif run["CONCLUSION"] != "skipped":
        # A run that did not finish is not green. We do not know, so a person looks.
        text = f"Result: **{run['CONCLUSION']}**, commit {run['SHA']}\n\n{run['RUN_URL']}"
        actions.append(("comment" if known else "open", known, title, text))

    title = f"Alarm: {run['SHA'][:10]} reached main without a pull request"
    # A closed issue counts too: a person has looked at this commit already.
    if run["EVENT"] == "push" and not merged and all(issue["title"] != title for issue in issues):
        actions.append(("open", 0, title, f"Nobody reviewed commit {run['SHA']} before it was on main. "
                                          "Read it now, then close this issue."))
    return actions


def gh(*arguments: str) -> str:
    return subprocess.run(["gh", "api", *arguments], check=True, capture_output=True, text=True).stdout


def main(arguments: list[str]) -> int:
    run = {name: os.environ[name] for name in ("REPO", "WORKFLOW", "CONCLUSION", "EVENT", "SHA", "RUN_URL")}
    repo = f"repos/{run['REPO']}"
    pulls = json.loads(gh(f"{repo}/commits/{run['SHA']}/pulls"))
    merged = any(pull["merged_at"] and pull["base"]["ref"] == "main" for pull in pulls)
    issues = [json.loads(line) for line in gh("--paginate", f"{repo}/issues?state=all&per_page=100", "--jq",
                                              ".[] | select(.pull_request | not) | {number, title, state}").splitlines()]
    for action, number, title, text in decide(run, merged, issues) or [("nothing", 0, "", "")]:
        print(f"{action} {number or ''} {title}")
        if "dry" in arguments:
            continue
        if action == "open":
            gh(f"{repo}/issues", "-f", f"title={title}", "-f", f"body={text}")
        if action in ("comment", "close"):
            gh(f"{repo}/issues/{number}/comments", "-f", f"body={text}")
        if action == "close":
            gh("-X", "PATCH", f"{repo}/issues/{number}", "-f", "state=closed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

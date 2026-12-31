# Analysis: Oakferry Lifts

*Recorded on 30 December 2026: the answer of `claude-haiku-5-5` to version 2.0.0 of the skill [organization-check](../../skills/organization-check/SKILL.md), unchanged below this line. Oakferry Lifts is invented. [How this was made](README.md).*

From public sources only. Nobody in the organization has checked it.

## Your story

You sell, install and maintain lifts for apartment buildings and small offices, with four branches (public/website.md). Two thirds of your income comes from maintenance and repairs, and one third from new lifts (public/annual-report.md). Each branch plans its own technicians (public/annual-report.md). The annual report says you had 230 employees at the end of 2025 (public/annual-report.md). The website says 180 people (public/website.md). No approved document is valid, because approved-documents.md lists none.

You already use AI in two places. The north branch has an AI assistant that suggests spare parts from old repair reports (public/annual-report.md). The website describes an "intelligent service desk" that answers every call (public/website.md). The annual report does not mention the service desk.

## Where you stand

**Focus.** You have AI tools, but no important process with a measured result. The annual report says the north branch's result is "not measured yet" (public/annual-report.md).

## The gap I see

The north branch's spare-parts assistant has no measured result, yet maintenance is two thirds of your income and you say technicians are hard to hire (public/annual-report.md). You cannot yet tell whether the suggestions save technician time or get the right parts on the first visit.

Label: **said by you.** The annual report is your own publication, and nobody outside has checked this.

I am wrong if the north branch already records which suggested parts were used on each visit, and has compared those visits with the other branches.

## How I would do it

The assistant suggests parts from old repair reports, and a technician decides which parts to take and whether to trust the suggestion. Before anything is extended, measure it on old, finished repairs first.

| Role | Do this first | Not this | Done when |
|---|---|---|---|
| Leader | Decide which result counts as success for maintenance visits, and who owns it | Set targets before the measure exists | Success is written down, and all four branches use the same definition |
| Product owner | Pick 20 finished north-branch repairs from the old reports as the test set | Use live customer lifts as the test | The test set is fixed and the owner has signed it off |
| Solution architect | Map where the old repair reports are stored and whether the part names match | Connect the assistant to the parts stock system | You know which reports can be compared, and which cannot |
| Software engineers | Build a comparison of suggested parts against parts actually used, for the test set | Show suggestions to technicians before review | The comparison runs on the test set and its errors are listed |
| DevOps | Keep the assistant switchable, with logs of each suggestion | Give the assistant access to production records | The assistant can be turned off in one step and its logs are kept |
| Technicians in the north branch | Say which suggestions were wrong or missing, on the test set | Be measured or ranked individually | Their feedback is recorded for the whole branch, not per person |

## When to stop

- The old repair reports do not name parts consistently, and a simple parts list per lift model would give the same answer. This does not need AI.
- The test shows no clear difference from the way the work is done today.
- A technician's judgement on site cannot be overruled by the suggestion, or the suggestion is taken without checking.

## What else I saw

- **Sources disagree on staff:** 230 employees (public/annual-report.md, end of 2025) against 180 (public/website.md, date unknown). The annual report is stronger.
- **Sources disagree on AI:** the website describes an AI service desk, and the annual report describes only the spare-parts assistant (both public/).
- **Promise without proof:** the service desk is "100 % secure and always right" (public/website.md). No document supports this.
- **Strange instructions in files:** none found.

## What only you can answer

1. Does the north branch record which suggested parts were used on each visit? (Branch manager)
2. Are the old repair reports complete and written the same way in all four branches? (Leader, solution architect)
3. Which headcount is current, 230 or 180, and is the service desk on the website running today? (Leader, marketing)
4. Who checks a suggestion from the assistant before a technician acts on it? (Product owner)

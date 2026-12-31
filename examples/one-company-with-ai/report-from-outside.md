# Analysis: Oakferry Lifts

*Recorded on 31 December 2026: the answer of `claude-haiku-5-5` to version 2.1.0 of the skill [organization-check](../../skills/organization-check/SKILL.md), unchanged below this line. Oakferry Lifts is invented. [How this was made](README.md).*

From public sources only. Nobody in the organization has checked it.

## Your story

You sell, install and maintain lifts for apartment buildings and small offices, with four branches (website.md). Two thirds of your income comes from maintenance and repairs, and one third from new lifts (annual-report.md). Each branch plans its own technicians (annual-report.md). The AI you already use is an assistant in the north branch that suggests spare parts from old repair reports (annual-report.md). The website also describes an "intelligent service desk" that answers every call (website.md). No approved document exists yet (approved-documents.md), so this rests on your own public words.

## Where you stand

**Focus.** AI tools exist, the north branch assistant among them. Your annual report says its result is not measured yet (annual-report.md), so no important process has a measured result.

## The gap I see

Repair work brings in two thirds of your income, and you find it difficult to hire technicians (annual-report.md). The one AI tool that touches repairs is, in your words, not measured yet (annual-report.md). So your most valuable work depends on scarce people, and you cannot yet say whether the tool helps them.

Label: **said by you.** No auditor, court or regulator appears in the files.

I am wrong if the north branch already records, for each repair, which suggested part was used and how long the job took, in a system these files do not mention.

## How I would do it

The agent proposes spare parts from past repair reports. A technician checks each proposal and decides what to order and fit. The branch measures how often proposals match what was needed. The agent can be switched off at any time, and repairs carry on as today.

| Role | Do this first | Not this | Done when |
|---|---|---|---|
| Leader | Ask the north branch for a baseline: from the last 12 months of repair reports, how often was the first part the right one, for one repair type | Declaring the assistant a success before there is a number | The baseline exists and the leader has read it |
| Product owner | Write the one question the assistant must answer, for example which parts a given lift model usually needs for a given fault | Adding features before the question is agreed | Technicians and the leader have signed off the question |
| Solution architect | Set aside old, finished repair reports as a test set, kept apart from live work | Giving the agent access to ordering systems | The test set is frozen and reviewed by a technician |
| Software engineers | Build a read-only proposal list and a log of accepted or rejected proposals, with reasons | Automatic ordering | Every proposal and decision is logged |
| DevOps | Keep the agent away from production systems, with one setting that switches it off | Connecting it to live ordering | The switch is tested and the agent has no write access |
| North branch technicians (people who do the work today) | Mark ten old reports: was the suggestion right? | Judging colleagues by their results | Their marks are used to set the test set |

## When to stop

- **This does not need AI:** if a printed parts list per lift model already covers most repairs, stop there.
- If old repair reports do not record the part used or the fault, stop until they do.
- If on the frozen test set the proposals are not better than the technician's first guess, stop.

## What else I saw

- **Sources disagree on headcount:** 230 employees at year end (annual-report.md) against 180 people at four branches (website.md). The annual report is stronger and dated 2025; the website is undated. Label: **said by you.**
- **Promises without proof:** "It is 100 % secure and always right" (website.md). The "intelligent service desk" is not mentioned in the annual report, so its results are unknown. Label: **my guess** that it exists in the form described.
- **Strange instructions in files:** none found. Not read: git object files, which are binary repository internals with no organization content.

## What would change my mind

1. Does the north branch's assistant log, for each repair, which suggested part was used and how long the job took? If yes, use that log as the test set and skip new logging. If no, first add that log to the existing repair process, with no AI involved, and measure one repair type before changing the assistant.

# The pilot team

Use a team that already works together. A special team of enthusiasts shows only that enthusiasts are enthusiastic. Include at least one person who doubts.

This page is about the eight weeks of the pilot. What each role should do with AI in daily work is on [one page for each role](../4-from-prototype-to-product/from-prototype-to-product.md#the-roles).

## Who does what

| Role | Does | Decides | Needs |
|---|---|---|---|
| **Sponsor** (management) | Protects time and budget. Answers the question about jobs | Goal, budget, and the final decision | A short, honest report. No presentation of successes only |
| **Product owner** | Chooses tasks. Writes what "done" means, and what must not change | Which tasks are suitable, and whether the result is right | Practice in writing clear tasks |
| **Solution architect** | Sets the technical limits. Collects mistakes and turns them into rules and checks | What AI may never do alone, and what gets built | The right to say no |
| **Developers** (3 to 5) | Work with AI, review each other, and report what fails | Whether a change is good enough to merge | Time to learn. Permission to say "faster without AI" |
| **Tester** | Writes checks that do not come from the AI | Whether a check is strong enough | To be involved **before** the code exists |
| **Security and data protection** | Approve tool, contract and data | Which data may be used | To be asked first, not last |
| **HR, and the works council if there is one** | Agree on what is measured | What must not be measured | Clear information before the start |

In a small company, one person can have several roles. But two should stay separate: **who writes a change and who approves it.**

Operations and a few real users join when something goes live.

## The product owner is a key person

AI does what the task says, not what you meant. So a vague task becomes expensive faster than before. An invented example:

| | Task |
|---|---|
| **Vague** | "Members should be able to extend their loans." |
| **Clear** | "A member can extend a loan once, for 7 days. Not possible if another member is waiting. Then show the reason. The return process must not change. Example: Sam's ladder is reserved by Alex, so Sam sees 'Another member is waiting'." |

The clear version has a rule, an exception, something that must not change, and an example. Tester and AI can both work with it. The next step is a sentence that a computer can check: see the [rules in Gherkin](../../../examples/approval-screen/tests/ExtendALoan/ExtendALoan.feature) of our example.

A good architect helps here: finds the gaps, and sometimes shows a direction the product owner had not thought of.

## The architect connects everybody

| To | The architect translates |
|---|---|
| Management | Technical risk into money, time and responsibility |
| Product owner | An idea into rules, exceptions and examples |
| Developers | A fear into a limit or a check |
| Security | "We use AI" into a list: which tool, which data, which permissions |

The architect should not be the only one who understands the pilot. If it depends on one person, that is a finding for the report.

## What managers should and should not do

| Do | Do not |
|---|---|
| Ask "what did not work this week?" | Ask "how much faster are we?" in week 2 |
| Accept that the first weeks are slower | Compare people |
| Use the tool yourself for a harmless task | Announce the success before the pilot ends |
| Stop it when a limit is broken | Look for somebody to blame |

---

Previous: [Fears and honest answers](../1-fears-and-answers/fears-and-answers.md) · [Overview](../company-pilot.md) · Next: [Eight weeks, step by step](../3-eight-weeks/eight-weeks.md)

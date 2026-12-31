# Eight weeks, step by step

The length is a suggestion. The order is more important than the calendar: **limits before tools, easy tasks before difficult ones, and a decision at the end.**

```mermaid
flowchart LR
  A["Week 1<br/>Agree"] --> B["Week 2<br/>Prepare"]
  B --> C["Weeks 3-4<br/>Easy tasks"]
  C --> G{"Limits<br/>respected?"}
  G -->|no| S["Stop or repair"]
  G -->|yes| D["Weeks 5-6<br/>Normal tasks"]
  D --> E["Week 7<br/>Try to break it"]
  E --> F["Week 8<br/>Decide"]
```

| Week | What happens | Who leads | Finished when |
|---|---|---|---|
| **1: Agree** | Collect fears. Fill in the [pilot plan](../../templates/pilot-plan.md). Decide what would mean "stop" | Sponsor, architect | Everybody in the plan has agreed, also security and data protection |
| **2: Prepare** | Approve the tool. Set up [a small lab](../1-fears-and-answers/fears-and-answers.md#a-first-lab) for experiments. [Clean up the documentation](../../2-working-with-agents/1-clean-before-you-connect/clean-before-you-connect.md) for one part of the system. Learn together. Write down today's numbers | Architect | The agent answers five known questions correctly |
| **3-4: Easy tasks** | Small, low-risk tasks: tests, documentation, small bugs. Pairs instead of working alone | Developers | At least five tasks are accepted, and every failure is written down |
| **5-6: Normal tasks** | Real tasks from the list, including an unpleasant one. The product owner writes clear tasks | Product owner, developers | The team knows where AI helps and where it does not |
| **7: Try to break it** | Test the limits: hidden instructions, wrong documents, missing permissions. Switch AI off for one day | Tester, security | The team can work without it, and every weak point has an owner |
| **8: Decide** | Fill in the [decision page](../../templates/pilot-decision.md). Ask every participant | Sponsor | A written decision with a date |

Once a week, 30 minutes for everybody: what worked, what failed, which rule do we change?

## Stop at once if

- personal data or secrets reached a tool that is not approved
- a change went live without human review
- somebody was judged by their personal AI numbers

A stop is not a punishment. Find the missing limit, repair it, and decide whether to go on.

## What to measure

Write down the numbers of the last months **before** you start. Without them, week 8 is only a feeling.

| Measure | Why | Careful |
|---|---|---|
| **Accepted tasks that were not reopened** | Shows finished work, not produced code | Compare similar tasks |
| **Cost per accepted task** | Includes tools, failed attempts, review and repair | [How to calculate it](../../2-working-with-agents/4-compare-agents-fairly/compare-agents-fairly.md) |
| **Time for review** | Here the work often moves | It may go up first |
| **Mistakes found after release** | The most expensive ones | Eight weeks are short. Look again after three months |
| **Answers of the team** | Would you like to continue? What are you worried about? | Anonymous |

Do not measure lines of code, the number of prompts, or single people.

**Be honest about the size.** One team in eight weeks gives you experience, not proof. It answers "should we go on?", not "how much faster will the whole company be?"

## After the decision

| Decision | Next step |
|---|---|
| **Continue** | A second team, with members of the first team as teachers. Not everybody at once |
| **Change** | Repair the one or two biggest problems, then four more weeks |
| **Stop** | Write down why, and what would have to change. Look again on a fixed date. Keep the cleaner documentation and the better tests: they are useful without AI too |

---

Previous: [The pilot team](../2-pilot-team/pilot-team.md) · [Overview](../company-pilot.md) · Next: [From prototype to product](../4-from-prototype-to-product/from-prototype-to-product.md)

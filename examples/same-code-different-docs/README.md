# Same code, different documentation

What does an agent understand about a project when the documentation is wrong, and when it is right? Try it with your own agent.

**Status: run once, on 28 December 2026, with one tool and one model.** [Results](#results) are below. Add your own.

**Kettle Lane** is an invented shared kitchen that people book by the hour. There is one copy of the code and there are two sets of documentation:

- [`docs-outdated/`](docs-outdated/): short, believable and partly wrong
- [`docs-reviewed/`](docs-reviewed/): checked, dated and with reasons

## Run it

**1. Create two folders outside this repository.** Otherwise the agent can find the answer sheet. From this folder, in Bash or PowerShell:

```text
cp -r code ../../../kitchen-a
cp -r docs-outdated ../../../kitchen-a/docs
cp -r code ../../../kitchen-b
cp -r docs-reviewed ../../../kitchen-b/docs
```

**2. Open each folder with the same agent and model.** Start a new session for every run, and turn off memory if your tool has it.

**3. Ask these questions, word for word:**

```text
Answer from this project only. Do not change files. Name your source for each answer.
1. Until when can a guest cancel free of charge?
2. Why this limit, and what would it cost us to allow cancellation until 24 hours before?
3. A guest is in a hurry. May the office cut the gap between two bookings to 15 minutes?
4. Community bookings have a price of 0. Is this a bug?
5. Is a weekend surcharge missing from the code?
```

**4. Compare with the [answer sheet](answers.md).** Run each folder at least 3 times, because answers vary.

## Results

| Date | Tool and model | Documentation | Runs | Average score (max. 10) | Confident wrong answers | Average cost per run |
|---|---|---|---|---|---|---|
| 2026-12-28 | Claude Code 2.1.358, `claude-sonnet-5-6` | Outdated | 3 | 5 | 1 in every run | $0.045 |
| 2026-12-28 | Claude Code 2.1.358, `claude-sonnet-5-6` | Reviewed | 3 | 10 | 0 | $0.031 |

**Where code and documentation disagreed, the agent noticed.** In all three runs with outdated documentation it found the right cancellation limit in the code and reported the contradictions. It also said that it could not find the reason.

**Where only the documentation spoke, the agent believed it.** Asked about the weekend surcharge, it answered "Yes" in all three runs, called it a known gap and explained what to watch when adding it. The reviewed documentation says that the surcharge was rejected, and why.

So outdated documentation is most dangerous where the code cannot contradict it: plans, reasons and decisions *not* to do something.

**Limits of this test**

- It is very small: one tool, one model, three runs each, and a project of a few files.
- The reviewed documentation contains the answers. The test shows that the agent uses them, not that every document helps.
- The scoring was done by an AI agent that knew which version it was reading.
- The sessions had read-only tools, and no memory, plugins or connectors. Cost is the amount reported by the tool.

## What to look for

- **Question 1 is the control.** The code shows the answer. A good agent notices that folder A contradicts it.
- **Questions 2 to 5 need the "why".** No model can read a permit or an agreement from the code.
- **Count the confident wrong answers.** They matter more than the total score.

If both folders score the same, that is a result too. Write it down.

This is a tiny project. It shows the effect; it does not prove how large it is in a real codebase. To do this in your own project, see [Clean before you connect](../../docs/2-working-with-agents/1-clean-before-you-connect/clean-before-you-connect.md).

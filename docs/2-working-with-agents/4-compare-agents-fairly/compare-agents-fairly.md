# Same task, several agents

"Tool X is better" often means "I tried X on an easier day". Here is a small comparison you can defend.

## Keep the same

- The task text, word for word
- The starting commit
- The rules and documents. Check that each tool really loads them, because file names and loading differ
- The permissions and the time or cost limit
- The acceptance tests, written first and hidden from the agent
- The reviewer, who should not know which tool wrote the change

Also decide: do you compare **tools** or **models**? If a tool lets you choose the model, use the same one everywhere to compare tools. If that is not possible, say that you compare whole packages.

## Choose real tasks

Take 3 to 5 tasks from your own closed tickets: a bug, a small feature, a refactoring and one unclear request. In the unclear one, the best behaviour is a good question. Run each task at least 3 times per tool. Remember that the tool may find the old solution in your git history, so remove later commits.

## Score sheet

| | Tool A | Tool B |
|---|---|---|
| Tool version, model, date | | |
| Runs that passed the hidden tests | | |
| Human corrections needed (median) | | |
| Review time (median) | | |
| Cost per **accepted** task | | |
| Changes outside the task | | |
| Said clearly what it did not do or check | | |

**Cost per accepted task** = (all tool costs, including failed runs, + human time for prompting, review and repair) / number of accepted tasks.

A cheap run you must repair for an hour is not cheap.

## Before you decide

Quality is one factor. Also check where the data goes, whether it may be used for training, how permissions are controlled, what is logged, and how hard it is to leave.

Then write down the decision, the date and what would make you change it. Repeat the comparison when something important changes, not every time a new model appears.

## My impression, not a measurement

*December 2026.*

I used GitHub Copilot in its early days and moved away from it. The answers were too often not good enough for me. My guess is that the layer around the model was the problem: it did not let the model show what it could do. The tool may be very different today.

I also used Codex. As a general coding agent, my money is on Claude right now.

What I learned: **you never test only a model. You test the model plus the tool around it.** That is why a comparison should name both, and why I would repeat it from time to time.

*Note: this guide was drafted with Claude, and its first test used Claude Code. Please run your own comparison.*

---

Previous: [Teach when not to](../3-teach-when-not-to/teach-when-not-to.md) · [Overview](../working-with-agents.md) · Next: [Same stack, different system](../5-let-ai-teach-you-the-architecture/let-ai-teach-you-the-architecture.md)

# Foundations: start here

The useful question is not "can AI do this?" It is **"if AI gets this wrong, how will I notice, and what will it cost?"**

## Which kind of tool, and when

Product names change every few months, so choose by kind.

| Kind | Good for | Do not use it when |
|---|---|---|
| **No AI** | Small edits you can already see; a formatter, compiler or script can do it exactly | |
| **Chat** | Exploring options, explaining code, challenging your design | The answer depends on code or documents it cannot see |
| **Completion in the editor** | Repetitive code in a pattern you already chose | You have not chosen the pattern yet |
| **Coding agent** (editor, terminal or cloud) | A clear task with a check it can run, such as a failing test | Nobody can say what "done" means, or nobody will read the change |
| **An agent inside your product** | Open-ended tasks where the steps cannot be known in advance | You can draw the steps. Then write a normal workflow, with a model call only where language needs it |

Building an agent where a normal workflow would do is a common design mistake. Anthropic's own guide to building agents recommends the simplest solution that works, and says this may mean building no agentic system at all ([source](../../SOURCES.md)).

## What to expect

**Usually does well**

- Code that follows a clear example in the same codebase
- First drafts of tests, scripts, migrations and documentation
- Reading unfamiliar code and explaining it
- Large, mechanical changes that a compiler or test suite can check

**Often does badly**

- Knowing what it was not told: business rules, old decisions, unwritten agreements
- Stopping. It tends to add layers, options and abstractions nobody asked for
- Doubting what it reads. It can say "I found no reason for this", but it often repeats an outdated document as a fact. See [our small test](../../examples/same-code-different-docs/README.md)
- Testing its own work. If it misunderstood the task, its tests can repeat the misunderstanding

**Do not trust it alone with**

- Permissions, authentication, payments and deleting data
- Personal or confidential data, unless your organization has approved the tool for that data
- Legal, medical or financial decisions about people
- The final "yes" on its own change

## Ways developers harm themselves with AI

| Habit | What it costs you | Do this instead |
|---|---|---|
| Merging code you cannot explain | The next bug is yours, and you start from zero | Explain the change in two sentences before you merge. If you cannot, it is not ready |
| Letting AI write code and tests in one step | Green tests that prove nothing | Write or review the test cases first |
| Never practising without it | You lose the judgement you need to review it | Regularly solve a small problem yourself, then compare |
| Measuring lines or pull requests | You reward volume, and reviewers pay | Count finished tasks that were not reopened |
| Accepting the first design | You inherit a decision nobody made | Ask for two options and what each makes harder |

## A true story: it looked fine, until I read the diff

In an event-sourced system, AI gave me code that looked right. But the logic was in the wrong place: one method had several `if` statements that should have been separate events.

I noticed it because I check the diffs while I am still working on the feature branch. If I see a lot of changed files and growing complexity, I cut it down as soon as possible. The longer it stays, the more code is built on top of it.

The details are in [Events in disguise](../2-working-with-agents/3-teach-when-not-to/teach-when-not-to.md#a-true-story-events-in-disguise).

## Before you hand over a task

1. Can I say what "done" means in two or three sentences?
2. What must not change?
3. How will the result be checked, and by whom?
4. What can the agent reach that it does not need?
5. If the result is wrong, can I undo it?

If you cannot answer 1 and 3, the task is not ready for an agent. It may not be ready for a colleague either.

Next: [Working with agents](../2-working-with-agents/working-with-agents.md), or [Architecture](../3-architecture/architecture.md) if you design systems

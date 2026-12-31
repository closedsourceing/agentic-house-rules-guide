# No spec, no code

If a task leaves something open, an agent often does not stop. It fills the gap with a guess, and the guess looks as finished as the rest. So the thinking has to happen before the code: **no change in behaviour without a spec that a person has approved.**

A spec here is one page, not a big document. Copy the [template](../../templates/spec.md).

## When you need one

Ask one question: **could a user or another system notice the change?**

| Change | You need |
|---|---|
| A new feature, a changed rule, another message, a different data format | A spec |
| A bug fix that brings back what the spec already says | A link to that spec, and a test |
| A typo in a comment, a new name inside the code, a refactoring | One line that says why there is no spec |

The last row matters. If every small change needs a full page, people fill in pages without thinking.

## The rules

1. **A person approves the spec before the agent starts.** AI may draft it and look for gaps. It does not approve it.
2. **An open question stops the work.** If the spec does not answer something, the agent asks. It does not guess.
3. **The spec changes first.** If the plan changes, change the spec, approve it again, and then change the code.
4. **Every example becomes a check.** Our example application does this with [rules in Gherkin](../../../examples/approval-screen/tests/ExtendALoan/ExtendALoan.feature).

## A short task, and a file with the rules

Some rules are the same for every task in a part of the system. Do not repeat them in each spec. Put them in a file `RULES.md` next to the code, and name it in the task:

```text
Members can see why a request was refused. The spec is in specs/refusal-reason.md.
The rules, and how the result is graded, are in RULES.md.
```

| File | Answers | Changes |
|---|---|---|
| `AGENTS.md` | How do we work in this repository? | Rarely |
| `RULES.md` | What must stay true here, and how is the result graded? | When a rule or a check changes |
| Spec | What should this one change do? | With every change in behaviour |

**Say how you will grade, and leave the way open.** If you write down each step, you get your own solution back. If you write down the goal and the check, the agent can find a better one, and test its own work.

The idea comes from a [post by Addy Osmani](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) at Anthropic (December 2026). Two of its prompts are only a few lines long and point to a `RULES.md`. The post does not show what is inside, so the content of our [template](../../templates/task-rules.md) and of our [example](../../../examples/approval-screen/RULES.md) is our own.

`RULES.md` is a request too. The tests that it names are the barrier.

## How to enforce it

A rule that is only written down is a request. So build a barrier:

- **Keep specs next to the code,** for example in a folder `specs/`, so that a change and its spec are reviewed together.
- **Block the merge** if a pull request has neither a link to a spec nor a line such as `No-spec: only a private name changed`.
- **Do not trust the line "Approved by".** An agent can write that too. Require a review by a named person for the folder `specs/`, and give the agent no permission to approve.

**What the check cannot see:**

- Whether the spec is good, or whether anybody really read it
- Whether "only a refactoring" is true

A reviewer has to judge both. The biggest danger is a long spec that AI wrote and a person approved without reading. That is why it has to fit on one page.

**Not tested yet.** We have not measured whether specs or a `RULES.md` like this improve the results of an agent, and this repository does not have such a check itself yet.

## A true story

TODO (owner): a time when a vague task led to the wrong result.

---

Previous: [Learn from mistakes](../7-learn-from-mistakes/learn-from-mistakes.md) · [Overview](../working-with-agents.md)

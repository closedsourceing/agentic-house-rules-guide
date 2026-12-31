# Learn from mistakes

People learn from a mistake because they remember it. An agent starts again from zero tomorrow. So the **repository** must remember.

## The loop

```mermaid
flowchart LR
  M["Mistake"] --> T["A test<br/>that shows it"]
  T --> F["The smallest fix"]
  F --> P{"A person<br/>decides"}
  P -->|yes| R["Rule or check"]
  P -->|no| T
  R --> W{"Does it make<br/>a difference?"}
  W -->|yes| K["Keep it"]
  W -->|no| X["Remove it"]
  K -.->|"the check is wrong"| M
```

The dotted arrow makes the loop **recursive**: tests and rules can be wrong too, and they go through the same loop. In our own list, three of the first eight mistakes were in the *tests*.

## Three rules for the loop

1. **The agent proposes, a person merges.** A loop that changes its own rules without a person also learns its own mistakes. Above all, nobody weakens a test only to make it green.
2. **No lesson without a test that failed first.** If you cannot test it yet, write "No check yet". That is honest, and it shows where you are still blind.
3. **It must also forget.** Every rule costs attention. Test it with and without: if it makes no difference, remove it.

The third rule is the one that teams forget. Then the rule file only grows, and nobody dares to delete a line.

## Where a lesson belongs

Choose the strongest place that fits. A sentence in the rule file is the weakest one.

| The mistake | The lesson becomes |
|---|---|
| Can be made impossible | A type, a permission or a constraint |
| Can be found by a program | A test or an analyser |
| Needs knowledge that the agent cannot have | One line in the rule file |
| Needs judgement | A question in the review |

## How we do it here

- [LESSONS.md](../../../LESSONS.md) has one line per mistake. A check makes sure that each line names a test that exists, or admits that there is none.
- Once a month, a reminder asks us to look at the open lessons, and to test our rules with and without.
- `python3 .github/agent_tests.py 5 --without "docs-outdated"` removes one rule and shows whether the agent behaves differently. The first time we used it, it proved us wrong: the rule that we had praised in this guide made no difference.

We decided **against** an agent that improves the repository every night. It would cost money and produce changes that nobody reads. Start with the list. Automate a step only when it is boring and you trust it.

## Start in your team

Begin with the next mistake, not with a big plan. Write one line, add one test, and talk about it for five minutes. After ten lines, you know more about your agents than any guide can tell you.

---

Previous: [Untangle the spaghetti](../6-untangle-the-spaghetti/untangle-the-spaghetti.md) · [Overview](../working-with-agents.md) · Next: [No spec, no code](../8-no-spec-no-code/no-spec-no-code.md)

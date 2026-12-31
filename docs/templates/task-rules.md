# Template: RULES.md

Copy it into the folder where the agent works, and save it as `RULES.md`. At most one page.

```markdown
# Rules for work on [part of the system]

Your task says what to do. This file says what must stay true,
and how the result is graded. How you get there is open.

## What must stay true
1. [a rule, with its exception]

## How the result is graded
Run: [one command]

| Check | Passes when |
|---|---|
| [a test, a number, a person] | [something that can be measured] |

Not a pass: a test that was deleted, skipped or made weaker.
If a rule itself has to change, stop and ask.

## At the end
Say what you changed, which checks you ran with their result,
and what you could not check.
```

**Then name the file in the task.** Do not expect the agent to find it alone:

```text
[What you want.] The rules, and how the result is graded, are in RULES.md.
```

A filled example: [the approval screen](../../examples/approval-screen/RULES.md). When to use it, and how it differs from a spec: [No spec, no code](../2-working-with-agents/8-no-spec-no-code/no-spec-no-code.md#a-short-task-and-a-file-with-the-rules).

**Not tested yet.** We have not compared results with and without this file.

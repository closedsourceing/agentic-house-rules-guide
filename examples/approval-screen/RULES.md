# Rules for work on the approval screen

For a coding agent that changes this example, and for the person who reviews it. Your task says **what** to do. This file says what must stay true, and how the result is graded. How you get there is open.

## What must stay true

1. **The agent proposes, and nothing more.** It never supplies the value of a fact, and it cannot remove a warning.
2. **Nothing changes before the member confirms.** Only the member of the loan can confirm.
3. **Staff approve exceptions:** another member is waiting, or the loan was already extended once.
4. **Always refused:** fewer than 1 day, more than 7 days, somebody else's loan, an unknown loan, or an agent that is switched off.
5. **An approval counts only for what the person saw.** If the loan has changed, the person looks again.
6. **The border holds.** `Business` and `Agentic` do not know each other. `App` connects them and has no rules of its own.

## How the result is graded

Run this in the folder of this file:

```text
dotnet test tests
```

| Check | Passes when |
|---|---|
| [Rules of the library](tests/ExtendALoan/ExtendALoan.feature) | Every scenario is green |
| [Border](tests/Border/BorderTests.cs) and [unit tests](tests/ApprovalScreen/ApprovalScreenTests.cs) | Every test is green |
| New behaviour | It has a scenario or a test that failed before the change |
| The screen, if you changed it | You used it in a real browser. Green tests did not find a broken button before |
| [The page](README.md) | It still describes the code |

**Not a pass:** a test that was deleted, skipped or made weaker. If a rule itself has to change, stop and ask. A person decides that first.

## At the end

Say what you changed, which checks you ran with their result, and what you could not check. Write "not run" for a check that you did not run.

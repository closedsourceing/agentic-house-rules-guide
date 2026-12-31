# Failure modes

Use this table in a design meeting. For each row ask: **can it happen here, what limits it, and how would we find out?**

| What goes wrong | Limit it | Expose it | Test it with |
|---|---|---|---|
| **Confident wrong answer** | Answer only from given sources; allow "I don't know" | Show the sources; collect user corrections | Questions that have no answer in the documents |
| **Hidden instructions** in a document or tool result | Few permissions; policy in code; no secrets in the context | Alert on unusual tool calls | Documents that contain instructions |
| **Right tool, wrong use** | Typed input; ranges; separate tools for read and change | Log input and result | Swapped IDs, extreme values |
| **Allowed action, wrong meaning**, such as the wrong item | The user confirms before anything changes | Count how often users say "no" | Similar items; a prompt example that contains real values |
| **Access to another person's data** | Filter by the user's rights *before* the model sees data | Access log | The same question from two users |
| **Endless loop** | Limits on steps, time and money | Alert when a limit is reached | A tool that always fails |
| **Action runs twice** | One key per action; the receiver ignores repeats | Count the ignored repeats | Stop the process after the action, then restart |
| **Outdated knowledge** | Owner and check date per document | Report old documents that are still used | A rule that changed yesterday |
| **Quality drops after a model or prompt change** | Fixed versions; release gate | Compare scores before and after | The full evaluation set |
| **People approve everything** | Ask only for risky actions; show what will change | Measure approval rate and time | Now and then, a prepared wrong proposal |
| **Model provider is not available** | Time limit; normal form as a fallback | Alert on error rate | Block the connection |

## How to use it

1. Mark the three rows that would hurt most in **your** system.
2. If "limit" is empty for one of them, do not release.
3. If "expose" is empty, you will hear about it from a user.
4. Turn each real incident into a new test case.
5. Break one limit on purpose. If no test fails, the test is missing. [An example](../../../examples/approval-screen/real-model-test.md#a-test-must-send-the-prompt-like-the-real-application).

For security risks in more depth, see the OWASP list in [SOURCES.md](../../../SOURCES.md).

---

Previous: [Reference architecture for an agent system](../3-reference-architecture/reference-architecture.md) · [Overview](../architecture.md) · Next: [Review and record decisions](../5-review-and-decisions/review-and-decisions.md)

# Agentic and business components

**Split the system into two kinds of components.** Then you see at once where something is missing.

| | Agentic component | Business component |
|---|---|---|
| Works with | Language, guesses, proposals | Facts, rules, decisions |
| The same input gives | Different results | The same result |
| Tested with | Many runs, and real models | Normal unit tests and Gherkin |
| When it is wrong | Expected. The system must survive it | A bug |
| Who understands it | Whoever knows the model and the prompt | Product owner and developers |

> **The agentic part may propose. The business part decides. The border between them is code, not a sentence.**

This is close to Domain-Driven Design. The business part is your domain model, and it speaks the language of the business. Everything about models, prompts and tools stays outside, like any other technology.

## How to draw the border

1. **The business part knows nothing about AI.** No prompt, no model name, no JSON from a model. If you removed the AI tomorrow, it would still be complete.
2. **An answer of a model is unchecked input,** like a form that a stranger filled in. It becomes a business request only if the business part accepts it.
3. **Only the business part changes business data.** Make the changing method invisible for everybody else.
4. **Let the compiler guard the border.** In .NET, use separate projects: a project cannot use what it does not reference. The agentic part and the business part do not reference each other.
5. **Keep the connecting part small.** It sees both sides, so no compiler protects you from it. It has no rules of its own, and a person reviews it closely.

In our first version, the agentic part was allowed to *read* the business part. That looked harmless. In the review, we found that it could also have confirmed its own request. Now it cannot see the business part at all.

## Find the gaps

List every step from the wish to the result. For each step, ask four questions:

| Question | A gap, if the answer is |
|---|---|
| Which part is it: agentic, business or a person? | "Both", or "hard to say" |
| Who **decides** here? | The model, about money, permissions, data or people |
| What **limits** it? | "The prompt says so" |
| What **shows** that it went wrong? | "A customer would call" |

Look for these three patterns first:

- **A business rule lives in a prompt.** Move it into code, and let the prompt explain it.
- **A business component guesses.** For example, it searches for words in a text of the model. Ask for a typed answer instead.
- **Nobody owns the border.** The AI team tests the model, the other team tests the rules, and nobody tests the step between them.

## An example: our approval screen

| Step | Part | Limit | What shows a mistake |
|---|---|---|---|
| Understand the member | Agentic | The member confirms | Agent tests. **Gap: nobody counts how often a member says "no"** |
| Choose what the screen shows | Agentic | Fixed catalogue; the app adds values, warnings and missing facts | Unit tests, 42 real answers |
| Add a note | Agentic | Shown as "not checked" | **Gap: a person may still believe it** |
| May this loan be extended? | Business | `Loan`, `ExtensionRequest` | Gherkin rules |
| Approve an exception | Person | Facts and warnings from the system | Log. **Gap: nobody checks *who* approves, because there is no login** |

The table has only five rows, and it shows three gaps. For a demo they are acceptable. For a real system, the last one is a reason not to release.

## With separate services and events

**My view: the AI only makes a proposal. The business part creates the command.**

An invented example. A member writes: "Please keep the ladder one more week."

```mermaid
flowchart LR
  M["Message<br/>of the member"] --> A["Agentic service"]
  A -->|"ExtensionProposed<br/>a wish"| L["Lending service<br/>checks the rules"]
  L -->|"asks"| C["The member<br/>confirms"]
  C --> L
  L -->|"ExtendLoan<br/>an order"| X["Loan"]
  X -->|"LoanExtended<br/>a fact"| E["All other services"]
```

| Message | It is | Who may send it |
|---|---|---|
| `ExtensionProposed` | A wish. It may be wrong, and it may be refused | The agentic service |
| `ExtendLoan` | An order | Only the lending service, after its own check |
| `LoanExtended` | A fact. Others act on it | Only the lending service, after the change |

**Why not let the AI send the command?** An order needs somebody who is responsible for it. And if the AI can send `ExtendLoan`, every rule must be checked at a second place too, and one day somebody forgets it.

**The most dangerous message is the last one.** Other services believe an event, because it is a fact. If the agentic service could write `LoanExtended`, billing and reminders would act on something that never happened. In an event-sourced system it is even worse: events are stored for good, and a wrong one stays in the history.

Four rules follow from this:

1. **Let the message system guard the border.** The account of the agentic service may write to one place only: the proposals. It cannot send commands or events of the business. That is stronger than a sentence in a rule file.
2. **The lending service checks again, with its own data.** The proposal may be old: a minute later, another member can be waiting for the ladder.
3. **The same proposal can arrive twice.** Give it an ID, and ignore the second one.
4. **Keep the way visible.** `LoanExtended` carries the ID of the proposal, but no prompt and no name of a model. So you can find out later that an AI was involved, and the business still knows nothing about it.

**The most difficult part to split is reading.** The agent needs data to make a good proposal. Give it a small view of its own, with only the loans of this member, and not the events or the database of the lending service.

## When not to

Do not create two projects for one call of a model that writes a summary. A separate folder and a typed result are enough. The split pays off when the model can **cause a change**.

---

Previous: [Review and record decisions](../5-review-and-decisions/review-and-decisions.md) · [Overview](../architecture.md)

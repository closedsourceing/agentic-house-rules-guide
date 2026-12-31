# Reference architecture for an agent system

A starting point for discussion, not a product to install. For a small system, several boxes can be a few classes in one application.

**The central idea: the model proposes, code decides.**

```mermaid
flowchart TB
  U["User or event"] --> IN["1. Entry<br/>identity, input limits"]
  IN --> O["2. Orchestrator<br/>steps, limits, off switch"]
  O <--> MO["3. Model access<br/>replaceable"]
  O --> TG["4. Tool gateway<br/>allowed tools, valid input"]
  TG -->|read| K[("Data and documents<br/>with user's access rights")]
  TG -->|change| PO{"5. Policy<br/>in code"}
  PO -->|allowed| S["Business system"]
  PO -->|risky| H["6. Human approval"]
  PO -->|forbidden| X["Refuse with reason"]
  H -->|approved| S
  O -.-> T[("7. Trace")]
  TG -.-> T
  PO -.-> T
  H -.-> T
  T -.->|"real failures become test cases"| E["8. Evaluation<br/>blocks a bad release"]
```

## What each part is for

| Part | Limits | Exposes | Without it |
|---|---|---|---|
| **1. Entry** | Who may ask, and how much | Unusual use | Anybody can spend your money |
| **2. Orchestrator** | Number of steps, time and cost; can be switched off | Where a task stopped | Loops without an end |
| **3. Model access** | One place for versions and settings | Tokens and errors per call | Changing models means changing everything |
| **4. Tool gateway** | Which tools exist, and what input is valid | Every tool call | The model reaches whatever the server reaches |
| **5. Policy** | What is allowed, for this user, now | The rule behind each decision | The prompt is your only protection |
| **6. Approval** | Actions that are expensive or cannot be undone | What people reject | Mistakes are found afterwards |
| **7. Trace** | | What happened, in which order, and why | You guess |
| **8. Evaluation** | Releases that make answers worse | Which change caused it | Users do the testing |

## Rules that hold the design together

1. **Identity comes from the session, never from the model.** The model may say which loan. It must not say who is asking.
2. **Read and change are separate tools.** Most features can start read-only.
3. **Documents and tool results are data, not instructions.** Assume that some of them are hostile, and that filters will miss some.
4. **Every change can run twice safely.** Agents and networks both retry.
5. **Allowed is not the same as intended.** A policy cannot see that the model chose the wrong item. Show the person what will happen, with facts from the system, and let them confirm. We learned this from [a test with real models](../../../examples/approval-screen/README.md#what-real-models-did).
6. **Traces contain personal data.** Decide who may read them, and when they are deleted.

## "The model proposes, code decides" in C#

In an invented tool library, a member asks to keep a ladder one more week.

```csharp
// Agentic part: the only thing the model may produce. No identity, no decision.
public sealed record AgentAnswer(int LoanId, int Days, IReadOnlyList<Block> Blocks);

// Business part: caller comes from the signed-in session, the loan from the database.
public Decision MayExtend(MemberId caller, int days)
{
    if (Member != caller) return Decision.Refuse;
    if (days is < 1 or > LongestExtension) return Decision.Refuse;
    if (AlreadyExtended || ReservedByOther) return Decision.NeedsApproval;
    return Decision.Allow;
}
```

There is no AI in the second part. You can test every line with normal unit tests, and it stays the same when you change the model.

How to draw the border between the two: [Agentic and business components](../6-agentic-and-business/agentic-and-business.md). You can try this idea in the [approval screen](../../../examples/approval-screen/README.md), a small application that runs. The reasons and disadvantages are in the [example decision record](../../templates/decision-record-example.md).

---

Previous: [Choose the simplest design](../2-choose-the-simplest-design/choose-the-simplest-design.md) · [Overview](../architecture.md) · Next: [Failure modes](../4-failure-modes/failure-modes.md)

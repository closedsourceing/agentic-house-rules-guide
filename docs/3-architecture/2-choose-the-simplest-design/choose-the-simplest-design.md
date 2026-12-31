# Choose the simplest design

Every step down this table gives the model more freedom. It also gives you more to limit, test and pay for.

| Level | Design | Choose it when | What becomes harder |
|---|---|---|---|
| 0 | **Normal code** | The rules can be written down | Nothing new |
| 1 | **One model call** | One step needs language: classify, extract, summarise | Answers vary, so you need an evaluation set |
| 2 | **Workflow with model steps** | Several steps, and you know their order | Errors pass from step to step |
| 3 | **One agent with tools** | The steps depend on what is found on the way | Permissions, stop conditions, cost per task |
| 4 | **Several agents** | One agent failed a measured test, and the work divides cleanly | Finding the cause of a mistake, cost, shared state |

```mermaid
flowchart TD
  Q1{"Can you write<br/>the rules down?"} -->|yes| L0["0: Normal code"]
  Q1 -->|no| Q2{"Is one language<br/>step enough?"}
  Q2 -->|yes| L1["1: One model call"]
  Q2 -->|no| Q3{"Do you know<br/>the steps?"}
  Q3 -->|yes| L2["2: Workflow"]
  Q3 -->|no| Q4{"Can you limit and<br/>undo its actions?"}
  Q4 -->|no| S["Stop: reduce the scope<br/>or add approval"]
  Q4 -->|yes| L3["3: One agent"]
  L3 -->|"failed a measured test"| L4["4: Several agents"]
```

**Move up only with evidence.** Write one sentence: "Level 2 was not enough because...". If you cannot finish it, stay where you are.

**Mix levels.** Most of a good system stays at level 0. A model step inside normal code is often all you need.

Anthropic makes the same distinction: workflows follow predefined paths, while agents direct their own process ([source](../../../SOURCES.md)). The levels here are this guide's own simplification.

---

Previous: [Architecture for AI-written code](../1-ai-written-code/ai-written-code.md) · [Overview](../architecture.md) · Next: [Reference architecture for an agent system](../3-reference-architecture/reference-architecture.md)

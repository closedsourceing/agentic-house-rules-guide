# Architecture

Two different things need architecture now:

- **Code written by AI.** The codebase must make wrong changes hard to write and easy to see.
- **Systems that contain AI.** The system must keep working safely when the model is wrong.

The answer has the same shape for both:

| | Limit what can go wrong | Expose what still goes wrong |
|---|---|---|
| **Code written by AI** | Types, module boundaries, database constraints, small changes | Tests, architecture tests, review, monitoring after release |
| **Systems that contain AI** | Few tools, few permissions, policy in code, approval | Traces, evaluation sets, cost reports, alerts |

What architects do when somebody brings a new AI idea: [the two architects](../5-company-pilot/4-from-prototype-to-product/3-architects/architects.md).

Read in this order:

1. [Architecture for AI-written code](1-ai-written-code/ai-written-code.md)
2. [Choose the simplest design](2-choose-the-simplest-design/choose-the-simplest-design.md): code, model call, workflow or agent
3. [Reference architecture for an agent system](3-reference-architecture/reference-architecture.md)
4. [Failure modes](4-failure-modes/failure-modes.md): what goes wrong, what limits it, what shows it
5. [Review and record decisions](5-review-and-decisions/review-and-decisions.md): a review checklist and decision records
6. [Agentic and business components](6-agentic-and-business/agentic-and-business.md): split the system in two, and find the gaps

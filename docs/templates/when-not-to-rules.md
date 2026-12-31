# Rules: when not to

Example for a C#/.NET codebase. Copy only the rules that match mistakes you have seen, and put them in the rule file your agent reads.

**Main rule:** make the smallest change that meets the request. If you think more is needed, say so and ask. Do not add it.

## Code

- **Interface:** do not add one for a class with a single implementation. *Exception:* it is a boundary you replace in tests, or a published contract.
- **Repository over EF Core:** do not wrap `DbContext` if the wrapper only forwards calls. *Exception:* the same complex query is needed in several places, or the domain must not know about the database.
- **Mediator, CQRS:** do not introduce them for simple create, read, update and delete. *Exception:* the codebase already uses them; then follow the existing style.
- **Base classes and generics:** do not generalise from one or two cases. Accept a little duplication until the third.
- **Configuration:** do not add a setting that nobody asked to change. Use a constant.
- **Catching exceptions:** do not catch an exception you cannot handle. Let it reach the central handler.

## Architecture

- **New service:** do not split one out to keep the code tidy. Use a module. *Exception:* it needs separate deployment, scaling, security or ownership.
- **Message queue:** do not add one if the caller needs the answer now. *Exception:* the work is slow, or must survive a failure of the receiver.
- **Projection:** do not branch on a type or status enum to find out what happened. Use separate events. *Exception:* a simple case with one short, explained condition.
- **Cache:** do not add one before measuring. If you add it, say how it becomes invalid.
- **Retry:** do not retry an operation that is unsafe to run twice.
- **New package:** do not add a dependency for a few lines of code. Ask first.

## AI features

- **Agent:** do not use one if the steps are known. Write a workflow.
- **Several agents:** do not add a second agent before one agent with good tools has failed a measured test.
- **RAG:** do not build a retrieval pipeline if the documents are few and fit in the context at an acceptable cost, or if a normal database query gives the exact answer.
- **Model as judge:** do not ask a model to check what code can check exactly, such as a sum, a date or a permission.

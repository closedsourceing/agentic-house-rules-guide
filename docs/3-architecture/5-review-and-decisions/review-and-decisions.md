# Review and record decisions

## Review checklist

One question per quality. "We don't know yet" is a valid answer, if somebody owns it.

| Quality | Ask | Evidence to look for |
|---|---|---|
| **Purpose** | Why is a model needed here? | The simpler option and why it was not enough |
| **Correctness** | How good is good enough, and who decided? | An evaluation set and an agreed limit |
| **Security** | What is the worst thing this account can do? | A list of permissions, not a description of the prompt |
| **Data protection** | Which personal data goes where, and for how long? | A data flow and a contact person |
| **Reliability** | What do users see when the model is slow, wrong or away? | A tested fallback |
| **Cost** | What does one *completed* task cost, and what is the limit? | Measured cost, including failed runs |
| **Operation** | Who is called, and who can switch it off? | A name or role, and a tested switch |
| **Change** | What happens when we change the model? | A comparison on the evaluation set |

## Record the decision

Write a short decision record when a choice is **hard to undo**, **surprising** or **argued about**. Not for every library.

It helps three readers: the colleague who asks "why?", the agent that would otherwise "improve" your decision away, and you, when somebody asks a year later.

- [Template](../../templates/decision-record.md)
- [Example: the model proposes, code decides](../../templates/decision-record-example.md)

Three habits make the records useful:

1. Write what you **gave up**. A decision without a disadvantage is an advertisement.
2. Write what would make you **change your mind**.
3. Do not rewrite an old decision. Add a new one that replaces it.

Collect them: after a year, they show better than any diagram how the system became what it is.

---

Previous: [Failure modes](../4-failure-modes/failure-modes.md) · [Overview](../architecture.md) · Next: [Agentic and business components](../6-agentic-and-business/agentic-and-business.md)

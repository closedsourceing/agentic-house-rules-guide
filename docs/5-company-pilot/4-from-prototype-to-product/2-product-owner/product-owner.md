# The product owner: open the black box

Product owners know how the business works. That is their strength. In my experience, many of them stay out of the technical side, and some do not use AI at all. **But the point is not to be smarter than AI. The point is to make your own ideas better.**

The CEO shapes a vision. The product owner should know the domain better than the CEO, so they work on this vision until the best of it is left.

| Do | Don't |
|---|---|
| Go over your ideas again with AI | Treat AI and development as a black box |
| Look for edge cases, then decide which ones are real. AI does not know your customers | Leave them for the developers to discover |
| Bring a small demo to the team, with invented data | Let the demo replace the conversation with the team |
| Show the weaknesses of the idea | Hide them, and hope that nobody asks |
| Shape the documentation, so that the team knows the direction | Let AI write ten pages that nobody has read |
| Ask early which personal data the product needs, and who receives it | Say "that is technical" when it is about personal data |

A product owner does not have to read code. They should understand what a decision costs, what can go wrong, and how the team checks the result.

## A demo from the product owner is good news

It is a chance to find new features, to improve the idea together, and then to build it in a better and cleaner way. AI can help at each step, but it does not decide:

| Step | What AI can do | What the product owner does |
|---|---|---|
| 1. Understand the vision | Ask questions, and find what is unclear | Write down the problem, and for whom it is |
| 2. Attack the idea | List edge cases and reasons why it could fail | Decide which ones are real, and ask users when unsure |
| 3. Show it | Build a small demo | Choose the one decision that the demo should help with |
| 4. Talk to the team | Nothing. This is a talk between people | Show the demo, its weaknesses and the open questions |
| 5. Write it down | Draft the rules and examples for the documentation | Read every line, and be responsible for it |

After that, the developers build the feature. They may take the idea from the demo, but they do not have to take its code.

## Personal data: why the product owner must be involved

I have seen this: a product owner does not know how personal data moves through the application, or what it means to build with the GDPR in mind from the start. Then the whole application becomes more complex and harder to design. Some questions have a legal answer, others need a technical one. **Somebody has to ask them before the design, not after it.**

## The glue: one vision, one documentation

CEO, product owner and developers need something that holds them together: the same vision and the same documentation. AI makes this easier, because a product owner can work in the same repository as the developers:

1. **Change:** the product owner clones the repository and changes the documentation with AI. The ticket links to it.
2. **Review:** the product owner reads every line. A developer reads it too, and then it is merged.
3. **Tell:** the product owner explains the decision to the team, in a meeting or in the team chat.
4. **Compare:** the developer's agent gets the latest documentation, looks for places where the code does not match, and proposes a fix.
5. **Release:** the developer reviews the code, the tests pass, and the new version goes out.

**A change in the documentation is now a chain reaction.** Agents read it and act on it, so one wrong sentence can become wrong code. In our [documentation example](../../../../examples/same-code-different-docs/README.md), an agent repeated an outdated plan as a fact in every run. That is why the documentation gets a review like code, and why the agent reports the differences before it changes anything. Sometimes the code is right, and the documentation is wrong.

## What research says

- A study asked 885 product managers at Microsoft how they use AI. Among those who do not manage a team, **73 % write or improve documents with it, 35 % collect ideas, and only 12 % build prototypes or code.** So a demo is still a chance that few people use. Many were careful with important work such as specifications, because they stay responsible for it.
- In interviews with 22 people from product teams, AI prototypes made the work between roles faster. But there is a risk: people polish the design, and forget to ask whether it is the right idea.

The first study comes from one company, and the second one is small. [Sources and limits](../../../../SOURCES.md).

---

Previous: [The CEO](../1-ceo/ceo.md) · [Overview](../from-prototype-to-product.md) · Next: [The two architects](../3-architects/architects.md)

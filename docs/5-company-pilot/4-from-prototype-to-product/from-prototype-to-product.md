# From prototype to product: who is responsible for what

With AI, almost everybody can build an application now: a CEO on a Sunday, a product owner before a meeting, a student in the first week. **That is good news.** Ideas become visible in hours, and people who know the problem can show what they mean.

It creates one new question, and most companies have not answered it:

> **When does a prototype stop being a toy, and who says so?**

## The line

It is not about code quality. It is about **who gets hurt if it is wrong.** One "yes" is enough, and it is no longer a toy:

- [ ] Does somebody else depend on it?
- [ ] Does it contain real data about people, customers or the company?
- [ ] Can it change money, permissions or important data?
- [ ] Can people outside the company reach it?
- [ ] Would somebody notice if it stopped tomorrow?

**Everybody may say "this is not a toy anymore".** The person who built it must not decide that alone, because it is hard to judge your own work.

## The roles

Each role has its own page: what to do, what not to do, a story, and an opinion. Read yours first, and then the one of the person you work with most.

| Role | Strong at | Dangerous when | Starts with | Ends where |
|---|---|---|---|---|
| **[CEO, manager](1-ceo/ceo.md)** | Goal, money, courage to decide | They think the prototype is almost finished | A product owner, before the first prompt | The choice of architecture. And: they do not release their own prototype |
| **[Product owner](2-product-owner/product-owner.md)** | Knowing the problem and the people | They treat AI and development as a black box | The shared documentation, and small prototypes with invented data | Real users or real data |
| **[Solution architect](3-architects/architects.md)** | Unblocking the business when a problem goes across domains. Turning a vision into a solution that fits | They design everything on paper before anybody has tried the idea | The CEO's vision, before the first prompt | Deciding alone what the business needs |
| **[Platform architect](3-architects/architects.md)** | Knowing what the company can run, secure and pay for | The platform becomes a reason to say no to every new idea | The tech stack and the guardrails, before the first prompt | Deciding whether the idea is worth building |
| **[Vibe coder](4-vibe-coder/vibe-coder.md)** | Speed, fresh ideas, no fear of starting | Nobody can explain how it works | Tools for themselves, experiments, drafts | The line above |
| **[Software engineer](5-software-engineer/software-engineer.md)** | Making it safe, testable and easy to change | They refactor again and again, but the complexity stays | The handover, and better before it | Deciding alone what the business needs |
| **[DevOps engineer](6-devops-engineer/devops-engineer.md)** | A place where every idea can be seen quickly, and removed cleanly | Only they know how it works, or a prototype gets access to real systems | The platform and the guardrails, before the first prototype | Deciding whether a feature is good |
| **[Forward deployed engineer](7-forward-deployed-engineer/forward-deployed-engineer.md)** | Building with the customer, at the customer | They become irreplaceable, or every customer gets a special solution | One real problem at one customer | When the solution should become part of the product |

One person can have several of these roles. Then it helps to ask: "Which hat am I wearing right now?"

How the roles work together in a first pilot: [the pilot team](../2-pilot-team/pilot-team.md). What holds all roles together is [one vision and one documentation](2-product-owner/product-owner.md#the-glue-one-vision-one-documentation).

## The handover

In my experience, three things are missing in almost every prototype: **the vision, the documentation, and the source of truth,** the one place that is right when two documents disagree. So the builder gives six answers, not perfect code:

```markdown
# Handover: [name]
1. The vision in two sentences: which problem does it solve, for whom, and what will be better?
2. The source of truth: where is the documentation, and which document is right when two disagree?
3. Three examples: this goes in, this must come out.
4. Which data does it use? Real or invented?
5. What do I know is wrong or missing?
6. Which parts did AI write that nobody has read?
```

Then engineer and product owner decide together:

| Decision | When |
|---|---|
| **Rebuild it** | It showed the right idea, but nobody understands the code. The prototype is then a specification, not a foundation |
| **Keep it and secure it** | Small, few users, and an engineer has read all of it |
| **Let it be a toy** | It is useful for one person. Write the line on it: no real data, no other users |
| **Stop it** | It answered its question. That is a success |

**Do not punish the builder.** If a handover feels like an exam, the next prototype goes live in secret.

---

Previous: [Eight weeks, step by step](../3-eight-weeks/eight-weeks.md) · [Overview](../company-pilot.md) · Next: [The CEO](1-ceo/ceo.md)

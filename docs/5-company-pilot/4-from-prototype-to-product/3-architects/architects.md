# The two architects: gateways for an idea

Every new idea, also one from the [CEO](../1-ceo/ceo.md), goes to two people before the first prompt.

- **The solution architect** asks: does this solve a problem, and does it fit the systems we already have? They are also the [first door](#my-view-the-first-door-to-knock-on) for problems between domains
- **The platform architect** asks: can we run it, secure it and pay for it?

**No architect in the company?** Then a senior engineer asks these two questions. The questions are important, not the title.

## The solution architect

| Do | Don't |
|---|---|
| Be the first door for problems that several domains share | Solve the problems inside one domain, and take the work away from its team |
| Unblock the business, then give the solution back to the domains | Become the person everybody waits for |
| Ask which problem it solves, before you talk about technology | Judge an idea by its keywords, or by a nice demo |
| Draw which systems and which data the idea touches | Notice after the demo that two other systems must change |
| Show a simpler option, and what each option makes harder | Say only yes or no |
| Let a small prototype answer what paper cannot | Design everything before anybody has tried the idea |
| Write down the decision, and what would change it | Keep the reasons in your head |

Two pages help here: [choose the simplest design](../../../3-architecture/2-choose-the-simplest-design/choose-the-simplest-design.md) and [record decisions](../../../3-architecture/5-review-and-decisions/review-and-decisions.md).

### My view: the first door to knock on

If you have a problem, the solution architect is the first door to knock on. They are responsible for the problems that every domain has. **Their job is essentially to unblock the business when a problem goes across domains.**

### An example: three copies of one address

An invented example from the tool library. Lending, membership and billing each store the address of a member. A member moves house and tells only one of them. Now the reminder goes to the old address, and every team says: "Our part works."

| Step | Who |
|---|---|
| **Find the real problem:** three copies of one address, and nobody owns it | Solution architect, with one person from each domain |
| **Decide who owns it:** membership. The others ask, and do not store a copy | Solution architect proposes, the domains agree |
| **Build it,** each team in its own part | The teams |
| **Write it down,** so that the next team and the next agent know it | Solution architect |

**With AI, this door is more important.** An agent works fast inside one domain and does not see the next one. So three teams can build three solutions for the same problem in one week. AI can also help here: it can read the documentation of all domains, and list where the same word means different things. The decision who owns something stays with people.

**Which door is right?** A problem inside one domain belongs to its team and its product owner. A problem between domains belongs to the solution architect. In a large company, there may also be an enterprise architect, who looks after the whole landscape. The titles differ from company to company. What matters is that **somebody owns the space between the domains.**

## The platform architect

| Do | Don't |
|---|---|
| Say what we can run today, what is missing, and what it costs | Use the platform as a reason to say no to everything |
| Give every builder an agent file that fits our tech stack | Send a long document that nobody reads |
| Put the limits into permissions and the pipeline | Trust that everybody follows a rule file |
| Offer one easy and safe way to a prototype, together with the [DevOps engineer](../6-devops-engineer/devops-engineer.md) | Make the safe way so slow that people build in secret |
| Decide where company data may go, before somebody sends it | Find out from an invoice which AI tools people use |

## One idea, two answers

An invented example from a tool library. The CEO wants an AI agent that calls every member who brings a tool back late.

| | Solution architect | Platform architect |
|---|---|---|
| **Asks** | How many tools come back late, and why? | Where would the calls and the phone numbers go? |
| **Finds** | Most members simply forget the date | No phone service is approved, and every call contains personal data |
| **Says** | "The problem is real. This solution is too big" | "Not with real members. With invented ones, yes" |
| **Next step** | Send a normal reminder one day before, and count the late tools for four weeks | Prepare a prototype only if the reminder is not enough |

The idea goes back to the drawing board and comes back smaller. The CEO keeps the goal, and nobody builds an agent for something that a message can solve.

## What they can stop

They can stop **real users and real data**. They cannot stop **the idea**. If an answer is no, the idea goes back to the drawing board and may come back later. And "we cannot run it today" is not always a no: the architects say what is missing and what it costs, and the CEO decides about the money.

## My view: without gateways, every idea comes to life

The architects are a sounding board for an idea, from the big picture down to the technical side. Does it solve something? Are our people and our systems able to run it? If yes, go on. If not, back to the drawing board.

**This must also hold for the CEO.** If a CEO can change the company however they want, there are no guardrails at all. Then every idea comes to life: somebody throws everything at it, including the kitchen sink, and AI generates a prototype. It should not be like that.

## What research says

- **Three things stay human:** the decision, the responsibility, and writing the guardrails. 22 people from industry and research agreed on this in a discussion in 2026. One of them said: "It should never be 'the AI did it'."
- **How closely must a person look?** The same group had a simple measure: the more uncertain a decision is, and the more expensive it is to change later, the closer you look.
- **The danger is a tired yes.** If architects accept the proposals of AI like a cookie banner, they slowly lose their own picture of the system.
- **AI helps architects** most with ideas and comparing options, with first drafts of documents, and with finding knowledge. That is the result of a review of 33 studies. The risks are answers that do not fit the situation, extra work to repair them, and data protection.

Read this with care: the first three points come from one group discussion, not from a measurement. [Sources and limits](../../../../SOURCES.md).

---

Previous: [The product owner](../2-product-owner/product-owner.md) · [Overview](../from-prototype-to-product.md) · Next: [The vibe coder](../4-vibe-coder/vibe-coder.md)

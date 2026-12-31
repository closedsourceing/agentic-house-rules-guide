# Fears and honest answers

Collect the fears of your own company first, before anybody presents a tool. Each fear gets one of three answers: **a limit**, **a check**, or **"we don't know yet"**. The third one is allowed.

| Fear | What is true | What the pilot does |
|---|---|---|
| **"Our data will leak"** | A real risk. It depends on the tool, the contract and what people paste into it | *Limit:* one approved tool, a list of allowed data, no personal data and no secrets. Security and data protection agree **before** the start |
| **"AI writes bad code"** | Sometimes. It can look good and still be wrong | *Check:* tests agreed first, small changes, human review. [What to expect](../../1-foundations/foundations.md) |
| **"Nobody will understand the code"** | Possible, if people merge what they do not understand | *Limit:* whoever merges must be able to explain it. [How one team talked about this](../../2-working-with-agents/2-teach-how-and-why/teach-how-and-why.md#a-true-story-how-will-we-understand-the-code) |
| **"AI does something nobody approved"** | Possible, if it has too many permissions | *Limit:* few permissions, and people confirm. In [our test](../../../examples/approval-screen/real-model-test.md), the attacks failed, but a normal misunderstanding showed a gap. That is why you test |
| **"It believes outdated information"** | Yes. In [our small test](../../../examples/same-code-different-docs/README.md#results), it repeated an outdated plan as a fact every time | *Check:* clean up the documentation first |
| **"The costs will explode"** | Price per use says little. Failed attempts and review time cost money too | *Limit:* a budget. *Check:* cost per **accepted** task |
| **"We will depend on one provider"** | Partly true for every tool | *Limit:* rules, documentation and tests stay in your repository, not in the tool. Write down how you would change the provider |
| **"Our people will lose their jobs"** | A pilot guide cannot promise anything here. Silence makes the fear bigger | *Management answers before the start:* what happens with the time we save? "We don't know yet" is better than a nice sentence |
| **"Young developers will not learn anymore"** | A serious question. Reviewing needs experience | *Limit:* regular tasks without AI, and explaining changes together. *Check:* ask them |
| **"Management will watch every step I take"** | Usage data can show a lot about a person | *Limit:* only team numbers. Agree on it with HR and, if there is one, the works council, before the start |
| **"It is not legal"** | Depends on the use. Writing software is usually a different case from judging applicants or customers | *Check:* your own experts. See below |

## A true story: what I really heard

| What I heard | What I answered |
|---|---|
| **"What do we do if AI does something unexpected?"** | The fear is right. But the cause was often the way people used AI: without care, and without a separate place for it. So build a [lab](#my-view-first-a-lab-then-a-product) first |
| **Developers:** "I don't know what the AI is doing", and "How will we understand the code?" | You don't know what a junior developer is doing either, until they open a pull request. Then you review it, and ask. [The whole story](../../2-working-with-agents/2-teach-how-and-why/teach-how-and-why.md#a-true-story-how-will-we-understand-the-code) |
| **Product owners** who see AI and development as a black box, where they are not involved | That is not true. Nobody has to be smarter than AI. Use it to improve your ideas, to find edge cases, and to show the team the direction. [More about this](../4-from-prototype-to-product/2-product-owner/product-owner.md) |

All three have the same answer in the end: **look inside.** Fear gets smaller when people see a real task, a real mistake, and how it was found.

## My view: first a lab, then a product

I have seen people do wild things with AI. Nobody had set up an environment where AI could run isolated. Nobody had built a lab first, and then tested things out.

**A company needs a direction, a strategy and the tools for this AI renaissance.** Most do not think about it. Sometimes the pressure is too high to ship something, instead of collecting knowledge first.

### A first lab

It can be small. What matters is that a mistake there hurts nobody:

- [ ] **A separate place:** a container or a machine of its own, not somebody's laptop with all passwords on it
- [ ] **No way to production,** and no company accounts
- [ ] **Invented data only**
- [ ] **A limit** for money and time, and an off switch
- [ ] **Everything can be wiped,** and set up again in minutes. The [DevOps engineer](../4-from-prototype-to-product/6-devops-engineer/devops-engineer.md) can build it
- [ ] **A question for each experiment,** and one page where everybody writes down what they learned

Try the bad things on purpose there: a wrong document, a hidden instruction, a task that is not clear. The [failure modes](../../3-architecture/4-failure-modes/failure-modes.md) are a good list.

### And if AI does something unexpected?

1. **Stop it.** Everybody may do that, without asking first.
2. **Look at what it changed,** and undo it.
3. **Write down** what happened, without looking for somebody to blame.
4. **Find the missing limit,** and make a test of it, so that it [cannot happen again unnoticed](../../2-working-with-agents/7-learn-from-mistakes/learn-from-mistakes.md).

In a lab, this is a good day: you have learned something, and it cost nothing.

## What surveys say

- **Developers:** in the Stack Overflow survey of 2026, about six in ten sometimes avoid AI, and they name different reasons. 17 % are afraid to lose their skills or to train their own replacement, 15 % have moral doubts, and 13 % worry about privacy or security.
- **Workers in many jobs:** only 21 % feel that their concerns about new technology are taken seriously. That is from a survey of 40,500 people by a staffing company.

So the first step costs nothing: ask, write the fears down, and answer each one. [Sources](../../../SOURCES.md).

## One point about EU law

*Checked on 29 December 2026.* Companies in the EU that use AI systems at work must take measures to support the AI knowledge of their staff (AI Act, Article 4). This has applied since 2 February 2025. The European Commission says that no certificate and no fixed level is required, and that companies can keep an internal record of their training ([source](../../../SOURCES.md)). So write down who learned what in week 1. It costs little.

## What we cannot answer for you

- Whether AI will make **your** team faster. That is what the pilot is for.
- Whether the result will still be true in a year. Tools change, so put a date on your decision.

---

[Overview](../company-pilot.md) · Next: [The pilot team](../2-pilot-team/pilot-team.md)

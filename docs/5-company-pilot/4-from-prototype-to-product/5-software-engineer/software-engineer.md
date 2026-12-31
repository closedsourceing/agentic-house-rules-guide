# The software engineer: master of the craft

AI writes code faster than any engineer. So the engineer has to know what AI does not know: what the software is for, where it is strong, and where it is weak.

| Do | Don't |
|---|---|
| Refactor to find complexity and remove it | Refactor to make the code look nicer, or to add design patterns |
| Let AI translate business rules from English into C# | Let AI guess a business rule that nobody has written down |
| Let AI write tests in a loop, and search for edge cases that no document describes | Believe a green test before you know what it checks |
| Automate the way from code to release | Build, deploy, and find the bugs later |
| Work in small steps, find mistakes early and fix them fast | Collect changes for one big release |
| Ask which question a demo answers, then build it cleanly | Say "this is bad code". A demo was never meant to be good code |

The engineer also sees what is missing in a demo: access rights, errors, load, data protection, a way back. They draw the border between the [agentic and the business part](../../../3-architecture/6-agentic-and-business/agentic-and-business.md). And they are **responsible** when it runs at three in the morning.

## A true story: build it, deploy it, find the bugs later

I have seen projects without a real build pipeline. The software was built and deployed, and that was all. Nobody checked whether the unit tests ran, or how much of the code they covered. The plan was simple: you will find the bugs later.

Today we have the tools to do it differently. We can improve software many times in a short period. Call it a sprint, as always. **Catch it early, fix it fast, deliver quality.** That is where the engineer should be.

## Fast, because it is smooth

"Slow is smooth, and smooth is fast" sounds like the opposite of speed with AI. It is not. The engineer gives old habits away, such as writing every test by hand. What makes it smooth is the loop around the code:

1. **The rule comes from the business.** The product owner writes cases with expected results.
2. **AI translates** them into code and tests, and looks for edge cases that are missing.
3. **New edge cases go back** to the product owner. Only they can say what should happen.
4. **The pipeline runs everything** on each change: build, unit tests, integration tests. Red means stop.
5. **The engineer reviews** the change, and tries the important parts by hand.

**One warning.** If the same AI writes the code and the tests, both can contain the same misunderstanding, and everything is green. That is why the expected results come from a person. And coverage shows which code was executed, not that the result is right.

## My view: AI gives us back time

Building software was often slow, and the skills of the engineers were not the reason. Juniors sometimes delivered really good results. Seniors saw problems early and tried to fix them. **What was missing was time.**

A lot of it was lost on the way from the top of the company to the developer. There was no [glue](../2-product-owner/product-owner.md#the-glue-one-vision-one-documentation) between CEO, product owner and developer. Information went through many rounds of protocols and rituals, and sometimes the developer did not even know the vision.

This is where AI really shines, **if the documentation is in one place.** Demos, prototypes, proofs of concept and a first small product come much earlier. And the way from a document to a finished feature gets shorter. Finished means: with guardrails, documentation, tests and, where AI is part of the product, evals that measure its answers.

## My view: an AI review needs guardrails too

I have seen tools for reviewing pull requests that send the raw change to a language model, and that is almost all they do. The developers then have to add the context themselves, or the review is not useful. Even then, the AI always finds an issue, also where there is none.

An AI review can still help: it catches the obvious things early, so that people have time for [the difficult questions](../../../2-working-with-agents/2-teach-how-and-why/teach-how-and-why.md#a-true-story-how-will-we-understand-the-code). But give it rules like any other agent:

- **Give it context:** the purpose of the change, the rules of the project and the decisions behind them. The change alone is not enough.
- **Allow "nothing found".** If you ask for problems, you get problems.
- **Ask for evidence:** the line, the input, and what goes wrong. Best is a test that fails. Without evidence, it is only an opinion.
- **It advises, a person decides.** Tests may stop a change. An opinion of an AI may not.
- **Know where your code goes,** and who may store it.

## What other engineers struggle with, and what they do

AI writes more of the code, so more of the engineer's work is directing and checking.

| Problem | What studies found in 2025 and 2026 | What engineers do about it |
|---|---|---|
| **Directing and checking takes time** | Eleven developers were observed at work. They spent about a third of the time on writing prompts and checking answers | Plan before the code, and give the agent only a few tasks at a time |
| **You answer for code you did not write** | Engineers describe this as a new part of their role, while company rules are often unclear | Stay in control of the design, and read what the agent changed |
| **AI is weak at business rules** | In one study, 15 engineers called it unsuitable for business logic, and 2 called it suitable | Get the rule from the product owner first |
| **The same correction again and again** | Engineers describe this in online discussions | Turn it into an instruction file, a test or a hook |
| **Fear of losing skills** | 17 % sometimes avoid AI for this reason, or because they do not want to train their own replacement. In a test with 54 students, those with an agent understood their code less | Do some work without the agent, to keep the map in your own head |

**Read this with care.** Most of the studies are small, and the last column shows what engineers do, not a proof that it works. [Sources and limits](../../../../SOURCES.md).

---

Previous: [The vibe coder](../4-vibe-coder/vibe-coder.md) · [Overview](../from-prototype-to-product.md) · Next: [The DevOps engineer](../6-devops-engineer/devops-engineer.md)

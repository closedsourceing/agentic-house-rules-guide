# Agentic House Rules

**AI may come in. It follows our rules.**

The agentic shift in practice, for everybody who builds software with AI: from the CEO to the vibe coder.

AI agents change how we build software: they write more and more of the code. We want that help, but on our terms. A rule that is only written down is a request. So this guide shows how to build rules that the house itself enforces, with architecture, tests, permissions and people who can say no.

> **As AI writes more of the code, architecture has to limit what it can get wrong and expose the mistakes it still makes.**

## Try it now, with one question

What should an organization do with agentic AI, and who does what? Collect public sources about it in a folder, with [these five questions](skills/README.md#check-your-organization). Then open the folder with your agent, for example Claude Code or Codex, and ask:

```text
Read all files about this organization. Tell its leaders, in at most 900 words: their story, the one most important gap
you see that agentic AI could help to close, how sure you are, what each role (CEO, product owner, architect,
software engineers, DevOps, the people who do the work) should do first, and when to stop.
Name the file for each fact. Change nothing.
```

**This question is our method in a few lines.** With a strong model, it even [beat our own skill](examples/one-company-with-ai/README.md#the-analyst-against-one-good-question). Use only public files: the question has no barrier that protects internal documents. For those, use the [organization check](skills/README.md#check-your-organization).

The answer is a view from outside, and it can be wrong. Take it into a conversation, and ask: "Which line is wrong?"

## What your company gets

Some companies are afraid of AI and wait. In others, people already use it, and nobody has set limits. This guide is a way between the two: **start small, set real barriers, and decide with facts.**

- **A plan for a first pilot** with one team, with clear reasons to stop
- **One page for each role:** what to do, what not to do, and where the responsibility ends
- **A way to build systems** in which AI proposes and the business decides
- **Two checks** that you can run yourself: one for a project, one for a whole organization
- **Templates to copy,** and the same words for the same problems

**We test our own advice.** For example, we asked an agent 42 times to break a rule of its own instructions. It tried in 36 runs, and each time only a real barrier stopped it. [The test](skills/README.md#what-this-check-can-do-and-what-it-cannot).

**What it cannot promise**

- **No company has worked with this guide yet.** So we do not say that you will be faster
- The tests are small: mostly one small model, and invented companies
- It does not replace your experts for security, law and data protection
- Sometimes the honest answer is that you do not need AI for your problem

## Everybody in the house has a rule to keep

| You are | You decide | Start here |
|---|---|---|
| **CEO, manager** | The goal, the budget, and when we stop | [Bring the vision to life](docs/5-company-pilot/4-from-prototype-to-product/1-ceo/ceo.md) |
| **Product owner** | What "done" means, and what must not change | [Open the black box](docs/5-company-pilot/4-from-prototype-to-product/2-product-owner/product-owner.md) |
| **Architect** | The structure and the limits | [Gateways for an idea](docs/5-company-pilot/4-from-prototype-to-product/3-architects/architects.md), then [Architecture](docs/3-architecture/architecture.md) |
| **Software engineer** | What gets merged, whoever wrote it | [Master of the craft](docs/5-company-pilot/4-from-prototype-to-product/5-software-engineer/software-engineer.md) |
| **DevOps engineer** | Where an idea can be tried, and wiped clean again | [From vision to a link](docs/5-company-pilot/4-from-prototype-to-product/6-devops-engineer/devops-engineer.md) |
| **Vibe coder** | What the prototype should show | [Good or bad?](docs/5-company-pilot/4-from-prototype-to-product/4-vibe-coder/vibe-coder.md) |

A role page takes about five minutes to read.

## What brings you here?

| Your situation | Read this |
|---|---|
| We are careful, and want to try AI with one team | [A first AI pilot](docs/5-company-pilot/company-pilot.md) |
| Somebody built an application with AI, and now people want to use it | [From prototype to product](docs/5-company-pilot/4-from-prototype-to-product/from-prototype-to-product.md) |
| Where could AI help our company? | [One company, today and with AI](examples/one-company-with-ai/README.md), then [check your own](skills/README.md#check-your-organization) |
| Is our project ready for agents? | [Check your own project](skills/README.md#check-your-own-project) |
| I want to build something new | [New ground](docs/4-new-ground/new-ground.md) |

**The easiest way:** open this repository with Claude Code or Codex, and start with [three questions](skills/README.md).

## Four house rules

1. **Specify.** No spec, no change in behaviour. Write down what "done" means, what must not change, and an example that can be checked. A person approves it before the agent starts. [When you need a spec](docs/2-working-with-agents/8-no-spec-no-code/no-spec-no-code.md).
2. **Constrain.** Give the agent the smallest set of tools, permissions and choices that lets it do the job.
3. **Verify.** Check the result with something that did not write it: a test, a type, a query, a person.
4. **Learn.** Turn every mistake into a check, so that it can happen only once. [How the loop works](docs/2-working-with-agents/7-learn-from-mistakes/learn-from-mistakes.md).

## See the rules at work

| Example | What it showed |
|---|---|
| [Same code, different documentation](examples/same-code-different-docs/README.md) | With outdated documentation, an agent repeated an old plan as a fact in every run |
| [Approval screen](examples/approval-screen/README.md) (.NET) | Attacks failed, but a normal request found a gap in our own design |
| [Same page, five steps](examples/same-page-five-steps/README.md) | How a typical AI-made page gets a purpose: text, colour, graphics, fonts, personality |
| [One company, today and with AI](examples/one-company-with-ai/README.md) | How an agent shows an invented company where AI can help, using only approved documents |

These are small tests with their limits written next to them. You can repeat them. After each change, [automatic checks](CONTRIBUTING.md) run the rules of the examples, and notice when a page no longer fits its code.

## Reading paths for developers and architects

| | **Software developer** | **Architect, or becoming one** |
|---|---|---|
| Your question | How do I use agents without losing control? | How do I design systems that stay safe when AI is wrong? |
| 1 | [Foundations](docs/1-foundations/foundations.md) | [Choose the simplest design](docs/3-architecture/2-choose-the-simplest-design/choose-the-simplest-design.md) |
| 2 | [Working with agents](docs/2-working-with-agents/working-with-agents.md) | [Reference architecture](docs/3-architecture/3-reference-architecture/reference-architecture.md) |
| 3 | [Architecture for AI-written code](docs/3-architecture/1-ai-written-code/ai-written-code.md) | [Failure modes](docs/3-architecture/4-failure-modes/failure-modes.md) |
| 4 | [Approval screen](examples/approval-screen/README.md), an example that runs | [Review and record decisions](docs/3-architecture/5-review-and-decisions/review-and-decisions.md) |
| You finish with | A rule file, cleaner documentation, tests that notice a broken rule | A design you can defend, and your first decision record |

## How the guide is built

```mermaid
flowchart LR
  F["1. Foundations<br/>what to hand over"] --> W["2. Working with agents<br/>specify and guide"]
  F --> A["3. Architecture<br/>limit and expose"]
  W --> X["Try it yourself<br/>same code, different docs"]
  A --> N["4. New ground<br/>what to build next"]
  W --> C["5. Company pilot<br/>bring a team along"]
  A --> C
  T["Templates"] -.-> W
  T -.-> A
  T -.-> C
```

Every topic has its own folder, and its page has the same name as the folder. So each page keeps its own name in the knowledge graph.

```text
docs/
  1-foundations/            which tool, when, and when not
  2-working-with-agents/    documentation, rules, specs, comparing tools, learning and untangling systems
  3-architecture/           design levels, reference architecture, failure modes, review
  4-new-ground/             agent interfaces, own frameworks, languages, proofs, projects
  5-company-pilot/          a first AI pilot, from prototype to product, and one page for each role
  templates/                files to copy
skills/                     for your company: first questions, and checks for your project and your organization
examples/
  same-code-different-docs/ what an agent understands with good and bad documentation
  same-page-five-steps/     a typical AI-made page, fixed one decision at a time
  one-company-with-ai/      an invented company, today and with AI: what each role has to do first
  approval-screen/          an agent proposes, code checks, people decide (.NET), tested with real models
site/                       the website: one page that says what this guide is for
decisions/                  why this repository is built this way
SOURCES.md                  where the facts come from, and how they were checked
AGENTS.md                   short instructions for coding agents, with versions and tests
quality.json                what is checked, and how long facts are valid
```

Quick links: [Website](https://closedsourceing.github.io/agentic-house-rules-guide/) · [Templates](docs/templates/templates.md) · [Decisions](decisions/decisions.md) · [Sources](SOURCES.md) · [Lessons](LESSONS.md) · [Changelog](CHANGELOG.md) · [How we keep our own rules](CONTRIBUTING.md)

## About this guide

**Status: first draft, December 2026.** The pilot guide is a proposal, and its page says so. This repository starts with one commit, because the guide was written in a private one. The [changelog](CHANGELOG.md) shows how it grew.

**Who speaks here?** Where the text says "I" or "my view", it is the owner, who told it to an AI agent. The agent wrote it down in plain English, and some of its own ideas stayed in, because the owner agreed. The rest is a draft by the agent, made from the owner's plan and from sources. The owner has merged every change, but has not finished the full review yet.

Tools change quickly. Facts that age are dated, and [SOURCES.md](SOURCES.md) says where each one comes from and how well it was checked. All companies, projects and people in the **examples** are invented. Sections called **"A true story"** are real experiences of the owner, told without names. Some details are left out or more general, to protect the people in them.

## Licence

[MIT](LICENSE)

# Teach how and why

An agent needs two kinds of knowledge. Keep them apart, because different people own them and they change at different speeds.

| | Skills: **how** | Domain documents: **why** |
|---|---|---|
| Explain | A technology or procedure in *this* codebase | The business: words, rules, exceptions |
| Example | "How we add a database migration" | "A loan can be extended once, unless another member is waiting" |
| Owner | Developers | Developers together with business experts |
| Goes wrong when | The technology or convention changes | A business rule changes |

## Rule files, skills and documents

*Checked December 2026.*

- **A rule file** is read at the start of the work. `AGENTS.md` is an open format that several coding agents read. Claude Code uses `CLAUDE.md`; recent versions also read `AGENTS.md`, by default only when there is no `CLAUDE.md`. Keep this file short.
- **A skill** is a folder with a `SKILL.md` file. The agent first sees only its name and description, and loads the rest when the task needs it. Use it for longer instructions.
- **A domain document** is normal documentation. Link to it from the rule file.

**More context is not always better.** A 2026 study of repository context files found that they consistently raised cost and the number of steps. Files written by developers gave a marginal gain and generated files a marginal loss, and neither effect was statistically significant ([source and limits](../../../SOURCES.md)). So do not generate a long file and forget it. Write what the agent cannot find out from the code.

## A small skill

```markdown
---
name: add-migration
description: Add or change a database table with EF Core migrations. Use when a task changes an entity or the schema.
---

1. Change the entity and its configuration.
2. Create the migration. Do not edit migrations that are already merged.
3. Read the generated SQL. Stop and ask if it drops a column or a table.
4. Run the integration tests.

Why: old and new versions run side by side during deployment, so every
migration must also work with the previous version of the code.
```

The last paragraph matters most. With the reason, an agent or a new colleague has a chance to handle a case the steps did not foresee.

## A small domain document

```markdown
# Loan extension
Owner: lending team. Checked against the code: 2026-12.

- A member can extend a loan once, for 7 days.
- Not possible if another member has reserved the item.
- Staff can override this. The override needs a reason and is logged.

Why: popular tools were blocked for weeks before this rule existed.
Not the same as: a *renewal*, which concerns the membership.
```

Short, dated, owned, and it includes the exception and the confusing word.

## Ready-made skills

You do not have to write every skill yourself. [agent-skills](https://github.com/addyosmani/agent-skills) by Addy Osmani (MIT licence) is a collection for the whole development process. These five fit this guide:

| Skill | Helps you to | Our page |
|---|---|---|
| `documentation-and-adrs` | Record decisions and find documentation that no longer matches the code | [Clean before you connect](../1-clean-before-you-connect/clean-before-you-connect.md) |
| `source-driven-development` | Check an approach against official documentation | [Foundations](../../1-foundations/foundations.md) |
| `code-simplification` | Remove complexity without changing behaviour | [Teach when not to](../3-teach-when-not-to/teach-when-not-to.md) |
| `constraint-driven-development` | Write down your quality limits and notice when an agent lowers them | [Architecture for AI-written code](../../3-architecture/1-ai-written-code/ai-written-code.md) |
| `deprecation-and-migration` | Replace and remove old systems | [Untangle the spaghetti](../6-untangle-the-spaghetti/untangle-the-spaghetti.md) |

Install one skill at a time, for example:

```bash
npx skills add addyosmani/agent-skills --skill documentation-and-adrs
```

**Do not install all of them because you can.** The agent sees the name and description of every installed skill in each session. Also treat a skill like any other dependency: read it first, because your agent will follow it. General skills explain *how*. The *why* of your business must still come from you.

*Selected from their descriptions in December 2026. We have not measured whether they improve results.*

## My view: pointers for the AI, pointers for the team

**Skills are technical pointers for the AI. Documentation is business pointers for the whole team.**

A product owner comes with an idea and a user story. A good architect finds the gaps and points to a direction the product owner had not thought of. That works only if the business knowledge is written down where everybody can read it.

I hope AI will help more with this in the future.

## A true story: "How will we understand the code?"

I explained to other developers what skills and agent files such as `CLAUDE.md` are. I used AI itself to show it, with real tasks: fixing a bug, or deploying to a development cluster. I also showed them where AI could speed up their daily work.

Two worries came up: *"I don't know what the AI is doing"* and *"How will we understand the code?"*

I answered with a comparison. **You don't know what a junior developer is doing either, until they open a pull request.** Then you review the code. Even after that, you sit down, learn what was changed, and comment if something is not clear.

In many companies, nobody has enough time to do this properly. Now AI can scan the pull request first and catch the obvious things early. Then people have more time for the difficult questions.

It is no guarantee. There will still be bugs with AI, as there are with humans. We have never written bug-free software.

**Before you let AI review a pull request,** read why [an AI review needs guardrails too](../../5-company-pilot/4-from-prototype-to-product/5-software-engineer/software-engineer.md#my-view-an-ai-review-needs-guardrails-too).

---

Previous: [Clean before you connect](../1-clean-before-you-connect/clean-before-you-connect.md) · [Overview](../working-with-agents.md) · Next: [Teach when not to](../3-teach-when-not-to/teach-when-not-to.md)

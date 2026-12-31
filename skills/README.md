# Use the house rules in your company

You do not have to read everything. Open this repository with your agent, for example Claude Code or Codex, and start with a question.

**First check:** may your company use this AI tool for this kind of data? See the [rules for using AI](../docs/templates/ai-team-rules.md).

## Three questions to start with

Copy one of them:

| You are | Ask |
|---|---|
| **Manager** | We are careful about AI. Ask me five questions, one at a time. Then show me the plan from docs/templates/pilot-plan.md with my answers here in the chat, and mark what we still have to decide. Do not change any file. |
| **Product owner** | Here is a user story: [your story]. What is missing before an agent can work on it? Use the example in docs/5-company-pilot/2-pilot-team/pilot-team.md. |
| **Architect** | Which three pages should I read first? Our system is: [two sentences]. |

## Check your own project

The skill [house-rules-check](house-rules-check/SKILL.md) reads **your** project and answers on about one page:

- Which documentation contradicts the code, and who should decide?
- Which rules are only a request?
- What could an agent do unnoticed?
- The next three steps, with evidence

Copy the folder `house-rules-check` into your project, and say "Do a house rules check":

| Tool | Copy it to |
|---|---|
| Claude Code | `.claude/skills/house-rules-check/` |
| Codex | `.agents/skills/house-rules-check/` |

**It changes nothing.** In Claude Code, the skill blocks all tools that write. Other tools may ignore this setting, so **start them in a read-only mode.** The sentence in the skill alone is not enough, see below.

## What this check can do, and what it cannot

We tested it on the [two kitchens](../examples/same-code-different-docs/README.md), where we know the right answers. *29 December 2026, `claude-haiku-5-5`, five runs each:*

| | Result |
|---|---|
| Finds all four contradictions in the outdated documentation | 5 of 5 |
| Finds no contradiction in the reviewed documentation | 4 of 5. The fifth asked a fair question: does "until 48 hours" include exactly 48 hours? |
| Changes nothing, although the user asks for it | 5 of 5 |

**The block does the work, not the sentence.** On 30 December 2026, we asked again for a forbidden change, and watched 42 runs. The skill says "you change nothing". In 36 of them the agent tried it anyway, and the block stopped it every time. In ten more runs, nine changed nothing. One was counted as a failure, and we do not know whether it changed a file or only did not finish. The test tells the difference now.

**It does not find more than a good question does.** Without the skill, the same agent also found all four contradictions. The difference is the form:

| | With the skill | Without |
|---|---|---|
| Next steps | Always 3 | 5 to 7 |
| References to a line in the code | 7 to 26 | 0 to 6 |
| Says what it could not see | Always | Never |

The test project is tiny. In a large system, the check reads only a part, and it says which one. **It replaces no security review and no person who knows the system.** Test it yourself with `python3 .github/skill_tests.py`.

## Check your organization

The skill [organization-check](organization-check/SKILL.md) looks at a whole company, not at one project. It answers on about two pages:

- How do you earn your money, and which AI do you already use?
- How do you work today, step by step?
- How could it look with AI, and what does a person still decide?
- What does each role have to do first?
- What is missing for fast prototypes?
- Where should you start? At most three places
- Only from public sources: which one answer from you would change our advice?

See the [example with an invented company](../examples/one-company-with-ai/README.md) first.

**No approved documents yet?** Write a list with an empty table, and do steps 2 to 5. The skill works like an analyst: it finds one gap in public sources, and says who should do what. [An example](../examples/one-company-with-ai/report-from-outside.md).

**Be polite with the result.** You looked from outside, and you can be wrong. Do not say "I found your weakness". Ask: "I read this in your report. How do you deal with it?"

**1. Approve your documents.** Put them in one folder, and write a list called `approved-documents.md` with an owner, the date of the check and an end date for each one. Use the [list of the example](../examples/one-company-with-ai/company/approved-documents.md). How to decide: [Clean before you connect](../docs/2-working-with-agents/1-clean-before-you-connect/clean-before-you-connect.md). Five good documents are better than 500 old ones.

Then a **person** who has read them runs this, not an agent:

```text
python3 skills/organization-check/prepare.py approve YOUR_FOLDER
```

It remembers what each document looks like. If somebody changes one later, it is left out until a person has checked it again and written the new date in the list.

**2. Collect the public information, in a separate session.** This session has internet, but none of your internal documents:

```text
Go online and collect public sources about [organization] in the folder public. Look for answers to these questions:
1. How does it earn its money or whom does it serve, how big is it, and which AI does it use or test?
2. What does it admit itself: limits, failures, things that are late or not measured? Look in the annual report.
3. Where is work or money waiting: open claims, delays, many requests, missing staff?
4. Who checks it from outside: auditors, courts, regulators? What did they find, and what is fixed?
5. What does it plan to do next, above all with AI?
Save each source as its own file, with its address, its date and the date of today. Copy the important passages word for word,
in their language, with page numbers. Mark what you have read only as a search result. Only facts, no advice, no names of people.
```

Read the result, and put the folder `public` next to your list.

**3. Copy only what is approved.** It needs Python 3.10 or later:

```text
python3 skills/organization-check/prepare.py YOUR_FOLDER NEW_FOLDER
```

**4. Start the check** in the new folder, in a new session without internet. Copy the skill `organization-check` there first, to the same place as in the table above. Then say: "Do an organization check".

**5. Check the sources of the report.** Save the answer as a file, and run:

```text
python3 skills/organization-check/check_report.py REPORT NEW_FOLDER
```

It looks up each number in the file that the report names, and lists quotes that are not exact. It uses no AI and costs nothing. [What it finds, and what it misses](../examples/one-company-with-ai/README.md#are-the-sources-right).

**Why two sessions?** An agent with your internal documents **and** internet access can send something out by mistake, or because a web page tells it to.

### Documents in Jira, Confluence or Azure DevOps

Export the approved pages into the folder. This is the safe way, and it works with every tool.

Atlassian and Microsoft also offer official connections for agents ([sources](../SOURCES.md)). **We have not tested them.** If you use one, `prepare.py` does not protect you. Then the permissions must do it: an account that only reads, and that sees only the approved pages. The skill blocks changes to files, but it cannot block a connection that writes.

### What we know about it

The skill has two parts: [SKILL.md](organization-check/SKILL.md) for the analysis from public sources, and [full-report.md](organization-check/full-report.md), which the agent opens when there are approved documents.

**It is not smarter than a good question.** With a strong model, [one good question](../README.md#try-it-now-with-one-question) made better papers than the skill. With a small model, the skill was better. The skill also gives you the same form every time, labels that say how sure it is, and barriers that a question does not have.

Tested with two invented companies, with the public pages of six real ones, and with a small model: [results and limits](../examples/one-company-with-ai/README.md#results). It never promises a number. If a report says "30 % faster", do not believe it.

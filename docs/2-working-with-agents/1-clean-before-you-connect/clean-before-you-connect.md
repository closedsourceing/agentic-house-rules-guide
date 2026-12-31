# Clean before you connect

People who have worked on a system for years know which wiki page is wrong. An agent does not. It may treat a page from four years ago as the truth, and use it to write new code.

So review the documentation **before** you connect it.

## First clean-up

List the documents the agent would read. Give each one a decision:

| Decision | When | Action |
|---|---|---|
| **Keep** | Somebody checked it against the current code | Add an owner and the date of the check |
| **Fix** | Mostly right and still useful | Correct it now, or keep it out until it is corrected |
| **Archive** | Explains history only | Move it where the agent does not read |
| **Delete** | Wrong, duplicated or without a reader | Delete it. Version control remembers |

Start with documents about things that are expensive to get wrong: business rules, permissions, data formats, deployment.

If two documents disagree, do not let the agent choose. Find the person who knows, then delete one.

## Keep it clean

A single clean-up lasts a few months. After that, make documentation part of each change:

1. The agent changes the code.
2. In the same pull request, it **proposes** the matching documentation update, or states that none is needed and why.
3. A person reviews both and merges.

The agent must not merge its own documentation. Otherwise one mistake becomes a "fact" that later agents read and repeat.

Text for your pull request template:

```markdown
## Documentation
- [ ] Updated in this pull request: <files>
- [ ] Not needed, because: <reason>
```

**Let a check remind you.** This repository lists which page describes which code. If the code changes and the page does not, the pipeline stops the change or asks for a reason. [How it works](../../../CONTRIBUTING.md).

## A quick test

Ask the agent five questions about your system that you can already answer. Ask it to name the document behind each answer. Every wrong answer shows you a document to fix, or one that is missing.

Want to try the effect first? [Same code, different documentation](../../../examples/same-code-different-docs/README.md) is a small project for that. In our first small test, the agent noticed when documentation and code disagreed. But it believed an outdated plan that the code could not contradict.

## A true story: the bug it really found

In one project, we had reviewed the documentation before we let the AI work with it. Later I had a bug: generated PDF files were named after a technical ID, like `<guid>.pdf`, instead of the object they were created for.

I described the problem, and the AI really found it. That was my "aha" moment: it suddenly seemed to know what was going on in the project.

I still did not take its word for it. I checked the fix with a unit test, an integration test and a manual test in Postman. Then I opened a pull request and reviewed the diff.

It is not perfect. What it still gets wrong is overengineering: it builds more than the task needs. Good documentation tells an agent how the system works. It does not tell it when to stop.

---

[Overview](../working-with-agents.md) · Next: [Teach how and why](../2-teach-how-and-why/teach-how-and-why.md)

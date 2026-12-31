# Teach when not to

Most instructions tell an agent what to do. Agents also need to know when to stop. Asked for a small feature, they often return an interface, a factory, an options class and a retry policy. Each part looks professional. Together they are code that somebody must read, test and maintain.

## Why it happens

You ask for a feature, and nothing in the request says "keep it small". Many public examples show patterns at full size, without the problem that justified them. And the agent does not maintain the code next year. You do.

## What to do

1. **Write down when *not* to use a pattern.** "Use the repository pattern carefully" does not help. "Do not add a repository around `DbContext` if it only forwards calls" can be checked in review.
2. **Always name the exception.** A rule without one will be broken for good reasons, and then ignored.
3. **Start from real mistakes.** Add a rule when you have corrected the same thing twice.
4. **Keep it short.** Every rule costs attention. Remove rules that no longer catch anything.
5. **Enforce what matters elsewhere.** A rule file is advice, not a barrier. Claude Code's documentation says this about its own rule files: they are context, not enforced configuration. Use analysers, architecture tests, permissions and review for anything that must hold. See [Architecture for AI-written code](../../3-architecture/1-ai-written-code/ai-written-code.md).

Use the [example rule file](../../templates/when-not-to-rules.md) as a starting point. Take the few rules that match mistakes you have seen, not all of them.

## Does it work?

Do not believe it because it sounds sensible. **We have not tested the example rules above.** Test yours: give an agent the same task several times, with and without the rules, and compare whether the result works and how big it is. Include one task that really needs a pattern your rules discourage. Then you also see when they do harm.

We tested our own `AGENTS.md` like that. In one tempting task, an agent was right in 10 of 10 runs with the file, and in 3 of 10 without it. But when we removed only the rule that seemed responsible, it was still right in 10 of 10. **The file helped, and our explanation was wrong.** [See the result](../../../CONTRIBUTING.md#change-an-agent-file).

## A true story: events in disguise

In an event-sourced system, AI sometimes bloats a projection, the part that turns events into data for reading. It adds several `if` statements to one method. It looks fine, but these branches are really **events in disguise**: one event carries an enum, and the projection has to work out what happened.

What was needed instead: several small commands and events, each covered by unit tests, and orchestration where the steps belong together.

In simpler cases that would be overkill, and one `if` is fine. But I don't like branching that nobody needed and nobody explained: "here is an enum, do something with it".

Without proper guidance, AI can make you believe that it is doing well.

A small invented example:

```csharp
// Before: the projection must guess what happened
void Apply(OrderChanged e)
{
    if (e.Type == ChangeType.Shipped) view.Status = "On its way";
    else if (e.Type == ChangeType.Cancelled) view.Status = "Cancelled";
}

// After: the event says what happened
void Apply(OrderShipped e) => view.Status = "On its way";
void Apply(OrderCancelled e) => view.Status = "Cancelled";
```

In an existing system, `OrderChanged` is already stored and cannot simply be deleted. Keep a handler for the old events, or translate them into the new ones when they are read.

---

Previous: [Teach how and why](../2-teach-how-and-why/teach-how-and-why.md) · [Overview](../working-with-agents.md) · Next: [Same task, several agents](../4-compare-agents-fairly/compare-agents-fairly.md)

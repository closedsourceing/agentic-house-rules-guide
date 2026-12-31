# Untangle the spaghetti

**Understand, test, then change.**

A lot of software that earns good money is tangled. It grew under time pressure, and skilled people keep it running every day. What was missing was the time to clean it up. AI can now give teams some of that time.

## Do not start with a rewrite

Old code often holds business rules that nobody wrote down. The strange `if` in line 400 may be a mistake. It may also be the agreement with your largest customer. A rewrite loses such rules, and you notice when the customer calls.

AI adds a second risk: without clear structure and review, it can produce new spaghetti faster than ever.

## Step by step

| Step | AI helps with | A person decides |
|---|---|---|
| **1. Choose** one small part that hurts and changes often | Finding what depends on it | Whether it is worth the effort |
| **2. Understand** it | Explaining the code, listing rules and special cases | Which rules are real: ask the business |
| **3. Protect** it with tests of the current behaviour | Writing many test cases quickly | Which cases matter |
| **4. Replace** it behind a clear boundary | Writing the new part | Where the boundary goes |
| **5. Compare** old and new with the same input | Finding and grouping differences | Which difference is a fix and which is a mistake |
| **6. Remove** the old part | Finding what is left | When it is safe |

Then take the next part. The system keeps working all the time, and you can stop after any round and still be better off.

**Do not skip step 6.** Two versions of the same rule are worse than one ugly version.

## Tests that describe, not judge

In step 3 you record what the code does **today**, even if it looks wrong. This is called a characterization test.

```csharp
[Fact]
public void Orders_of_exactly_100_get_no_discount()
{
    // Looks like a mistake: the price list says "from 100".
    // Current behaviour. Ask sales before changing it.
    Assert.Equal(0m, Discount.For(orderTotal: 100m));
}
```

Do not repair and restructure in the same change. If something breaks, you want to know which of the two caused it.

If you use real data to compare old and new, remove personal data first.

## If you maintain such a system

You know which report runs on the last day of the month, and which field means something else than its name says. No agent can read that in the code. **You are the best person to lead AI through this system.** Begin by writing down what only you know.

And be proud of it: you make a system safer while people are using it.

## A true story: two frontends that were almost the same

In one project, there were two frontends for two groups of users. They were separate projects, but they had the same structure, the same components and the same UI library.

We moved them into one monorepo. A lot of boilerplate disappeared, components were reused, and the HTTP calls were centralised. The output was still the same, with less code.

The biggest gain was for the team. Before, the knowledge was split between two applications that were almost the same. Afterwards, both frontend developers knew how to work with the code, and they shared their knowledge in one place.

**Duplicated code also duplicates knowledge, and sooner or later the two copies differ.**

---

Previous: [Same stack, different system](../5-let-ai-teach-you-the-architecture/let-ai-teach-you-the-architecture.md) · [Overview](../working-with-agents.md) · Next: [Learn from mistakes](../7-learn-from-mistakes/learn-from-mistakes.md)

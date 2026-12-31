# Architecture for AI-written code

An instruction asks. A boundary refuses. The more code you did not write yourself, the more you need boundaries.

## Put each rule where it is strongest

```mermaid
flowchart LR
  I["Rule file<br/>asks"] --> T["Types and compiler<br/>refuse at build"]
  T --> C["Tests in CI<br/>refuse at merge"]
  C --> R["Human review<br/>judges meaning"]
  R --> D["Database and permissions<br/>refuse at run time"]
  D --> M["Monitoring<br/>shows the rest"]
```

For every important rule, ask: **what is the earliest place that can refuse a violation?** If the only answer is "the rule file" or "somebody will see it in review", the rule is weak.

| Rule | Weak | Stronger |
|---|---|---|
| Do not mix up a loan ID and a member ID | Naming convention | Two different types |
| The domain does not know the database | Sentence in the wiki | Separate project and an architecture test |
| An item has only one open loan | Check in the application | Unique constraint in the database |
| Never delete production data | "Be careful" | The agent's account has no such permission |

## Two small examples in C#

The domain is an invented tool library, where members borrow items such as ladders and drills.

**Types that refuse a mistake.** If both IDs were a `Guid`, swapping them would compile. Here it does not:

```csharp
public readonly record struct LoanId(Guid Value);
public readonly record struct MemberId(Guid Value);
```

**A test that refuses a dependency** (xUnit, no extra library):

```csharp
[Fact]
public void Domain_does_not_use_infrastructure()
{
    string[] forbidden = ["ToolLibrary.Infrastructure", "Microsoft.EntityFrameworkCore"];

    var references = typeof(Loan).Assembly
        .GetReferencedAssemblies()
        .Select(assembly => assembly.Name);

    Assert.DoesNotContain(references, name => forbidden.Contains(name));
}
```

**Types are not a cure.** One 2026 study found that static types did not help agents to solve more tasks, and that agents rarely ran the type checker by themselves. C# was not part of it. So use a type to refuse *one specific mistake*, run the build automatically after each change, and treat a suppressed warning as a finding in review. More in [New ground](../../4-new-ground/new-ground.md#which-programming-language-is-best-for-ai).

The limit of the dependency test: it sees which assemblies the compiled code really uses, not unused references in the project file.

## Shape the codebase for review

- **One reason per pull request.** Reviewers miss mistakes in large changes, whoever wrote them.
- **Modules with a small public surface.** An agent can work inside one module, and a person can review the border.
- **One way to do common things.** Agents copy what they find. Three styles in the codebase produce a fourth.
- **Protect the checks.** A change to tests, CI, permissions or migrations needs a named reviewer. Otherwise the easiest way to pass a check is to change it.
- **A way back.** Prefer releases you can undo, and separate risky data changes from code changes.

This does not mean adding every boundary now. Begin with the mistake that would hurt most. The [rules against overengineering](../../templates/when-not-to-rules.md) apply to architects too.

---

[Overview](../architecture.md) · Next: [Choose the simplest design](../2-choose-the-simplest-design/choose-the-simplest-design.md)

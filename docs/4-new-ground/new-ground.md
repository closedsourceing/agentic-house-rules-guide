# New ground: what can we build now?

*Checked December 2026. This page ages faster than the others, and it contains opinions.*

AI makes writing code much cheaper. So the question changes from "can we afford to build it?" to **"do we want to maintain it, and can we prove that it is better?"**

## Interfaces that an agent can compose

A chat window is a poor place to compare ten offers. An agent can now answer with a form, a table or a chart. Three open projects work together: [A2UI](https://github.com/a2ui-project/a2ui) describes a screen as data, [MCP Apps](https://github.com/modelcontextprotocol/ext-apps) shows your interface inside a chat client, and [AG-UI](https://github.com/ag-ui-protocol/ag-ui) carries the events between agent and application. AG-UI has a .NET SDK.

**The safe design is the one we know:** the agent chooses from components that you built. Our [approval screen](../../examples/approval-screen/README.md) shows it. If people do the same thing every day, a fixed screen is still better.

## Your own library or framework

A small team can now build one in weeks. But the model has never seen it, and you maintain it for years. **A better first step is a thin layer on top of something popular:** your components, your rules, and error messages that say how to fix the problem. For an agent, a good error message is an instruction at the right moment.

## Which programming language is best for AI?

An open question. The evidence is uncomfortable for everybody who has a favourite:

- At the same difficulty, agents solved about 65 % of the tasks in statically typed **and** in dynamically typed languages. C# was not included. ([Evil Martians](https://evilmartians.com/chronicles/type-errors-cost-our-coding-agents-under-one-percent-of-their-time), 2026)
- With the same setup, they solved 70 % of the Python tasks and 40 % of the C# tasks. The C# tasks needed larger changes. ([SWE-Sharp-Bench](https://arxiv.org/abs/2511.02352), 2025)

**Do not change your language because of a benchmark.** Solving a small task is not the same as keeping a system healthy for ten years. Types still refuse certain mistakes, but only if the check runs automatically after each change.

## Code with a proof

A test shows that some cases work. A formal proof shows that a rule holds for all cases. AI may make proofs affordable: in a [2025 benchmark](https://arxiv.org/abs/2509.22908), models succeeded in 82 % of the cases in Dafny, but in only 27 % in Lean. It could be worth it for prices, permissions and money. A person must still write the right rule.

## Projects to try

| Build | Measure |
|---|---|
| An [approval screen](../../examples/approval-screen/README.md) (built) | Can it show something that is not in the catalogue? |
| A thin UI library with helpful errors | Does an agent make fewer mistakes with it? |
| The same small service in two languages | Correct runs, cost, review time |
| An analyser for one frequent mistake | How often does it still happen? |

**Before you build something new:** which problem does it solve, who maintains it in two years, how will you know that it is better, and how do you get out again? Compare it [in a fair way](../2-working-with-agents/4-compare-agents-fairly/compare-agents-fairly.md), and publish the result even if your idea loses.

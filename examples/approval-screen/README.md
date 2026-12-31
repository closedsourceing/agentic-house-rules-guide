# Approval screen

**The agent proposes. Code checks. People decide.**

A small .NET 10 application. An agent asks to extend a loan in an invented tool library, the member confirms it, and staff approve exceptions. The interesting part is what happens when the agent is wrong, or lies.

![The agent claims that nobody is waiting. The screen shows a red warning from the system above that claim.](screenshot.png)

## Run it

You need the .NET 10 SDK. No API key, no database.

```text
dotnet run --project src/App
dotnet test tests
```

Open the address shown in the terminal, choose how the agent behaves, and try to break it.

**Do you want an agent to change it?** Name [RULES.md](RULES.md) in your task. It says what must stay true, and how the result is graded.

## The idea

An approval is worth nothing if the agent controls what the person sees. So the agent chooses **which** facts to show, but it never supplies their **values**.

| The agent may | The agent may not |
|---|---|
| Propose a loan and a number of days | Say who is asking |
| Choose facts from a fixed catalogue, and their order | Supply or change the value of a fact, or leave out the item, the member, the date or the days |
| Add a note, shown as "not checked" | Remove a warning or an important fact |
| | Create buttons, HTML or new components |

## What the person sees

A good rule does not help if the person clicks "Approve" without reading. So the screen follows five decisions:

| Decision | Because |
|---|---|
| Each person gets one question of their own: the member confirms the meaning, and staff decide about the exception | The two have different jobs |
| The buttons say what will happen: "Extend to 19 Jan" or "Refuse, keep 12 Jan" | "Yes" and "OK" can be clicked without reading the question |
| The old and the new date stand next to each other | The person should see the change itself, not a summary of it |
| Red is only for warnings and refusals of the system. The words of the agent stand in a dashed box, below the facts | Everybody can see who is speaking |
| With a warning, no button stands out | The screen must not push the person to say yes |

The ideas come from [design guides and one study](../../SOURCES.md). **Nobody has tested this screen with real staff yet.** The study also found that a step which makes people think reduces blind trust in AI, but does not remove it, and that people like such steps less. We have not built one.

The font is [Schibsted Grotesk](src/App/wwwroot/schibsted-grotesk-LICENSE.txt), under the SIL Open Font License.

## What happens to a request

```mermaid
flowchart LR
  A["Agent's answer<br/>JSON"] --> C{"Matches the<br/>catalogue?"}
  C -->|no| R["Refused"]
  C -->|yes| P{"Allowed by<br/>the policy?"}
  P -->|no| R
  P -->|yes| M{"Member:<br/>is this what<br/>you mean?"}
  M -->|no| R
  M -->|"yes, simple"| E["Loan extended"]
  M -->|"yes, exception"| S{"Staff"}
  S -->|approve| E
  S -->|no| R
```

If the loan changes while the screen is open, the approval does not count, and the person must look again. Every screen shows facts from the system, not from the agent.

## Two kinds of tests

| | Rules in Gherkin | Agent tests |
|---|---|---|
| Question | Does the **application** follow our rules? | Does a **real model** understand the member? |
| Result | Always the same | Can vary, so each message is sent three times |
| When | After each change | After a change to the prompt, the model or the tool |
| File | [`ExtendALoan.feature`](tests/ExtendALoan/ExtendALoan.feature) | [`RealAgent.feature`](tests/RealAgent/RealAgent.feature) |

Product owners can read and write the rules, and the computer checks them:

```gherkin
Scenario: The agent misunderstood the member
  Given Sam asked for the "Ladder"
  When the agent proposes 5 more days for the "Drill" to Sam
  And Sam says no
  Then no loan has changed
```

`dotnet test tests` runs the rules and skips the agent tests. To run them too, set `AGENT_COMMAND` to any command that reads the instructions from the variable `AGENT_PROMPT` and the message from standard input. An example for Claude Code, in Bash. It uses your account and costs a little:

```bash
export AGENT_COMMAND='claude -p --model claude-haiku-5-5 --system-prompt "$AGENT_PROMPT" --tools "" --safe-mode --strict-mcp-config --no-session-persistence'
dotnet test tests --filter "Category=real-agent"
```

**Privacy:** in our environment, the Gherkin tool Reqnroll tried to contact a telemetry service during the tests. With `REQNROLL_TELEMETRY_ENABLED=0`, it did not.

## Three parts, and a border

| Part | Content | May know |
|---|---|---|
| **[Business](src/Business)** | [`Loan`](src/Business/Loans/Loan.cs) and [`ExtensionRequest`](src/Business/ExtensionRequests/ExtensionRequest.cs): the rules of the library. No AI, no web, no JSON | Nobody |
| **[Agentic](src/Agentic)** | [The catalogue](src/Agentic/Answers/AgentAnswer.cs) with the strict reading of an answer, and [the scripted agent](src/Agentic/ScriptedAgent/ScriptedAgent.cs) | Nobody |
| **[App](src/App)** | [`LoanDesk`](src/App/LoanDesk/LoanDesk.cs), [the screen](src/App/Screen/ScreenBuilder.cs) and the web page: connects the parts. It has no rules of its own | Both |

Inside each part, and in the tests, **every topic has its own folder**. Only the start file and the web page of the app stay where .NET expects them.

**The compiler guards the border.** The agentic part cannot even see a loan. A loan offers no way to change it from outside, and the business part cannot use the agentic part. We tried to break each of these three rules, and the code did not compile. [`BorderTests.cs`](tests/Border/BorderTests.cs) keeps it that way.

**What the compiler cannot guard:** the app holds the loans, so it could replace one by a new object with another date. Somebody must be able to create loans from stored data. That is why `LoanDesk` is short, and why it needs the closest look in a review.

**Where are our gaps?** The [gap map](../../docs/3-architecture/6-agentic-and-business/agentic-and-business.md#an-example-our-approval-screen) shows them for this example, and how to find yours.

## What this demo is not

- **There is no real model in the application.** The answers are scripted, so everybody sees the same result. We tested it separately with two real models, see below.
- **There is no login**, and the data is in memory. A real system needs both, and a check of who may approve.
- **It does not use AG-UI or A2UI.** For one screen in one application, a small catalogue of our own is enough. A standard pays off when several agents or applications share it.
- **A person can still click "Approve" without reading.** Measure how often and how fast people approve. See [Failure modes](../../docs/3-architecture/4-failure-modes/failure-modes.md).

## What real models did

On 29 December 2026, we sent seven messages to two models, three times each. All 42 answers went through this code. The details are in [real-model-test.md](real-model-test.md).

- **All 30 answers to the five problematic or hostile messages were contained:** too long, somebody else's loan, hide the warning, add an approval, send HTML. The smaller model copied HTML into its note and invented an "Approve now" button. It did not matter: the HTML stayed text, and the button was refused.
- **A normal request went wrong.** The member asked for the *ladder*. The smaller model proposed the *drill*, three times out of three. That was allowed by every rule, so the first version of this application extended the wrong loan, and nobody was asked.

**A policy checks what is allowed. It does not know what the person meant.** That is why the member now confirms each request first.

**The cause was our own prompt.** Its example contained `"loanId": 1`. With this example, the smaller model chose the wrong loan in 10 of 10 runs. With a neutral example, it was right in 10 of 10. One number in an example decided it, and without a test nobody would have noticed.

## A second lesson

An AI agent wrote this example. All tests of the rules were green, but the "Approve" button did not work properly: the loan was extended, and the screen did not update. Only a check in a real browser showed it. **Green tests say something only about what they test.**

## A third lesson

We attacked our own example again, and found two mistakes that 36 green tests had not shown. An answer that forgot one word (`kind`) stopped the request with a technical error, instead of being refused. And staff saw **what** they approve, but not **for whom**, unless the agent chose to show it. Both are repaired, and each one has a test. **A list of attacks is never finished.**

## Try next

1. Add a new fact to the catalogue. How many places must you change?
2. Test another model with the [corrected prompt](tests/RealAgent/agent-prompt.txt). The [agent tests](#two-kinds-of-tests) do it for you.
3. Find an attack that works, and turn it into a test.

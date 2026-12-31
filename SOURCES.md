# Sources

Last check: **29 December 2026**. Please check again before you rely on anything here.

**How it was checked**
- **Read**: the official page or the project's official source file was opened.
- **Search only**: seen in search results. The original page was not opened, so read it before you quote it.

| Fact | Source | Check |
|---|---|---|
| Use the simplest solution; this may mean no agentic system. Workflows follow predefined paths, agents direct their own process | [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (December 2024) | Read |
| Claude Code reads `AGENTS.md` by default only if there is no `CLAUDE.md`; needs version 2.1.277 or later. Rule files are context, not enforced configuration | [Claude Code documentation: memory](https://code.claude.com/docs/en/memory) | Read |
| `AGENTS.md` is an open format for guiding coding agents | [AGENTS.md project](https://github.com/agentsmd/agents.md) | Read; support in other tools: search only |
| Skills: a folder with `SKILL.md`, loaded in stages | [Agent Skills](https://agentskills.io/home) | Read (source on GitHub) |
| Claude Code loads project skills from `.claude/skills/`, and `disallowed-tools` blocks tools while a skill runs | [Claude Code documentation: skills](https://code.claude.com/docs/en/skills) | Read, and tested |
| Codex loads project skills from `.agents/skills/` | [Codex documentation: skills](https://developers.openai.com/codex/skills) | Search only, not tested |
| Atlassian offers an official MCP server for Jira and Confluence. Admins control what it can read and write | [Atlassian documentation](https://support.atlassian.com/security-and-access-policies/docs/understand-atlassian-rovo-mcp-server/) | Search only, not tested |
| Microsoft offers an official MCP server for Azure DevOps with a read-only mode. The hosted version is a preview | [Microsoft Learn](https://learn.microsoft.com/en-us/azure/devops/mcp-server/remote-mcp-server) | Search only, not tested |
| Contents, licence and install command of the `agent-skills` collection | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills), version 0.6.21 | Read (overview and descriptions, not every skill) |
| MCP 2026-07-28 removed protocol-level sessions and deprecated Roots, Sampling and Logging | [MCP changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog) | Read (source on GitHub) |
| Agent Framework is the successor to Semantic Kernel and AutoGen; supports .NET and Python | [Agent Framework](https://github.com/microsoft/agent-framework), [Semantic Kernel](https://github.com/microsoft/semantic-kernel), [AutoGen](https://github.com/microsoft/autogen) | Read |
| Evaluators for .NET, including relevance, groundedness and tool call accuracy | [Microsoft Learn: evaluation libraries](https://learn.microsoft.com/dotnet/ai/evaluation/libraries) | Read (source on GitHub) |
| .NET 10 is LTS, supported until 14 November 2028 | [.NET support policy](https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core) | Read |
| Reqnroll runs Gherkin scenarios in .NET; it is based on SpecFlow and supports .NET 10 | [Reqnroll](https://github.com/reqnroll/Reqnroll) | Read. Telemetry: observed in our own runs |
| MCP has an official C# SDK | [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) | Read |
| Context files raise cost and steps; effects on success were marginal and not statistically significant | [arXiv 2602.11988](https://arxiv.org/abs/2602.11988), version 3 | Read (summary and key passages) |
| AG-UI 1.0 with a .NET SDK, and how it relates to A2UI and MCP Apps | [AG-UI](https://github.com/ag-ui-protocol/ag-ui) | Read |
| A2UI 1.0 is the current version; it describes interfaces as data | [A2UI](https://github.com/a2ui-project/a2ui) | Read |
| MCP Apps: interfaces inside chat clients | [MCP Apps](https://github.com/modelcontextprotocol/ext-apps) | Read |
| Static types gave agents no measurable gain; ten languages, without C# | [Evil Martians](https://evilmartians.com/chronicles/type-errors-cost-our-coding-agents-under-one-percent-of-their-time) (November 2026) | Read |
| Agents solved 70 % of the Python tasks and 40 % of the C# tasks | [SWE-Sharp-Bench](https://arxiv.org/abs/2511.02352), version 3 | Read (summary); size of the C# tasks: search only |
| Success rates for code with proofs | [arXiv 2509.22908](https://arxiv.org/abs/2509.22908) | Read (summary) |
| 91 % of 200 audited vibe-coded applications had at least one vulnerability; no comparison with code written by people | [arXiv 2606.23130](https://arxiv.org/abs/2606.23130), version 4 | Read (summary and method) |
| "Vibe coding" was coined in February 2025 by Andrej Karpathy, for throwaway weekend projects | [Wikipedia](https://en.wikipedia.org/wiki/Vibe_coding) | Read. The original post was not opened |
| Forward deployed engineer: works for a company with a product, and helps to put it to use inside a customer's company, for a defined time | [Wikipedia](https://en.wikipedia.org/wiki/Forward_Deployed_Engineer) | Read |
| They write code at the customer, and should also improve the product; in 2026 this rarely happens at most companies. "One customer, many capabilities" | [The Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers), article from 2025 with a note from November 2026 | Read. The judgement of one author, not a study. How two teams work (first principle, end of a project) comes from their own statements in this article |
| Fixing a typical AI-made page in the order text, colour, graphics, fonts, personality; slop means that a generator made the decisions | [Squareblack: What is AI slop?](https://squareblack.com/what-is-ai-slop.html), Michał Malewicz | Read |
| Workers and AI: involved in redesigning their work, 96 % are willing to adapt (29 % if not). Leaders explain the change: 92 % are comfortable with it (15 % if not). 21 % feel that concerns about new technologies are taken seriously. Survey of 40,500 workers | [The Adecco Group](https://www.adeccogroup.com/our-group/media/press-releases/global-workforce-of-the-future-study-2026) (November 2026) | Read (press release, not the report). The company sells staffing and training |
| Managers who use AI openly and make it safe to try: employees report more value, more critical thinking and more trust. Study of 1,800 workers | [Microsoft: 2026 Work Trend Index](https://assets-c4akfrf5b4d3f4b7.z01.azurefd.net/assets/2026/05/2026_Work_Trend_Index_Annual_Report_050526-6_69fa654a0ab65.pdf) | Read (key passages). About managers, not only CEOs. The company sells AI tools |
| A clear AI position, a focus on users and a good internal platform make the positive effects of AI stronger; without a focus on users, the effect on a team can be negative | [Google Cloud: DORA AI Capabilities Model](https://cloud.google.com/blog/products/ai-machine-learning/introducing-doras-inaugural-ai-capabilities-model) (2025) | Read (article, not the report). About software teams. The company sells AI tools |
| Servant leadership goes together with psychological safety and a more positive attitude to AI. 467 employees in ten banks in Thailand | [Chompukum and others](https://ideas.repec.org/p/sek/iacpro/15717078.html), conference paper | Read (summary) |
| Product managers and AI: 73 % draft or improve documents, 35 % collect ideas, 12 % prototype or write code. They delegate work less when they are responsible for the result | [arXiv 2510.02504](https://arxiv.org/abs/2510.02504), October 2025 | Read (key passages). 885 people in one company, Microsoft, which sells AI tools. The percentages are for people who do not manage a team |
| AI prototypes speed up work between roles in product teams; risk of fast prototyping without enough reflection | [arXiv 2509.10652](https://arxiv.org/abs/2509.10652), version 3 (May 2026) | Read (summary and key passages). Interviews with 22 people |
| Eleven developers, observed for about 15 hours, spent 33.4 % of the time on writing prompts or checking AI answers | [arXiv 2610.33588](https://arxiv.org/abs/2610.33588), October 2026 | Read (summary) |
| Engineers direct the agent and answer for code they did not write, while governance often stays unclear | [arXiv 2612.41096](https://arxiv.org/abs/2612.41096), December 2026 | Read (summary and key passages). 18 engineers |
| Experienced developers plan first, give agents few tasks at a time and check the result. Business logic or domain knowledge: 2 answers "suitable", 15 "unsuitable" | [arXiv 2512.14012](https://arxiv.org/abs/2512.14012), version 2 (August 2026) | Read (summary and key passages). 13 observations and 99 survey answers, about AI use in 2025 |
| Developers put more effort into planning, let other agents review, and turn repeated corrections into instruction files, tests and hooks | [arXiv 2609.24234](https://arxiv.org/abs/2609.24234), September 2026 | Read (summary and key passages). 19 developers, and 102 discussions on Reddit |
| With a coding agent, people finished the first task more easily, but understood their code less | [arXiv 2607.26375](https://arxiv.org/abs/2607.26375), July 2026 | Read (summary). 54 students, not professionals |
| 41 % never avoid AI. The others name a reason: losing skills, or training an AI to replace them 17 %, morals or ethics 15 %, privacy or security 13 % | [Stack Overflow Developer Survey 2026](https://survey.stackoverflow.co/2026/ai) | Read (page about AI). 13,857 answers to this question |
| AI agents as forward deployed engineers: the best one solved 14 of 95 tasks. Finding unstated limits was the main problem | [arXiv 2610.22350](https://arxiv.org/abs/2610.22350), October 2026 | Read (summary). Simulated customers |
| AI agents as forward deployed engineers: at best 6.12 % of the runs reached the level of the human solution | [arXiv 2610.14539](https://arxiv.org/abs/2610.14539), version 4 (December 2026) | Read (summary). 49 cases from real projects, with a simulated customer |
| Customers of forward deployed engineers risk lock-in and leaking their knowledge, and need an exit plan | [The Register](https://www.theregister.com/ai-and-ml/2026/10/22/vendors-asking-forward-deployed-engineers-to-make-good-on-trillion-dollar-ai-bet/5304366) (October 2026), quoting Gartner | Read. The report from Gartner was not opened |
| Decisions, accountability and writing the guardrails stay human. Uncertainty and the cost of change show how closely a person must look. Risk: architects lose their own picture of the system | [arXiv 2609.30334](https://arxiv.org/abs/2609.30334), September 2026 | Read (summary and key passages). One focus group with 22 people from industry and research |
| AI helps architects with ideas and options, drafts of documents, and finding knowledge. Risks: answers that do not fit the context, rework, privacy | [arXiv 2510.22003](https://arxiv.org/abs/2510.22003), October 2025 | Read (summary). Review of 33 studies |
| Solution architecture is usually about one solution or initiative, enterprise architecture about the whole organization. The definitions differ | [Wikipedia](https://en.wikipedia.org/wiki/Solution_architecture) | Read |
| The font National Park is made after carved signs in American parks | [University of Kansas](https://news.ku.edu/2019/01/18/iconic-signs-inspire-new-typeface) | Search only |
| AI Act, Article 4: measures for the AI knowledge of staff, since 2 February 2025; no certificate and no fixed level | [European Commission: AI literacy](https://digital-strategy.ec.europa.eu/en/faqs/ai-literacy-questions-answers) | Read |
| EU AI Act: rules for high-risk uses apply from 2 December 2027, and for AI inside regulated products from 2 August 2028 | [European Commission: AI Act](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) | Read |

**About the study on context files.** Version 1 reported a stronger negative effect than version 3, so older summaries may overstate it. Other studies found different results. For example, [arXiv 2601.20404](https://arxiv.org/abs/2601.20404) reported lower running time with an `AGENTS.md` file. Treat the question as open and test it in your own repository.

**Security reading:** [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/) (December 2025; announcement read). For web applications: the [OWASP Web Security Testing Guide](https://owasp.org/www-project-web-security-testing-guide/) on how to test, and the [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) on how to build it safely (29 December 2026; both start pages read, not the guides).

**Our own tests.** The numbers in the [approval screen](examples/approval-screen/real-model-test.md) come from 42 runs, plus 40 for the prompt, on 29 December 2026. The numbers in [Same code, different documentation](examples/same-code-different-docs/README.md) come from six sessions on 28 December 2026. The limits of each test are listed there.

**Everything else** is opinion and experience, not research.

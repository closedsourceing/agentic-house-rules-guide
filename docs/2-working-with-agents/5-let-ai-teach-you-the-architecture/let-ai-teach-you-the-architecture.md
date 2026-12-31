# Same stack, different system

**Let AI teach you the architecture before it writes code.**

Two companies can use the same technology, for example .NET and JavaScript, and still build very different systems. The tools do not make a system good. The decisions do.

Often nobody wrote down *why* a decision was made. Then people copy the pattern without its reason, and so does an agent.

## Some ideas must be taught

Take **eventual consistency**: after a change, some parts of the system show the new state a little later than others. Few people discover this alone. Somebody has to explain it, preferably with an example:

> A customer changes their address. The order page still shows the old one for two seconds. Is this a bug? Who must know about it? What may never happen during these two seconds?

AI can now explain such ideas at any time, using **your** code and **your** documentation, and it does not mind the fifth question. This makes complex systems easier to learn.

It does not remove the complexity. Somebody still decides whether the system needs it, and checks what the AI says.

## Exercise: learn an unfamiliar codebase

1. **Ask for an explanation.** No code changes yet:

   ```text
   Explain how a change travels through this system, from the user's click
   to the stored data. Name the file for each step. Mark what you read in
   the code, what you read in the documentation, and what you assume.
   ```

2. **Check every claim in the code.** Open the files it names.
3. **Write down what it got wrong.** Each mistake shows an unclear name, a missing document or a surprise in the design.
4. **Ask people for the reasons.** The code shows what was built, not what was rejected.
5. **Record the main decisions** with the [decision template](../../templates/decision-record.md). If nobody knows the reason, write "reason unknown". Do not let AI invent one.

You understand a part when you can explain it to a colleague without the AI.

## Same structure, only the parts you need

If every service has the same structure, people and agents find their way quickly. But the same structure does not mean the same amount of code:

> **Every service has the same structure, but uses only the parts it needs.**

For example, a lookup service that only reads data has no write model. If it must store changes one day, everybody knows where the write model belongs.

Put this sentence in your rule file. Without it, an agent may copy the largest service and fill every folder. More on this in [Teach when not to](../3-teach-when-not-to/teach-when-not-to.md).

---

Previous: [Same task, several agents](../4-compare-agents-fairly/compare-agents-fairly.md) · [Overview](../working-with-agents.md) · Next: [Untangle the spaghetti](../6-untangle-the-spaghetti/untangle-the-spaghetti.md)

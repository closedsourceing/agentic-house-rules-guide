# The DevOps engineer: from vision to a link in a few days

An idea that runs only on one computer convinces nobody. The DevOps engineer builds the place where everybody in the company can try it. **The goal: an environment that is easy to switch on, easy to switch off, and easy to wipe clean.** That is what makes many small rounds possible.

| Do | Don't |
|---|---|
| Describe the whole infrastructure as code | Click it together by hand, so that nobody can repeat it |
| Make it possible to start again from zero at any time | Repair an old environment until nobody knows what is in it |
| Give every prototype its own environment and a short link | Let prototypes share one environment and break each other |
| Give it its own prototype database, filled with a standard set of invented data | Copy the production database, or connect to it |
| Remove it automatically after a few weeks | Let forgotten prototypes run, cost money and stay open |
| Let AI write the scripts, and review them before they run | Give an agent the keys to production |

## One round, from the vision to the decision

An invented example, with the [tool library](../../../../examples/same-page-five-steps/README.md): the CEO wants members to reserve a tool for the next weekend.

1. **Vision:** the CEO explains the idea to the product owner, in a talk or in a document.
2. **Specification:** the product owner writes the rules and examples. They are saved in a feature branch, together with the code that comes next.
3. **Build:** the developers build it with AI, inside the guardrails that already exist.
4. **Check:** the pipeline runs the same quality checks as for every other change.
5. **Deploy:** the branch goes to its own prototype environment, with a short link that works only inside the company. The prototype database starts empty and gets the standard invented data.
6. **Try:** everybody in the company can test it, also the CEO.
7. **Decide:** go on, change it, or stop. After that, the environment and its database are wiped.

**The standard data is part of the code.** So every prototype starts the same way, everybody tests with the same members and tools, and a clean start takes one command. Put the difficult cases in it too, such as a reserved tool or a member who is blocked.

Everything about this idea is in one branch: the vision, the rules, the code and the decision.

## My view: slow and steady wins the race

If a company has the resources, I would aim for this:

| What | My target |
|---|---|
| The pipeline and the prototype environment for one product, once | About two weeks: one to build it with AI, one to test it |
| From the vision to a link | Two or three days |
| From the vision to a decision | One week |

These are goals, not measured results. Without AI, the first step alone could take many weeks.

**Slow means: do not push it. Steady means: be steady in how you decide.** Then repeat the round until you have a finished product.

A prototype environment does not make a prototype a product. As soon as somebody depends on it, or real data goes in, [the line](../from-prototype-to-product.md#the-line) is crossed. And you do not always need Kubernetes: for one small application, a few containers are often enough.

---

Previous: [The software engineer](../5-software-engineer/software-engineer.md) · [Overview](../from-prototype-to-product.md) · Next: [The forward deployed engineer](../7-forward-deployed-engineer/forward-deployed-engineer.md)

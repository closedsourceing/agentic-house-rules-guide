# Vibe coders: good or bad?

**Neither. They are good at the beginning and in danger at the [line](../from-prototype-to-product.md#the-line).**

| Do | Don't |
|---|---|
| Start, experiment, and show ideas that nobody else had | Wait until you have learned everything |
| Find a real problem, and ask the people who have it | Rebuild an application that already failed in the past |
| Make it easy for the person who has to use it | Add clicks to the day of somebody who has no time |
| Decide who the screen is for, and what they should do first | Take the first answer of the AI, with its icons, colours and font |
| Change and remove things until the result has a purpose | Change only the colour, so that nobody sees the AI |
| Use invented data | Use real data about people, customers or the company |
| Say openly that AI built it, and what you do not understand | Act as if you could explain the code |
| Ask for help as soon as somebody else depends on it | Put it on the internet without a check |

"Vibe coding" means that you tell the AI what you want and no longer look at the code. The person who coined the word in February 2025 meant it for throwaway weekend projects ([source](../../../../SOURCES.md)). For that, it is wonderful.

**What we ask of a vibe coder is not to learn everything first.** It is to say honestly: "I built this with AI, I do not know how it works inside, and here is the line."

## A true story: an app for people who do not want an app

I once saw an application for appointments at small repair shops. It came from the experience of a customer, not from the daily work in a shop. It was complex, and it tracked a lot.

**But people who repair things do not want to track bookings. They want to repair, because that earns them money.** Many are not interested in software, and a small shop has nobody at a reception desk. A subscription where they have to click a few times is one more job for them. If the builder pays 200 dollars a month for AI tools, and three shops use the application, the bills grow faster than the income.

The builder knew how to write software. **So this is not about who can write code. It is about who understands the user.**

How I would design it, with two sides:

| Side | What they see |
|---|---|
| **The customer** | A short form: what is broken, where is it, or is it only a regular check? |
| **The repair shop** | No calendar to maintain. One message: "A repair is coming at 15:00. The parts arrived yesterday." |

Between them, an agent looks after the calendar, finds the right model, and suggests which parts to buy. The shop says yes or no.

**Start smaller than that.** Talk to five shops first. Send the messages by hand for two weeks. Only build what they miss when you stop. An agent that orders the wrong part costs real money, so it suggests, and a person decides.

I do not believe that many vibe-coded products will last. Too many are copies of games, web applications or services that nobody will pay for. The ones that last will start with the problem: **find it, solve it, make it easy to use, and then sell it.**

## A true story: you can see the signature

I regularly receive AI-generated work from people who are not developers: games, art and other things. All of it has the same problem. **You literally see the AI signature in the UI,** in the way it is presented.

Only a few experienced developers I know can use AI without this signature in the result. For me, this is the biggest misfit of all.

**The signature should not be there.** If all these vibe-coded applications show it, then nobody is making decisions. Code is only generated, without a purpose.

What I recognise first:

- **Icons:** the same well-known icon set again and again
- **Colours and font:** neon purple, or orange with black, and always the same font
- **3D:** three.js with its standard look and no rendering of its own, so every model looks familiar

**Without a decent UX concept, everything feels artificial.** I am critical of this. The technology is not the problem: many good applications use the same tools. The problem is that nobody thought about the people who use it, and no art went into it. The result is sloppy.

See it for yourself: [same page, five steps](../../../../examples/same-page-five-steps/README.md) fixes such a page, one decision at a time.

**How to use this:** when you see the signature, ask the builder about decisions before you ask about the code.

- Who is this screen for, and what should they do first?
- What did you change after the first answer, and why?
- What did you remove?

If there are no answers, removing the signature does not help. A new colour is not a decision. Go back to the purpose first, with a one-page [UX concept](../../../templates/ux-concept.md). And a clean UI is not proof of good work either: it still needs the same checks.

## My view: vibe coders have their own place

They can be content creators and entertainers, who use AI to make funny and crazy things. They bring new ideas for solving a problem, and sometimes they go where no technical person thought it was possible to go. They build wildly what exists only in their head. **It is a coin flip:** the result can be pretty good or pretty bad.

**But they should not call themselves professional developers.** A professional is responsible for what happens after the demo, and playing around with AI can do a lot of harm to other people.

Their ideas also have a limit. Most of them learned another job. So the next good idea may come next week or next month, not every day. That is fine, because it is not their job.

**Their other job is also their strength.** A nurse or a carpenter knows problems that no developer sees, because they live with them every day. One such idea can be worth more than ten ideas from somebody who only knows software.

## What research says

The risk is real too. A 2026 study audited 200 public applications that were built almost completely by AI agents. **91 % had at least one vulnerability,** often missing access control. The study does not compare them with applications written by people, so it does not say that people do it better. It says: do not put such an application on the internet without a check. [Source](../../../../SOURCES.md).

---

Previous: [The two architects](../3-architects/architects.md) · [Overview](../from-prototype-to-product.md) · Next: [The software engineer](../5-software-engineer/software-engineer.md)

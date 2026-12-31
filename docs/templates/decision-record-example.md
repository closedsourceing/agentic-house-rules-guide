# 0001: The model proposes, code decides

Status: accepted (invented example: a tool library)
Date: 2026-12-28
Decided by: architect and lending team

## Problem
Members ask in their own words to extend a loan. A model understands these messages well, but it can be wrong, and a message can try to manipulate it. A wrong extension takes a tool away from another member.

## Options
1. No model: improve the form.
2. The model calls "extend loan" directly, with the rules in the prompt.
3. The model returns a typed proposal. C# code checks the rules and decides.

## Decision
Option 3. The rules are few and exact, so code can check them completely. Option 1 stays available as the fallback.

## Consequences
- Good: rules are covered by unit tests, and a new model does not change them.
- Good: a manipulated message can produce a wrong proposal, but not a forbidden extension.
- Bad: each new action needs its own type and policy. This is slower than adding a sentence to a prompt.
- How we notice if it was wrong: the log shows how often staff overrule the policy.

## We would change this if
Most requests need judgement that cannot be written as rules. Then more of them should go to staff, not to the model.

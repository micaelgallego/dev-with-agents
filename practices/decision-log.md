---
id: decision-log
number: "1.3"
since: 0.1.0
experience: used
options:
  place: [private-repository, same-repository]
requires: []
related: [public-and-private, agent-session]
ask:
  - Is there something that cannot be public: names, machines, costs, customers?
creates: [docs/development/decisions.md]
---

# 1.3 A log of decisions

## The problem

In a conversation with an agent, dozens of decisions are taken in a day. The next session does not know them, and asks again
or decides the opposite.

## What to do

A table, with a row for each decision: number, date, what was decided, who approved it, and the reason. Also what was measured
and what was accepted knowing that it was not perfect.

```markdown
| # | Decision | Why |
|---|---|---|
| D12 | **Patches merge without a review; approved by the maintainer** (2026-12-27, #205) | The CI decides if they work. Accepted: nobody reads their notes |
```

Three things make it useful:

- **It says who decided.** What the agent chose by itself can be changed by the agent. What the person approved cannot.
- **It keeps what was discarded**, with its reason, so that nobody proposes it again.
- **It is written at that moment**, in the same turn in which it is decided.

## Options

**`place`**: `same-repository` (recommended if everything can be public), or `private-repository`, for a public product with
private details. See [`public-and-private`](public-and-private.md).

The reasons of the design are not here: they are in the proposal of each [change](specifications.md), next to the code.

## How to check it

- [ ] A new session can answer "why do we not use X?" without asking.
- [ ] Each row has a date, and a reason that is not "it is better".

## When not to use it

In a small project, the proposals of the changes may be enough.

## What we learned

- **A row is corrected, and not only added.** "In progress" was true for an hour, and stayed there for days.
- **Measures are decisions too.** "That service takes 7.2 GB, and 1.1 with this option" avoids discussing it again.

---
id: agent-session
number: "1.2"
since: 0.1.0
experience: used
options:
  machine: [dedicated, container, own]
  autonomy: [batches, each-change]
requires: []
related: [bot-account, decision-log, unattended-review]
ask:
  - Which machine can the agent use, and what else is on it?
  - Which decisions does the person want to keep?
  - In which language do they talk, and in which one is the repository?
creates: [AGENTS.md, CLAUDE.md, docs/development/process.md]
---

# 1.2 A session of the agent, and a person that decides

## The problem

An agent can write a feature in minutes. If a person has to approve each step, the person is the slowest part and ends up
approving without reading. If nobody decides anything, the project goes where nobody asked.

## What to do

One long session of the agent leads the development, and a person talks with it. The person says what they want, answers what
only they can decide, and tests the result. The agent does everything else, leaves a trace in GitHub, and does not wait
when it can go on.

The rules are in the repository, and not only in the conversation: a session can disappear at any moment, and the next one
starts from what is written.

## Options

**`machine`**: where the agent runs.

| Value | When |
|---|---|
| **`dedicated`** (recommended) | A virtual machine only for development, without data or credentials of production. The agent can start the whole system and break it |
| `container` | The project does not need Docker, or a machine is too much |
| `own` | Your computer. The agent sees all that you have: approve its commands |

**`autonomy`**: how often it asks.

| Value | When |
|---|---|
| **`batches`** (recommended) | The person approves a group of features. The agent takes the reasonable decisions, writes them down and goes on |
| `each-change` | At the beginning, or when a mistake is expensive |

## How

1. 👤 Prepare the machine: Git, Docker, the tools of the project and the session of the [bot](bot-account.md) in GitHub.
   With several projects, one session is responsible for each repository, and the others ask it with a message.
2. Write `AGENTS.md` at the root: what the project is, the rules that are never broken, how to work and where each thing is.
   Less than a page. `CLAUDE.md` can only say `@AGENTS.md`.
3. Write `docs/development/process.md`: how the project is developed and what the person decides. It is for whoever arrives
   from outside.
4. Agree on what the agent never does without the person. A good start: publish a version with something new, spend money,
   delete data, change who has access, and write outside the repositories of the project.
5. Discuss in the conversation, and leave the result written, with its reasons and what was discarded, so that it is
   [understood without the conversation](issue-to-merge.md#understood-without-the-conversation). A design discussed in the comments of a pull request makes
   both wait.

What the person can expect of each answer:

- The address of each pull request, as soon as it is opened.
- What has been checked and what has not. "It works" needs a measure.
- At the end, what is needed from them, in a short list. If nothing is needed, it says so.

## How to check it

- [ ] A new session, without the conversation, can say what the project is, what is pending and how to open a pull request.
- [ ] `AGENTS.md` has less than 60 lines.
- [ ] The machine has no credential of production.

## When not to use it

When the result cannot be checked with tests, and only a person can say if it is right. Then work in smaller steps.

## What we learned

- **The agent announced work and stopped.** The person came back hours later and nothing had been done. The rule that
  worked: if it does not need an answer, it goes on.
- **A measure changes the conversation.** "An upgrade is quick" was 100 seconds without service when it was measured.
- **The agent repeats what it believes.** It said twice that a limitation was for safety, and a question of the person showed
  that it was not coherent. Asking "why?" is part of the work of the person.
- **What is only in the session is lost.** A weekly task that depended on it needed [another way](unattended-review.md).

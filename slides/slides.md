---
theme: default
title: How to develop a web service in the coding agents era
info: An opinionated guide for one developer and a coding agent
class: text-center
transition: none
colorSchema: light
fonts:
  sans: system-ui, Liberation Sans, sans-serif
  mono: ui-monospace, Liberation Mono, monospace
  provider: none
---

# How to develop a web service in the coding agents era

<!-- The slides follow the order of the practices. Each one has its page in the repository, with the steps. -->

---

# An agent removes most of the ceremony

No estimates, no division of the work, no meetings to say how it is going, no days waiting for a review.

One person says what they want, and has it working the same day.

<v-click>

**But something has to answer the same questions:**

- How do you know that it works, if nobody has read the code?
- Who published that version, and why was it done so?
- How is it upgraded without losing data?

</v-click>

<!-- These questions were answered by people and by habits. Without them, each project discovers the answers again. -->

---

# An opinionated guide

A development process, and decisions of technology for web services, in one place.

- **It takes a position**: for each problem, one recommended way, with its reason
- **It is a common framework**: whoever arrives, a person or an agent, already knows how the project works
- **It is not all or nothing**: there are optional parts, and you can do something in another way

<br>

22 practices, from a real project of some 25 services. Each one says when **not** to use it, and what failed.

---

# For whom: one developer and a coding agent

<div class="grid grid-cols-2 gap-8 mt-6">
<div class="border rounded p-5">

**Now**

One person, who decides, and one agent, that does most of the work.

</div>
<div class="border rounded p-5 opacity-60">

**Later, perhaps**

Several developers, each one with their agent. It is not covered yet.

</div>
</div>

<!-- With several developers there are new questions: who decides, who approves, and how two agents do not get in the way of each other. -->

---

# The person decides, the agent does the rest

| | The agent | The person |
|---|---|---|
| What to build | Proposes, with measures | **Decides**, by groups |
| Code, tests, documentation | Writes them | Tries the result |
| Pull requests | Merge if the checks pass | Reads the ones they want |
| A new version | Rehearses it | **Says yes** |
| Accounts and credentials | Says which steps | **Does them** |

They talk in a conversation. **The result is always in the repository**, because a session can disappear at any moment.

---

# The agent has its own account

- Its name says that it is a bot, and its profile, who is responsible
- It can write, and **cannot change the rules**
- So the limits that the person sets are real

> What failed: the machine had the identity of a person in Git, and a new repository would have published their address.

---

# Everything is written down

The conversation is lost. What stays has to explain the result, **and how it was reached**.

| Question | Where is the answer |
|---|---|
| What does it do today? | The code, its tests and `openspec/specs/` |
| Why was it changed, and what was discarded? | `openspec/changes/archive/` |
| Why do we work in this way? | The log of decisions |
| What is missing? | The issues |

The reasons are in the **repository**, with the code. Issues only live in GitHub: who has a copy of the code does not see them.

---

# Issue, specification and pull request

<div class="grid grid-cols-3 gap-5 mt-4 text-xl leading-snug">
<div class="border rounded p-4"><b>Issue</b><br><i>What is missing</i><br><br>The reason, in two sentences, and a link to the specification.<br><br>For the discussion.</div>
<div class="border rounded p-4"><b>Specification</b><br><i>Why, and how</i><br><br>The facts, what was discarded and scenarios to test.<br><br>In the repository.</div>
<div class="border rounded p-4"><b>Pull request</b><br><i>What changes</i><br><br>The specification, the tests, the code and the documentation, together.<br><br>It says <code>Closes #42</code>.</div>
</div>

None of them needs the conversation to be understood. Without a change in behaviour, there is no specification, and the issue explains itself.

---

# How a change goes through them

| Step | What is left |
|---|---|
| **1. Issue** | `#42`: people copy the orders by hand every month |
| **2. Specification** | `openspec/changes/export-orders/`, in the branch of the change |
| **3. Test and code** | The test fails first. Then it passes |
| **4. Pull request** | It archives the specification, and says `Closes #42` |
| **5. Checks and merge** | The issue is closed. The scenarios join `openspec/specs/` |

The title of the pull request, such as `feat: export the orders`, gives the next version and its notes.

---

# When a change is large

One issue, one specification with its **design**, and one pull request.

- **A commit for each step**, that passes the tests of what it touches, in the machine of the agent
- **The whole CI at the end**: it decides the merge
- **What is independent goes apart**, and several can go at the same time

> What failed: a pull request for each step. Each one waited from 15 to 20 minutes of CI for the previous one, and most of the time was waiting.

---

# Specify before coding

An agent does what it has understood, very fast. A misunderstanding is not seen in the code: it is correct.

- Why, what changes, what is **not** included, and what was **discarded**
- Scenarios that can be tested
- When it is merged, they join the ones of the whole system

> What failed: closing the specification in another pull request. It was forgotten, so now the CI asks for it.

---

# Checks in place of a review

Nobody reads each line. Then something else has to say no, and the agent cannot remove it.

- **One** required check, that sums up all the others
- Tests of what people do, with the real components
- Checks of what is easily forgotten

> What failed: the upgrade test asked for pages, and passed. Signing in and writing during the upgrade did not work.

---

# As little own code as possible

An agent writes code almost for free. Maintaining it is not free.

| Feature | Code | Tests | Without it |
|---|---|---|---|
| Alerts | 0 | 40 | You know that something has failed when people complain |
| Batches | 935 | 355 | Each person writes a program that sends their requests |

With the last column, the person can decide.

---

# One script to deploy it

```bash
./product install | start | stop | status | logs
./product backup | restore | upgrade | uninstall
```

- One file, that only needs Docker
- Few options, explained. The secrets, generated
- It checks everything **before** changing anything
- A trial in minutes, with examples, and a production deployment, without them

---

# Upgrade while people use it

The new container starts next to the old one. If it does not work, the old one goes on.

| On one machine | Without an answer |
|---|---|
| Before | 81 to 101 seconds |
| When the entry changes | About 2 seconds |
| When it does not | 0 failed requests of some 9,000 |

And always a copy first, with a restore that is tested.

---

# Publish

- Each merge publishes a development image
- A pull request is always open with the next version and its notes
- **Something new** (`0.8.0`): the person says yes, after a rehearsal
- **Only corrections** (`0.7.1`): by itself, once a week, from its own branch

> What failed: a version every few hours. It tired the person who had to approve them.

---

# Dependencies, in three lanes

| Lane | What | Who |
|---|---|---|
| Automatic | Patches, and libraries | Nobody, if the checks pass |
| Agent | New versions of the services, and what the checks reject | The agent reads the notes |
| Maintainer | Databases, and what cannot be tested | The person |

With no session open, an agent with a small model does it at night.

> It saw that a new version of Python had not reached the published image. The CI was green.

---

# Known risks

Written down and accepted, not discovered:

- Nobody reads everything that is merged
- The notes of a dependency are written by strangers, and an agent reads them
- What is not tested does not fail: it waits

<br>

As experience grows, some limits are relaxed. Each one is a decision, with its date.

---

# Use it in your project

```text
/plugin install dev-with-agents --marketplace micaelgallego/dev-with-agents
/dev-with-agents
```

It asks, proposes **few** practices, applies them, and gives you the list of what only you can do.

```yaml
version: 0.1.0
practices:
  bot-account: { token: fine-grained, merge: automatic }
not-used:
  maintenance-branch: Only the last version is supported.
```

Your project knows on which version it is based, and what has changed since then.

---
class: text-center
---

# What did your project learn?

That is what is missing here

<br>

[github.com/micaelgallego/dev-with-agents](https://github.com/micaelgallego/dev-with-agents)

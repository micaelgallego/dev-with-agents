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

Project lifecycle and non-functional requirements,
in a coherent set of opinionated good practices

<!-- The slides follow the order of the practices. Each one has its page in the repository, with the steps. -->

---

# The agent takes care of most of the ceremony

- **The agent** writes the code, and also the issues, the specifications, the tests, the documentation and the notes of each version
- **The developer** focuses on taking decisions, and on reviewing the code that is generated

<br>

The agent develops the code, but **the process is recorded in the repository**, so that it can be followed.

---

# An opinionated guide

A development process, and decisions of technology for web services, in one place.

- **It takes a position**: for each problem, one recommended way, with its reason
- **It is a common framework**: whoever arrives, a person or an agent, already knows how the project works
- **It is not all or nothing**: there are optional parts, and you can do something in another way

---

# For whom: one developer and a coding agent

<div class="grid grid-cols-2 gap-8 mt-6">
<div class="border rounded p-5">

**Now**

One developer, who decides, and one agent, that does most of the work.

</div>
<div class="border rounded p-5 opacity-60">

**Later, perhaps**

Several developers, each one with their agent. It is not covered yet.

</div>
</div>

<!-- With several developers there are new questions: who decides, who approves, and how two agents do not get in the way of each other. -->

---

# The developer decides, the agent does the rest

| | The developer | The agent |
|---|---|---|
| What to build | Says what is needed, and **decides** | Asks, and gives options |
| Code, tests, documentation | Reviews and tries the result | Writes them |
| Pull requests | Reads the ones they want | Merge if the checks pass |
| A new version | **Says yes** | Rehearses it |
| Accounts and credentials | **Creates them** | Says which steps |

What to build comes out of a **conversation**. Its result is written in the repository.

---

# The practices, in five groups

| Group | What it answers | Practices |
|---|---|---|
| **1. Begin** | Who does what | Bot account, agent session, decisions |
| **2. Develop** | From idea to tested code | Issues, checks, specifications, own code, guides, privacy |
| **3. Deploy** | How it is installed | Docker Compose, containers, configuration, modules |
| **4. Publish, operate** | How it reaches people | Releases, backups, upgrades, alerts |
| **5. Maintain** | How it stays up to date | Dependencies, patches, night review |

Each practice has its number, such as <span class="n">2.1</span>

---

# The agent has its own account <span class="n">1.1</span>

- Its name says that it is a bot, and its profile, who is responsible
- It can write, and **cannot change the rules**
- So the limits that the developer sets are real

---

# Everything is written down <span class="n">1.3</span> <span class="n">2.4</span>

The conversation is lost. What stays has to explain the result, **and how it was reached**.

| Question | Where is the answer |
|---|---|
| What does it do today? | The code, its tests and `openspec/specs/` |
| Why was it changed, and what was discarded? | `openspec/changes/archive/` |
| Why do we work in this way? | The log of decisions |
| What is missing? | The issues |

The reasons are in the **repository**, with the code. Issues only live in GitHub: who has a copy of the code does not see them.

---

# Issue, specification and pull request <span class="n">2.1</span>

<div class="grid grid-cols-3 gap-5 mt-4 text-xl leading-snug">
<div class="border rounded p-4"><b>Issue</b><br><i>What is missing</i><br><br>The reason, in two sentences, and a link to the specification.<br><br>For the discussion.</div>
<div class="border rounded p-4"><b>Specification</b><br><i>Why, and how</i><br><br>The facts, what was discarded and scenarios to test.<br><br>In the repository.</div>
<div class="border rounded p-4"><b>Pull request</b><br><i>What changes</i><br><br>The specification, the tests, the code and the documentation, together.<br><br>It says <code>Closes #42</code>.</div>
</div>

None of them needs the conversation to be understood. Without a change in behaviour, there is no specification, and the issue explains itself.

---

# How a change goes through them <span class="n">2.1</span>

| Step | What is left |
|---|---|
| **1. Issue** | `#42`: people copy the orders by hand every month |
| **2. Specification** | `openspec/changes/export-orders/`, in the branch of the change |
| **3. Test and code** | The test fails first. Then it passes |
| **4. Pull request** | It archives the specification, and says `Closes #42` |
| **5. Checks and merge** | The issue is closed. The scenarios join `openspec/specs/` |

The title of the pull request, such as `feat: export the orders`, gives the next version and its notes.

---

# When a change is large <span class="n">2.1</span>

One issue, one specification with its **design**, and one pull request.

- **A commit for each step**, that passes the tests of what it touches, in the machine of the agent
- **The whole CI at the end**: it decides the merge
- **What is independent goes apart**, and several can go at the same time

> What failed: a pull request for each step. Each one waited from 15 to 20 minutes of CI for the previous one, and most of the time was waiting.

---

# Specify before coding <span class="n">2.4</span>

An agent does what it has understood, very fast. A misunderstanding is not seen in the code: it is correct.

- Why, what changes, what is **not** included, and what was **discarded**
- Scenarios that can be tested
- When it is merged, they join the ones of the whole system

> What failed: closing the specification in another pull request. It was forgotten, so now the CI asks for it.

---

# Checks that do not depend on a review <span class="n">2.2</span>

The developer reviews what matters, and not each line. Something else has to say no, and the agent cannot remove it.

- **One** required check, that sums up all the others
- Tests of what people do, with the real components
- Checks of what is easily forgotten

> What failed: the upgrade test asked for pages, and passed. Signing in and writing during the upgrade did not work.

---

# Optional: as little own code as possible <span class="n">2.5</span>

An agent writes code almost for free. Maintaining it is not free.

| Feature | Code | Tests | Without it |
|---|---|---|---|
| Alerts | 0 | 40 | You know that something has failed when people complain |
| Batches | 935 | 355 | Each person writes a program that sends their requests |

**It depends a lot on the project**: with less code there can also be fewer features. The table helps the developer to decide.

---

# One script to install and operate it <span class="n">3.1</span> <span class="n">3.3</span>

Under the hood, everything is **Docker Compose**. A script joins its commands with the checks and the copies. In an example project, `shop`:

```bash
./shop install    # write the options, generate the secrets, and start
./shop status     # what is running (and: logs, start, stop)
./shop backup     # copy the data, the options and the version (and: restore)
./shop upgrade    # copy, and change to a new version
```

- Who installs it only needs Docker and this file
- It checks everything **before** changing anything

---

# Upgrade without stopping the service <span class="n">4.2</span> <span class="n">4.3</span>

A new version is installed while people use the service: without an interruption, or with the shortest one.

- **One next to the other**: the new container starts, and the old one leaves when the new one works
- **If the new one fails**, the old one goes on
- **What there is only one of**, such as the database, stops for some seconds, and only if it changes
- **Always a copy first**, with a restore that is tested
- **A test uses the service** during the upgrade

---

# Releases <span class="n">4.1</span> <span class="n">5.2</span>

- Each merge publishes a development image
- A pull request is always open with the next version and its notes
- **Something new** (`0.8.0`): the developer says yes, after a rehearsal
- **Only corrections** (`0.7.1`): by itself, once a week, from its own branch

> What failed: a version every few hours. It tired the developer, who had to approve them.

---

# Automatic dependency updates <span class="n">5.1</span> <span class="n">5.3</span>

Each new version goes in one of three lanes:

| Lane | What | Who |
|---|---|---|
| Automatic | Patches, and libraries | Nobody, if the checks pass |
| Agent | New versions of the services, and what the checks reject | The agent reads the notes |
| Developer | Databases, and what cannot be tested | The developer decides |

With no session open, an agent with a small model does it at night.

> It saw that a new version of Python had not reached the published image. The CI was green.

---

# Automatic dependency updates: the risks <span class="n">5.1</span> <span class="n">5.3</span>

Written down and accepted, not discovered:

- Nobody reads everything that is merged by itself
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

# Help to improve it

Have you used it? Open an issue: what did not work, or what is missing

<br>

[github.com/micaelgallego/dev-with-agents](https://github.com/micaelgallego/dev-with-agents)

---
theme: default
title: How to develop a web service in the era of coding agents
info: An opinionated guide for one developer and a coding agent
class: text-center
transition: none
colorSchema: light
selectable: true
fonts:
  sans: Inter Variable, system-ui, sans-serif
  mono: ui-monospace, Liberation Mono, monospace
  provider: none
---

# How to develop a web service in the era of coding agents

Project lifecycle and non-functional requirements,
in a coherent set of opinionated good practices

<!-- The slides follow the order of the practices. Each one has its page in the repository, with the steps. -->

---

# An opinionated guide

A development process, and decisions of technology for web services, in one place.

- **It takes a position**: for each problem, one recommended way, with its reason
- **It is a common framework**: whoever arrives, a person or an agent, already knows how the project works
- **It is not all or nothing**: there are optional parts, and you can do something in another way
- **It is designed for GitHub and OpenSpec**

---

# The agent takes care of most of the ceremony

<div class="cards">
<div>

**The agent writes**

- The code and its tests
- The issues and the specifications
- The documentation
- The notes of each version

</div>
<div>

**The developer focuses on**

- Describing the features
- Deciding on the proposals
- Reviewing the most important code
- Testing the product

</div>
</div>

The agent develops the code, but **the process is recorded in the repository**.

---

# For whom: one developer and a coding agent

<div class="cards">
<div>

**Now**

One developer, who decides, and one agent, that does most of the work.

</div>
<div class="later">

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
| Code, tests, documentation | Reviews and tests the result | Writes them |
| Pull requests | Reads the ones they want | Merge if the checks pass |
| A new version | **Asks the agent for it** | Rehearses it and publishes it |
| Accounts and credentials | **Creates them** | Says which steps |

The developer asks for it in the **conversation**, and the agent uses GitHub.

---

# The practices, in five groups

| Group | Practices |
|---|---|
| **1. Project setup** | Bot account, session of the agent, log of decisions |
| **2. Develop** | Issues, specifications, checks, private data, guides, own code |
| **3. Deploy** | Docker Compose, configuration, containers, development and release, trial and production, optional modules |
| **4. Publish and operate** | Releases, backups, upgrades, alerts and logs |
| **5. Maintain** | Dependencies, review with no session open, patches of a version |

Each practice has its number, such as <span class="n">2.1</span>

---

# The agent has its own account <span class="n">1.1</span>

<div class="cards">
<div>

**It is known**

A GitHub App. Its name says what it is, and who is responsible.

</div>
<div>

**It has limits**

It can write, and cannot change the rules, the secrets or who has access.

</div>
<div>

**It does little**

A few pull requests a day. GitHub can suspend an account for too much automatic activity.

</div>
</div>

So the limits that the developer sets are **real**: the agent works inside them.

---

# A session of the agent, with written rules <span class="n">1.2</span>

- **Its own machine**, without data or credentials of production: it can start the whole system, and break it
- **The rules are in the repository**, in `AGENTS.md`: a session can disappear, and the next one starts from what is written
- **It does not wait**: the developer approves a group of features, and the agent goes on
- **It always asks** before publishing something new, deleting data, spending money or changing who has access

---

# Everything is written down <span class="n">1.3</span>

The conversation is lost. What stays has to explain the result, **and how it was reached**.

| Question | Where is the answer |
|---|---|
| What does it do today? | Code, tests and `openspec/specs/` |
| Why was it changed so? | `openspec/changes/archive/` |
| Why do we work in this way? | The log of decisions |
| What is missing? | The issues |

The reasons are in the **repository**, with the code. Issues only live in GitHub.

---

# Issue, specification and pull request <span class="n">2.1</span>

<div class="cards">
<div>

**Issue**<br>*What is missing*

The reason, in two sentences, and a link to the specification. For the discussion.

</div>
<div>

**Specification**<br>*Why, and how*

The facts, what was discarded and scenarios to test. In the repository.

</div>
<div>

**Pull request**<br>*What changes*

The specification, tests, code and guides, together. It says `Closes #42`.

</div>
</div>

None of them needs the conversation to be understood. Without a change in behaviour, there is no specification, and the issue explains itself.

---

# How a change goes through them <span class="n">2.1</span>

| Step | What is left |
|---|---|
| **1. Issue** | `#42`: people copy the orders by hand every month |
| **2. Specification** | `openspec/changes/export-orders/`, in its branch |
| **3. Test and code** | The test fails first. Then it passes |
| **4. Pull request** | It archives the specification, and says `Closes #42` |
| **5. Merge** | The issue is closed. The scenarios join `openspec/specs/` |

The title of the pull request, such as `feat: export the orders`, gives the next version and its notes.

---

# When a change is large <span class="n">2.1</span>

One issue, one specification with its **design**, and one pull request.

- **A commit for each step**, that passes the tests of what it touches, in the machine of the agent
- **The whole CI at the end**: it decides the merge
- **What is independent goes apart**, and several can go at the same time

---

# Specify before coding <span class="n">2.2</span>

An agent does what it has understood, very fast. A misunderstanding is not seen in the code: it is correct.

- Why, what changes, what is **not** included, and what was **discarded**
- Scenarios that can be tested
- When it is merged, they join the ones of the whole system

---

# Automated checks before each merge <span class="n">2.3</span>

The developer does not review each line, so **a change is only merged if all the checks pass**. They look at:

- **What people do**: tests that install it, sign in, use it and upgrade it
- **What is easily forgotten**: a change without its specification, a broken link, a secret in the code

GitHub blocks the merge if one fails, and the agent **cannot change that rule**.

---

# Private data stays out of the public repository <span class="n">2.4</span>

The agent knows names, addresses and machines, and writes hundreds of texts: some of it can end up in public.

- **Two repositories**: the product, in the public one, and what is private, in another one
- **A check with a private list of terms**, before each commit and in the CI
- **Another check for secrets**, such as passwords and tokens

---

# A guide for each reader <span class="n">2.5</span>

- **Three guides**: for who uses it, for who administers it and for who develops it
- **They change with the code**, in the same pull request
- **Each version keeps its own**: the README links to the one of the last version, and not to what is not published yet

---

# Optional: as little own code as possible <span class="n">2.6</span>

An agent writes code almost for free, but somebody has to maintain it.

- **Before writing it**, look for a component that already does it
- **For each feature**, write down how much code it needs, and what would be lost without it
- **The developer decides** if it is worth it

**It depends a lot on the project**: with less code there can also be fewer features.

---

# One script to install and operate it <span class="n">3.1</span> <span class="n">3.2</span>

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

# Containers that can do little <span class="n">3.3</span>

- **Always the same image**, fixed by its digest, and not `latest`
- **Without privileges**, and without the socket of Docker
- **Only the entry listens outside**. The rest, only in the machine itself
- **A test looks at the Compose file**, and fails if something of this is missing

---

# One project, several ways to deploy it <span class="n">3.4</span> <span class="n">3.5</span> <span class="n">3.6</span>

| To choose | How |
|---|---|
| **Develop or publish** | Two Compose files. A test checks that they have the same services and versions |
| **Trial or production** | A trial has example data, takes minutes and only listens in the machine. It never becomes production |
| **All, or only a part** | Each optional part is one option. Leaving it out does not delete its data |

---

# Releases <span class="n">4.1</span>

- Each merge publishes a development image
- A pull request is always open with the next version and its notes
- The title of each pull request gives the number: `feat`, `fix`
- **The developer asks the agent for the version**, that rehearses it and publishes it

---

# Upgrade without stopping the service <span class="n">4.2</span> <span class="n">4.3</span>

People go on using it: without an interruption, or with the shortest one.

- **One next to the other**: the new container starts, and the old one leaves when the new one works
- **If the new one fails**, the old one goes on
- **What there is only one of**, such as the database, stops for some seconds, and only if it changes
- **Always a copy first**, with a restore that is tested
- **A test uses the service** during the upgrade

---

# Know that it fails before people say it <span class="n">4.4</span>

- **Few alerts, about what people notice**: a service that does not answer, the disk, the certificate, many errors
- **Another message** when it is solved
- **It asks from outside**, as a person would do
- **The logs have a limit**, so that they do not fill the disk

---

# Automatic dependency updates <span class="n">5.1</span> <span class="n">5.2</span>

The project uses libraries, images and services of others. When one has a new version, a bot opens a pull request. **Who accepts it depends on the risk:**

| Risk | Example | Who accepts it |
|---|---|---|
| **Low** | A patch of a library | Nobody: it is merged if the checks pass |
| **Medium** | A new version of a service | The agent, after reading its notes, also at night |
| **High** | A major version of the database | The developer |

---

# Automatic dependency updates: the risks <span class="n">5.1</span> <span class="n">5.2</span>

Written down and accepted, not discovered:

- Nobody reads what is merged by itself
- The notes of a dependency are written by strangers, and an agent reads them
- The checks only find what they test

As experience grows, some limits are relaxed. Each one is a decision, with its date.

---

# Patches of the published version <span class="n">5.3</span>

| Branch | What it receives | What it publishes |
|---|---|---|
| `main` | Everything | `0.8.0`, when the developer says yes |
| `0.7.x` | Corrections, and patches of the dependencies | `0.7.1`, by itself, once a week, if the checks pass |

A correction does not wait for the new features, and nobody has to decide in a hurry.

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
  bot-account: { identity: app, merge: automatic }
not-used:
  maintenance-branch: Only the last version is supported.
```

Your project knows which version it follows.

---
class: text-center end
---

# Help to improve it

Have you used it? Open an issue: what did not work, or what is missing

[github.com/micaelgallego/dev-with-agents](https://github.com/micaelgallego/dev-with-agents)

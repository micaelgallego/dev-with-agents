---
theme: default
title: SDLC handbook
info: How to develop, publish and operate a small web service with a coding agent
class: text-center
transition: none
colorSchema: light
fonts:
  sans: system-ui, Liberation Sans, sans-serif
  mono: ui-monospace, Liberation Mono, monospace
  provider: none
---

# SDLC handbook

How to develop, publish and operate a small web service
when a coding agent does most of the work and a person decides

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

# Write the answers once

- A project **starts** with them, and spends its time on what makes it different
- Whoever arrives, a person or an agent, **already knows** how it works
- What one project learns **reaches the others**

<br>

22 practices, from a real project of some 25 services. Each one says when **not** to use it, and what failed.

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

# From the issue to the merge

<div class="grid grid-cols-5 gap-3 mt-8 text-center text-lg">
<div class="border rounded p-4"><b>Issue</b><br>what and why</div>
<div class="border rounded p-4"><b>Specification</b><br>how it will behave</div>
<div class="border rounded p-4"><b>Test</b><br>that fails first</div>
<div class="border rounded p-4"><b>Pull request</b><br>title with its type</div>
<div class="border rounded p-4"><b>Merge</b><br>by itself</div>
</div>

<br>

The title is read by a machine: `feat` and `fix` decide the number of the next version and its notes.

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
| When the entry changes | 1 to 2 seconds |
| When it does not | 0 failed requests, asking twice a second |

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
/plugin install sdlc-handbook --marketplace micaelgallego/sdlc-handbook
/sdlc-handbook
```

It asks, proposes **few** practices, applies them, and gives you the list of what only you can do.

```yaml
handbook: 0.1.0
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

[github.com/micaelgallego/sdlc-handbook](https://github.com/micaelgallego/sdlc-handbook)

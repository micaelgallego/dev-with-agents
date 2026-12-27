---
id: specifications
number: "2.2"
since: 0.1.0
experience: used
options:
  tool: [openspec, markdown]
  scope: [behaviour, everything]
requires: [issue-to-merge]
related: [checks-instead-of-review, decision-log]
ask:
  - Where are the requirements now, and who decides them?
  - Does the project already exist? Only what changes is specified, and not everything that there is
creates: [openspec/config.yaml, docs/development/requirements.md]
---

# 2.2 Specify before coding

## The problem

An agent does what it has understood, very fast. A misunderstanding is not seen in the code, which is correct, but in what
the code does. And some weeks later nobody knows if something behaves so because somebody wanted it.

## What to do

Each change in behaviour starts with a short text: why, what changes, what is discarded, and scenarios that can be tested.
When the change is merged, its scenarios join the ones of the whole system. So there is always one place that says how it
behaves today, and another with the reason of each change.

With [OpenSpec](https://github.com/Fission-AI/OpenSpec):

| Place | What it has |
|---|---|
| `openspec/changes/<change>/` | The change in progress: `proposal.md`, `tasks.md` and the differences in the specifications |
| `openspec/specs/<capability>/spec.md` | How it behaves today |
| `openspec/changes/archive/` | The changes that are done, with their date |

A large change has one specification, with a `design.md`, and its steps go in
[one pull request](issue-to-merge.md#one-pull-request-for-each-change-and-not-for-each-step). If it has to be divided, the whole
change has its own specification, besides the ones of its parts: a first pull request, of type `docs`, adds it, and the last one
archives it.

## Options

**`tool`**: `openspec` (recommended), which checks the format and joins the specifications; or `markdown`, the same files by
hand, if you do not want another tool.

**`scope`**: `behaviour` (recommended), so documentation, tests and the CI do not need one; or `everything`.

## How

1. Install it, with its skills for the agent: `npm install -g @fission-ai/openspec`, and
   `openspec init --tools claude --scope project`. Without the scope, it writes the skills in the home directory of the user.
   Commit the ones of the project.
2. Write the context in `openspec/config.yaml`: purpose, components, limits and conventions. It reaches every change.
3. Write the requirements in one page, each one with an identifier, such as `KEY-03`, and a priority. The changes cite them.
4. For each change:

   ```bash
   openspec new change add-keys-page      # then the proposal, the scenarios and the tasks
   openspec validate --all --strict
   # the test that fails, the code, the documentation
   openspec archive add-keys-page --yes   # in the same pull request
   openspec validate --all --strict       # again: a new capability needs a Purpose, that you write now
   ```

5. In the [CI](checks-instead-of-review.md), which is the next practice, `openspec validate --all --strict`, and a check that rejects code without its archived change. The types of
   [title](issue-to-merge.md) that do not need it are in the check: `chore`, `ci`, `docs`, `revert`, `test`, and the new versions
   of the dependencies. A `revert` needs no new change, but it has to take back the specification together with the code:
   `git revert` of the whole commit does it.

A good proposal fits in a screen. It says **why** with a fact, what is **not** included, and the **alternatives** with the
reason why they were discarded. The last part is the one that is read most, months later.

## How to check it

- [ ] A pull request of type `feat` without an archived change fails.
- [ ] Each scenario has a test, or the reason why it cannot have one.
- [ ] `openspec list` only has changes in progress, and none that is already finished.

## When not to use it

In a prototype that is going to be thrown away. In a project that already exists, do not specify what there is: only what
changes.

## What we learned

- **A redesign in several steps only had the specification of the first one.** The whole design was in an issue, that nobody sees
  from the repository.
- **Archiving in another pull request does not work.** It was forgotten, and the specifications were old. In the same one, the
  CI can ask for it.
- **The person does not read the specification: they read the summary in the conversation.** So the agent explains the design
  there, and the file is for the next one that arrives.
- **Two changes at the same time conflict at the end of the same file.** Keep both parts, and validate again.

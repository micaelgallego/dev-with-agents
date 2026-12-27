---
id: issue-to-merge
since: 0.1.0
experience: used
options:
  merge: [squash, merge-commit]
  issue: [always, features]
requires: [bot-account]
related: [specifications, releases]
ask:
  - Which labels and conventions exist already?
creates: [CONTRIBUTING.md, .github/pull_request_template.md, .github/ISSUE_TEMPLATE/, scripts/check_pr_title.py]
---

# From the issue to the merge

## The problem

An agent opens dozens of pull requests in a week. Without a common form, nobody can find why something changed, and the notes
of a version have to be written by hand.

## What to do

Everything follows the same way, and each step leaves something that a machine can read:

1. **Issue.** Why, what changes and how to know that it is finished. It is understood without the conversation: see below.
2. **Branch**, from the default one, that lives hours: `<issue>-<change>`, such as `42-add-keys-page`.
3. **Test that fails**, code, and documentation. In the same pull request.
4. **Pull request**, with a title of [Conventional Commits](https://www.conventionalcommits.org) and `Closes #42`.
5. **Merge** by itself when the checks pass. One commit for each pull request, and its title is the message.

The title is the important part. From it come the number of the next version and its [notes](releases.md):

| Type | For | In the notes |
|---|---|---|
| `feat` | Something new for who uses it | Yes |
| `fix` | Something that was wrong | Yes |
| `docs`, `test`, `ci`, `refactor`, `chore` | The rest | No |

Write it for who uses the product: `feat: alerts by email or webhook`, and not `feat: add grafana provisioning`.

### An issue that is understood without the conversation

The person and the agent decide in a conversation that nobody else reads, and that is lost. The issue is for who was not there:

- **Why**, with the facts or the measures that led to it.
- **What changes, and what does not.**
- **What was discarded**, and why.
- **How to know that it is finished.**

It never says "as agreed" or "option 2". A small task needs two sentences, and the first one is the reason. The detail of the
design goes in the [specification](specifications.md), but the issue does not wait for it: it may not exist yet, and a large
change has several.

Before creating it, ask: could a new session, only with this text, do the work and explain why? The same goes for the
specification and the pull request.

## Options

**`merge`**: `squash` (recommended), so the history is a list of changes; or `merge-commit`, if the commits matter.

**`issue`**: `always` (recommended with an agent, because it costs nothing); or `features`, without one for small corrections.

## How

1. 👤 In the settings of the repository: allow only squash merging, with the title and the description of the pull
   request as its message (what to do to upgrade is in the description, and reaches the notes); allow
   auto-merge; delete the branches when they are merged.
2. Write `CONTRIBUTING.md` with the process and one complete example with commands. An agent follows an example better than a
   description.
3. Add a template for the pull requests, with the few things that are forgotten: the test, the specification, the
   documentation and what to do to upgrade.
4. Check the title in the CI. If not, a wrong one is discovered when the version is published.
5. Merge with `gh pr merge --auto --squash`, right after opening it. GitHub does it when the checks pass.

## How to check it

- [ ] A new session, only with the text of an open issue, can say why it is needed, what was discarded and when it is finished.
- [ ] A pull request with the title `Update stuff` fails.
- [ ] `git log --oneline` of the default branch can be read as a list of changes.
- [ ] A merged pull request has closed its issue, and its branch has disappeared.

## When not to use it

A repository of one person with notes or experiments does not need issues. The titles are still worth it.

## What we learned

- **An issue said what, and not why.** A large redesign was agreed in the conversation, and the reasons, the measures and what was
  discarded stayed there. When the person asked for a link that explained it, there was none, and the issue had to be
  [written again](https://github.com/queve-ai/queve-nano/issues/218). This practice asked for a *short* one.
- **Changing the title starts the checks again**, if the workflow listens to `edited`. The previous run is cancelled, and its
  result looks like a failure.
- **Auto-merge fails if everything has already passed**, with the message *clean status*. Then merge directly.
- **A pull request that mixes two things is the one that conflicts.** Several small ones at the same time are quicker.

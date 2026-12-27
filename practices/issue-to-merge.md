---
id: issue-to-merge
number: "2.1"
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

# 2.1 From the issue to the merge

## The problem

An agent opens dozens of pull requests in a week. Without a common form, nobody can find why something changed, and the notes
of a version have to be written by hand.

## What to do

Everything follows the same way, and each step leaves something that a machine can read:

1. **Issue.** The reason, and a link to the [specification](specifications.md) if there is one. The details go there: see below.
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

### Understood without the conversation

The person and the agent decide in a conversation that nobody else reads, and that is lost. What they write is for who was not
there, and never says "as agreed" or "option 2". Each thing has its place:

| Place | What it has |
|---|---|
| [Specification](specifications.md), in the repository | Everything: why, with facts and measures; what changes and what does not; what was discarded, and why; how to know that it is finished |
| Issue of a task with a specification | The reason, in two sentences, and the link to it. The discussion, and the pull requests |
| Issue of a task without one, such as documentation or the CI | The reason first, and what is missing. It is understood by itself |

The details are not in the issue because issues only live in GitHub: a person or an agent that has the repository does not see
them, and nobody reviews them in a pull request.

Before finishing, ask: could a new session, only with this text and its links, do the work and explain why?

### One pull request for each change, and not for each step

The steps of one change need each other. In a pull request for each step, each one waits for the whole CI before the next one
starts, and the agent writes a step in less time than that.

- **The steps go in one pull request, with a commit for each one**, and one specification, that is archived at the end.
- **While it is written, the agent runs in its machine the tests of what it touches.** Each commit passes its own ones: if
  not, a failure at the end is hard to locate.
- **The whole CI is for the end**, so the branch is pushed when it is complete, or at a milestone. It still decides the merge.
- **What is independent goes apart**: a fix, something useful by itself, or something that has to be published before. Several
  of these at the same time are quick, because none waits for another.

With squash merging, the steps become one commit: the reasons have to be in the specification.

Divide it if other people work on the same files, or if the default branch has to be ready to publish at any moment and there
is no [`maintenance-branch`](maintenance-branch.md) for the fixes. A long branch conflicts with the others.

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

- [ ] A new session, only with an open issue and its links, can say why it is needed, what was discarded and when it is finished.
- [ ] A pull request with the title `Update stuff` fails.
- [ ] `git log --oneline` of the default branch can be read as a list of changes.
- [ ] A merged pull request has closed its issue, and its branch has disappeared.

## When not to use it

A repository of one person with notes or experiments does not need issues. The titles are still worth it.

## What we learned

- **The reasons of a redesign were only in the conversation.** Its issue said what, and not why. We wrote them in the issue, and it
  was not their place either: who has the repository does not see it. Now they are in a specification, and
  [the issue](https://github.com/queve-ai/queve-nano/issues/218) links to it.
- **Changing the title starts the checks again**, if the workflow listens to `edited`. The previous run is cancelled, and its
  result looks like a failure.
- **Auto-merge fails if everything has already passed**, with the message *clean status*. Then merge directly.
- **A pull request that mixes two things is the one that conflicts.** Several small ones at the same time are quicker, if they
  are independent.
- **Small pull requests that need each other are slow.** A redesign was divided into one for each step, and each one waited from
  15 to 20 minutes of CI: most of the time was waiting. Now they go together. It is recent, and what is gained has not been
  measured.

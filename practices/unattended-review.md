---
id: unattended-review
number: "5.3"
since: 0.1.0
experience: started
options:
  payment: [subscription, api-key]
  commands: [docker, none]
requires: [bot-account, checks-instead-of-review, dependency-lanes]
related: [agent-session]
ask:
  - Who pays, and how much at most?
  - What is the worst that could happen if the agent is deceived?
creates: [.github/workflows/review.yml, .github/dependency-review.md]
---

# 5.3 An agent when nobody has a session open

## The problem

If the agent of the [session](agent-session.md) reviews what the checks cannot decide, everything stops when that session
disappears.

## What to do

A workflow, at night and once a week, gives an agent what nobody has reviewed in some days. It is a safety net: it does the
simple things, and the rest arrives to the person with a diagnosis.

Three jobs, so that who reads what others write cannot write in the repository:

1. **Choose.** Few pull requests, and each one once. If there is none, nothing starts and nothing is spent.
2. **Review.** The agent reads the notes, the change and the errors of the checks. It changes files, runs tests, and answers
   `merge` or `leave`, with a summary. It has no token of the repository.
3. **Apply.** Without the agent: takes its changes to the pull request, rejects the ones in the CI or in its own instructions, and
   merges if the checks pass. If not, it assigns it to the person.

## Options

**`payment`**

| Value | Its limit |
|---|---|
| `api-key` | The provider stops it: a workspace with a monthly limit |
| `subscription` | Only estimates of the program. A failure can spend the quota of a person |

**`commands`**: `docker` (recommended), so it can start things and try again; or `none`, only reading and editing files.

## How

1. Write its instructions in a file, short: what it has, what it can change, and when it must say `leave`. Take them always from
   the default branch.
2. Limit everything: pull requests, turns, time and money. Choose a small model.
3. With Claude Code: `claude --print --permission-mode auto`, with `--max-turns`, `--max-budget-usd` and `--json-schema` for the
   answer. In that mode, a classifier reviews each command before it runs.
4. 👤 Create its credential, and save it as a secret.
5. Try it with a real case before trusting it, and with one that is wrong on purpose.

## Known risks

Accept them in writing, or do not use it:

- The notes are written by strangers. They could deceive the agent, and take its credential.
- What it says that can be merged is merged without a person. The checks are the only barrier.
- With a subscription, the limits are estimates.

## How to check it

- [ ] With something wrong on purpose, such as an image with the digest of another, it answers `leave`.
- [ ] Without its credential, it only shows a warning.
- [ ] What it cannot do reaches the person, with a reason that is true.

## When not to use it

If there are few dependencies, assign them to the person. It is less to maintain.

## What we learned

- **It saw what the CI did not.** It found an image that had been left with the old version, changed it, built it and ran the
  tests, for some 0.10 dollars.
- **Without commands, it could only say what had to be checked.** It was too careful, and not safer than the session of the
  agent, which could do much more.
- **"It has rejected it" was false.** The workflow asked for the result of the checks before they existed. Test the whole way, up
  to the merge.
- **Several accounts to have more quota is not an option**: the conditions of the provider do not allow it.

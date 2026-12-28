# Practices

They are in the order in which a new project applies them. You can stop after any step: what is done already works.

**Experience** says how much each one has been tested in a real project: *used*, *started* (it works, for a short time) or
*designed* (it is set up, and nothing has gone through it yet).

Each one has a number, to name it quickly: the group, and its place in it. A number is never used again for another practice, so
a new one goes at the end of its group. In the files, use the identifier.

## 1. Project setup

| | Practice | What it is | Experience |
|---|---|---|---|
| 1.1 | [`bot-account`](bot-account.md) | The agent has its own account, with little power, and nobody takes it for a person | Used |
| 1.2 | [`agent-session`](agent-session.md) | An agent that works on its own machine, with written rules, and a person that decides in a conversation | Used |
| 1.3 | [`decision-log`](decision-log.md) | Each decision, with its reason and what was discarded | Used |

## 2. Develop

| | Practice | What it is | Experience |
|---|---|---|---|
| 2.1 | [`issue-to-merge`](issue-to-merge.md) | From the issue to the merge: branches, titles, one commit for each change | Used |
| 2.2 | [`specifications`](specifications.md) | Each change in behaviour is described before the code, with OpenSpec | Used |
| 2.3 | [`checks-instead-of-review`](checks-instead-of-review.md) | What replaces the review of a person | Used |
| 2.4 | [`public-and-private`](public-and-private.md) | What can never reach a public repository, and how it is stopped | Used |
| 2.5 | [`documentation-by-reader`](documentation-by-reader.md) | A guide for each kind of reader, and the one of each version | Used |
| 2.6 | [`little-own-code`](little-own-code.md) | How many lines each feature costs, and what would be lost without it | Used |

## 3. Deploy

| | Practice | What it is | Experience |
|---|---|---|---|
| 3.1 | [`compose-with-a-script`](compose-with-a-script.md) | Docker Compose, and one script that installs, operates and upgrades it | Used |
| 3.2 | [`configuration`](configuration.md) | Options for people, generated secrets, and checks before anything changes | Used |
| 3.3 | [`safe-containers`](safe-containers.md) | Images fixed by digest, without privileges, and nothing listening by accident | Used |
| 3.4 | [`development-and-release`](development-and-release.md) | A Compose file to develop and another one to publish, that cannot drift apart | Used |
| 3.5 | [`trial-and-production`](trial-and-production.md) | A trial with examples in minutes, and a production deployment | Started |
| 3.6 | [`optional-modules`](optional-modules.md) | Parts that can be left out | Used |

## 4. Publish and operate

| | Practice | What it is | Experience |
|---|---|---|---|
| 4.1 | [`releases`](releases.md) | Versions, notes and images from the titles of the pull requests | Used |
| 4.2 | [`backup-and-way-back`](backup-and-way-back.md) | A copy before each upgrade, and a restore that is tested | Used |
| 4.3 | [`upgrade-without-interruptions`](upgrade-without-interruptions.md) | The new version starts next to the old one | Used |
| 4.4 | [`alerts-and-logs`](alerts-and-logs.md) | Know that something fails before people say it | Used |

## 5. Maintain

| | Practice | What it is | Experience |
|---|---|---|---|
| 5.1 | [`dependency-lanes`](dependency-lanes.md) | New versions of the dependencies: what merges itself, what the agent reviews and what a person decides | Started |
| 5.2 | [`unattended-review`](unattended-review.md) | An agent in the CI for when no session is open, with limits and its known risks | Started |
| 5.3 | [`maintenance-branch`](maintenance-branch.md) | The patches of a version while the next one is developed | Designed |

## How a practice is written

Always with the same parts, so that a person or an agent finds them:

1. **A block at the top**, that a program can read:

   | Field | What it says |
   |---|---|
   | `id`, `number`, `since` | Its identifier, its number, and the version of the guide in which it appeared |
   | `experience` | `used`, `started` or `designed` |
   | `options` | What can be chosen, with its values |
   | `requires`, `related` | The practices that must be applied before, and the ones worth reading |
   | `ask` | What an agent has to know before applying it, if the repository does not say it |
   | `creates` | The files that it leaves in the project |

2. **The problem**, and **what to do** about it.
3. **Options**, with one recommended.
4. **How**. The steps that only a person can do are marked with 👤.
5. **How to check it**: when all is ticked, it is applied. The ones with 👤 need a person.
6. **When not to use it**.
7. **What we learned**: only what really happened.

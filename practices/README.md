# Practices

**Ready** can be used. **Planned** is what is going to be written, and can change.

## Decide and develop

| Identifier | What it is | State |
|---|---|---|
| [`bot-account`](bot-account.md) | The agent has its own account, with little power, and nobody takes it for a person | Ready |
| `agent-session` | An agent that works on its own machine, with written rules, and a person that decides in a conversation | Planned |
| `specifications` | Each change in behaviour is described before the code, with OpenSpec | Planned |
| `issue-to-merge` | From the issue to the merge: branches, titles, one commit for each change | Planned |
| `checks-instead-of-review` | What replaces the review of a person: rules that nobody can skip, and tests of real use | Planned |
| `decision-log` | Each decision, with its reason and what was discarded | Planned |
| `little-own-code` | How many lines each feature costs, and what would be lost without it | Planned |
| `documentation-by-reader` | A guide for each kind of reader, and the one of each version | Planned |
| `public-and-private` | What can never reach a public repository, and how it is stopped | Planned |

## Publish and maintain

| Identifier | What it is | State |
|---|---|---|
| `releases` | Versions, notes and images from the titles of the pull requests | Planned |
| `maintenance-branch` | The patches of a version while the next one is developed | Planned |
| `dependency-lanes` | New versions of the dependencies: what merges itself, what the agent reviews and what a person decides | Planned |
| `unattended-review` | An agent in the CI for when no session is open, with limits and its known risks | Planned |

## Deploy and operate

| Identifier | What it is | State |
|---|---|---|
| `compose-with-a-script` | Docker Compose, and one script that installs, operates and upgrades it | Planned |
| `configuration` | Options for people, generated secrets, and checks before anything changes | Planned |
| `optional-modules` | Parts that can be left out | Planned |
| `development-and-release` | A Compose file to develop, and another one to publish, that cannot drift apart | Planned |
| `trial-and-production` | A trial with examples in minutes, and a production deployment. The same one with options, or two | Planned |
| `upgrade-without-interruptions` | The new version starts next to the old one | Planned |
| `backup-and-way-back` | A copy before each upgrade, and a restore that is tested | Planned |
| `alerts-and-logs` | Know that something fails before people say it | Planned |
| `safe-containers` | Images fixed by digest, without privileges, and nothing listening by accident | Planned |

## How a practice is written

Always with the same parts, so that a person or an agent finds them:

1. **A block at the top**, with its identifier, the version in which it appeared and its options.
2. **The problem**, and what the practice does about it.
3. **Options**, with one recommended.
4. **How**, with the steps that only a person can do marked with 👤.
5. **How to check it**.
6. **When not to use it**.
7. **What we learned**: what failed, and what it cost. Only what really happened.
8. **Example**, in a real project, with a link to a fixed version.

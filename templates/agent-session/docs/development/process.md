# How __PROJECT__ is developed

A coding agent writes most of the code. A person, the maintainer, says what is needed and decides.

| | The agent | The maintainer |
|---|---|---|
| What to build | Proposes, with alternatives and measures | Decides, in groups of features |
| Code, tests and documentation | Writes them | Tries the result |
| Pull requests | Opens them, and they merge when the checks pass | Reads the ones they want |
| A version with something new | Rehearses it | Says yes |
| Accounts, credentials and rules of the repository | Says step by step what is needed | Does it |

They talk in a session of the agent. The result is always here: the issues say what is missing, the specifications why it is
so, and the pull requests what changed. A new session can go on only with that.

When the agent doubts, it takes the most reasonable decision, writes it down with its reason, and goes on. It asks before
publishing, deleting data, spending money or changing who has access.

ADAPT: the known risks that have been accepted, such as merging without a review.

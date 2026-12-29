# Instructions for coding agents

__PURPOSE__

The requirements are in [docs/development/requirements.md](docs/development/requirements.md), and the process, in
[CONTRIBUTING.md](CONTRIBUTING.md). How the work is shared with the person is in
[docs/development/process.md](docs/development/process.md).

## Rules that are never broken

- **No secrets** in the repository, not even for development: they are generated, or read from an ignored `.env`.
- **Nothing is published, deleted or paid** without the maintainer.
- ADAPT: the ones of this project. Few, and each one with its reason.

## How to work

- Configure before coding: look for the feature in an existing component first.
- Write the failing test first, and see it fail for the right reason.
- Write for who has not read your conversation with the maintainer. The reasons, the measures and what was discarded go in the
  specification, and the issue links to it. Without a specification, the issue is understood by itself.
- One pull request for each change, with a commit for each step. What is independent goes in another one.
- Commits and pull requests without `Generated with`, `Co-Authored-By` or the address of the session: their author already says
  that it is a bot.
- While you write, run the tests of what you touch. The CI runs all of them at the end, and decides the merge.
- Use the documentation of the pinned version of each component, not memory.
- Pin versions: images by digest, GitHub Actions by commit.
- Publish ports on `127.0.0.1` in development. Docker bypasses the firewall of the machine.

## Commands

ADAPT: how to install the tools, start it, and run the quick tests, the slow ones and the checks.

## Layout

ADAPT: a table with each directory and what it has.

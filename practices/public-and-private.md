---
id: public-and-private
number: "2.4"
since: 0.1.0
experience: used
options:
  check: [private-list, secrets-only]
requires: [checks-instead-of-review]
related: [decision-log, bot-account]
ask:
  - Which names, addresses, customers or machines must never appear?
  - Is there already a private repository for the organization of the project?
creates: [scripts/check_content.py, .pre-commit-config.yaml]
---

# 2.4 What cannot reach a public repository

## The problem

The agent knows names, addresses and machines, because it needs them to work, and writes hundreds of texts: commits, issues,
comments, tests. Something of that ends up in the public repository, and there it stays even if it is deleted.

## What to do

- **Two repositories**, if there is something private: the public one has the product, and the private one, the organization,
  the deployments and the [decisions](decision-log.md).
- **A check with a private list of terms**, on the computer before each commit, and in the CI. The list is a secret, because a
  public list would say exactly what is hidden.
- **The check never writes the term that it has found**: only the file and the line. The logs of the CI are public too.
- **Another check for secrets**, such as [gitleaks](https://github.com/gitleaks/gitleaks).

## Options

**`check`**: `private-list` (recommended if there is something private), or `secrets-only`.

## How

1. 👤 Decide the list, one term in each line, and save it as a secret of the repository, for example `CONTENT_BLOCKLIST`.
2. Keep the same list out of the repository in the machine of the agent, for example in `~/.config/<project>/blocklist`.
3. Check the files, the message of the commit, the name of the branch, and the title and the description of the pull request.
4. In the examples, use only what is reserved for that: `example.org`, and the addresses `192.0.2.0/24`.
5. Write the rule in `AGENTS.md`. If the check fails, the agent removes the text, and does not try to guess the term.

## How to check it

- [ ] A test file with one of the terms cannot be committed, and the message does not show the term.
- [ ] A pull request with the term only in its description fails.

## When not to use it

In a private repository, the check of secrets is enough.

## What we learned

- **The secrets of the CI are not available in the pull requests of a fork.** The check cannot fail there: a person looks at
  them, and it runs again in the default branch.
- **Accents, capital letters and line breaks hide a term.** Compare without them.
- **The person can also publish by accident.** A global identity of Git in the machine was one of the ways.

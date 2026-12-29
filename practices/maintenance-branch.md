---
id: maintenance-branch
number: "5.3"
since: 0.1.0
experience: started
options:
  supported: [last, several]
requires: [releases, checks-instead-of-review]
related: [dependency-lanes]
ask:
  - How many versions have to receive corrections at the same time?
creates: [.github/workflows/patches.yml]
---

# 5.3 Patches of a version while the next one is developed

> [!NOTE]
> Tried in a small test service, where it published one patch with the weekly script run by hand. The weekly workflow has not
> been tried yet with the token of the bot.

## The problem

With only one branch, a correction waits for the features that are already in it. And publishing them all needs a decision
that nobody wants to take in a hurry.

## What to do

| Branch | What it receives | What it publishes | Who decides |
|---|---|---|---|
| `main` | Everything | `0.8.0` | The person |
| `0.7.x` | Corrections, and patch versions of the dependencies | `0.7.1`, `0.7.2`... | Nobody: once a week, if its checks pass |

`0.7.x` is created by itself when `0.7.0` is published, and ends when `0.8.0` is.
It can stay, but **nothing more is published from it**: `0.7.2` after `0.8.0` would be the latest version, and whoever
installs or upgrades would go back.

An upgrade has to work from **any** version with the same second number, or the previous one. With frequent patches, nobody is
going to go through all of them.

## Options

**`supported`**: `last` (recommended), only one branch; or `several`, if there are contracts that ask for it. Then `latest` and
the notes need more care, because a patch of an old version is newer than the last one: `latest`, the latest release of GitHub
and the [site](documentation-by-reader.md) can only move with the newest version. The templates do not do it.

## How

1. Start the CI and the publication also in the branches `[0-9]+.[0-9]+.x`.
2. When a version that ends in `.0` is published, create its branch.
3. 👤 Extend the rules of the default branch to `*.x`, and mark that the checks are not required **on creation**: the branch is
   born when they are still running.
4. A weekly workflow approves and merges the pull request of the version of that branch. It needs the token of the
   [bot](bot-account.md): what the one of GitHub Actions merges does not start other workflows. It only looks at the newest
   branch.
5. A correction is made first in `main`, and is taken to the branch with `git cherry-pick -x`.
6. Do not merge in `main` a version that does not end in `.0`. While it only has corrections, it proposes the same number as the
   branch, such as `0.7.1`, and only the branch publishes it.
7. In the configuration of Renovate, write the names, such as `"baseBranchPatterns": ["main", "0.7.x"]`, and not a pattern: it
   would go on opening pull requests in the old branches. Change the name when a version that ends in `.0` is published.
8. The upgrade test starts from the oldest version that is supported, and from the last one.

## How to check it

- [ ] In `0.7.x`, a direct push is rejected. Before the branch exists, look if the rule includes its name.
- [ ] The weekly workflow says "nothing to publish" when there is nothing.
- [ ] With two branches, `0.7.x` and `0.8.x`, the weekly workflow only looks at `0.8.x`, and Renovate too.

## When not to use it

If you are the only one who deploys it: deploy the default branch.

## What we learned

- **Both branches proposed the same version.** In a small test service, a correction was in `main` and in `0.1.x`, and each one
  opened a pull request for `0.1.1`. The one of the branch was published.
- **A patch of an old version was going to be published as the latest one.** With three branches alive, the weekly workflow took
  the pull request of any of them. We saw it reading it, some 30 hours before its next run.
- **The patches also have to enter in the default branch.** If not, the next version would have older dependencies than the
  last patch.
- **The rule that protects the branch can also prevent its creation.** We saw it reading the rules, before it happened.

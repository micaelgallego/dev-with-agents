---
id: releases
number: "4.1"
since: 0.1.0
experience: used
options:
  notes: [release-please, by-hand]
  approval: [new-features, always]
requires: [issue-to-merge]
related: [maintenance-branch, upgrade-without-interruptions, documentation-by-reader]
ask:
  - Where is it published: an image, a package, a site?
  - Who decides that a version is published?
creates: [.github/workflows/cd.yml, release-please-config.json, .release-please-manifest.json, docs/development/releases.md]
---

# 4.1 Publish versions

## The problem

Publishing by hand is slow, so it is done seldom, with many changes at the same time. Publishing at each merge gives people
a new version every hour.

## What to do

- **Every merge publishes a development image**, `edge`, to try what is coming.
- **A pull request is always open with the next version**: its number and its notes come from the
  [titles](issue-to-merge.md). Merging it is publishing.
- **The last number says who decides.** If the version has something new (`0.8.0`), the person. If it only has corrections
  (`0.7.1`), nobody: see [`maintenance-branch`](maintenance-branch.md).

## Options

**`notes`**: [`release-please`](https://github.com/googleapis/release-please) (recommended), or `by-hand`.

**`approval`**: `new-features` (recommended), or `always`, if each version needs a person.

## How

1. 👤 Create the account and the token of the place where it is published, and save it as a secret.
   In the settings of the repository, in *Actions*, allow GitHub Actions to create pull requests. With ghcr.io, look if
   the first image can be downloaded without a session. If not, make its package public.
2. Write the workflow: at each push to the default branch, publish `edge`, and update the pull request of the version. When
   that is merged, build the images with the number, and `latest`. If the documentation is a
   [site](documentation-by-reader.md), publish it after them.
   The first version is `0.1.0`, because the template says it in `initial-version`: without it, `release-please` proposes
   `1.0.0`. A project that has already published a version does not need it.
3. Fix in the code which files have the version inside, and let the tool change them.
4. The checks of that pull request wait for an approval, because GitHub Actions opens it. Approve them only when it is going
   to be published: it changes at each merge.

Before a version with something new:

- [ ] Install it from nothing, following the guide word by word.
- [ ] Upgrade the last version, with data.
- [ ] Try what is new as a person would do it.
- [ ] Read the notes. What asks for an action to upgrade is at the top.

And after it: download it as anybody would do, and look at its version and its images.

## How to check it

- [ ] The number, the notes and the images appear without writing anything by hand.
- [ ] 👤 The person has said yes to that version, in the conversation, after the results of the rehearsal.

## When not to use it

A web application that only you deploy may only need to publish each merge.

## What we learned

- **Small versions every few hours tire who has to approve them.** They were grouped by subject.
- **The rehearsal finds what the tests do not.** In one, a trial that should need 4 GB of memory used 7.2 only in one
  of its services, since three versions before.
- **The README describes the last version.** Prepare its change in a draft, and merge it just before publishing.

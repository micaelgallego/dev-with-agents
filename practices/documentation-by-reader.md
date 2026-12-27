---
id: documentation-by-reader
number: "2.6"
since: 0.1.0
experience: used
options:
  versions: [tag, site]
requires: []
related: [releases, trial-and-production]
ask:
  - Who are the readers, and what does each one want to do?
  - Is there an interface that needs images?
creates: [README.md, docs/product/, docs/development/, scripts/check_docs.py]
---

# 2.6 A guide for each reader

## The problem

Documentation written by who develops it explains how it is made, and not how to use it. And the one of the default branch
describes what is not published yet, so people look for options that they do not have.

## What to do

- **One directory for each reader**: who uses it, who administers it, and who develops it. Nobody has to read the part of
  another.
- **The README is stable.** What it is, its main features, how to try it in minutes, and a link to the documentation of the
  **last version**. It does not describe what is only in the default branch.
- **Each version keeps its documentation**: the tag has the pages as they were.
- **The documentation changes in the same pull request** as what it describes.

## Options

**`versions`**: `tag` (recommended), with links to the files of each tag in GitHub, that costs nothing; or `site`, with a
generated site, if the readers are not used to GitHub.

## How

1. Create `docs/product/<reader>/` and `docs/development/`.
2. Put a notice at the top of each page of `docs/product`: in the default branch, it can describe what is not released.
3. Let the tool of the [releases](releases.md) change the version in the links of the README.
4. Check in the CI that the notice and the links are there, and that no link is broken.
5. Write a page of problems, with what people see, where to look and the usual reason. Add a section with what an agent that
   helps the administrator can do, and what it must not do without asking.

The tone: short sentences, what to do before why, and tables only for facts. A step that has not been tested says so.

## How to check it

- [ ] 👤 Somebody who has never seen the project installs it only with the page.
- [ ] The link of the README goes to the tag of the last version.

## When not to use it

A library for programmers may only need a reference generated from the code.

## What we learned

- **Follow the guide as it is written before each version.** More than once, it found something that the tests did not.
- **"Not tested yet" is information.** It avoids that somebody trusts what nobody has tried.
- **An example of a search or a command is also code**: it broke when a container changed its name, and a test found it.

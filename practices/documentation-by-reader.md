---
id: documentation-by-reader
number: "2.5"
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

# 2.5 A guide for each reader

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
generated site, if the readers are not used to GitHub. With a few pages that are read well in GitHub, it is not worth it.

## How

1. Create `docs/product/<reader>/` and `docs/development/`.
2. Put a notice at the top of each page of `docs/product`: in the default branch, it can describe what is not released.
3. Let the tool of the [releases](releases.md) change the version in the links of the README.
4. Check in the CI that the notice and the links are there, and that no link is broken.
5. Write a page of problems, with what people see, where to look and the usual reason. Add a section with what an agent that
   helps the administrator can do, and what it must not do without asking.

### With `versions: site`

An example that works is [queve-nano](https://queve-ai.github.io/queve-nano/), with [Zensical](https://zensical.org) and
GitHub Pages: its [`zensical.toml`](https://github.com/queve-ai/queve-nano/blob/v0.9.0/zensical.toml) and the job `docs` of its
[workflow](https://github.com/queve-ai/queve-nano/blob/v0.9.0/.github/workflows/cd.yml#L132).

1. 👤 Before the first version, in the settings of the repository: in *Pages*, choose *GitHub Actions* as the source; and in
   *Environments*, `github-pages`, allow the default branch to deploy. With a [maintenance branch](maintenance-branch.md),
   allow it too, or its patches cannot publish the site.
2. Publish the site in the workflow of the [releases](releases.md), after the images, and not at each merge. So it always
   explains the last version that can be installed.
3. Write the links to the code with `main`, and change them for the tag just before building the site. So the page of a
   version goes on opening its code when the files move.
4. Check those links against the working copy, with the `remap` of the template
   [`lychee.toml`](../templates/checks-instead-of-review/lychee.toml).
5. Write Markdown that is also right in GitHub: relative links and images, and notes as GitHub writes them.
6. Add a script to see the site while it is written, only in `127.0.0.1` and with its own environment, apart from the one of
   the tests.

The site only has the last version. The documentation of the others is in their tags.

The tone: short sentences, what to do before why, and tables only for facts. A step that has not been tested says so.

## How to check it

- [ ] 👤 Somebody who has never seen the project installs it only with the page.
- [ ] The link of the README goes to the tag of the last version, or to the site.
- [ ] With a site: after a version, its links to the code go to the tag of that version.

## When not to use it

A library for programmers may only need a reference generated from the code.

## What we learned

- **Follow the guide as it is written before each version.** More than once, it found something that the tests did not.
- **"Not tested yet" is information.** It avoids that somebody trusts what nobody has tried.
- **An example of a search or a command is also code**: it broke when a container changed its name, and a test found it.
- **A link to `main` fails in the pull request that adds the file**, because it is not there yet, and it does not fail in the
  one that deletes it. That is why the links to the code are checked against the working copy.

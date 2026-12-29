# Publish a version

ADAPT: what is published, and where.

- Each merge that changes something more than documentation publishes `__IMAGE__:edge`.
- A pull request is always open with the next version: its number and its notes come from the titles. Merging it is publishing.
- The maintainer says yes to each version with something new.

Before merging it:

- [ ] Install it from nothing, following the README word by word.
- [ ] Upgrade the last version, with data, while somebody uses it.
- [ ] Read the notes. What asks for an action to upgrade is at the top.
- [ ] Approve the workflows of that pull request: GitHub Actions opens it, so they wait.

After it, download the script from the release as anybody would do, and look at `./__PROJECT__ status`.

After a version that ends in `.0`, write the name of its new branch, such as `0.8.x`, in place of the old one, in
`baseBranchPatterns` of `.github/renovate.json`. Do not merge anymore the pull request of a version in an old branch: it would
be published as the latest one. ADAPT: remove this paragraph without the practice maintenance-branch.

The number is in the script and in the README, where `x-release-please-version` marks it, and in the Compose file inside the image.

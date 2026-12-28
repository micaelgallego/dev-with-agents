---
id: checks-instead-of-review
number: "2.3"
since: 0.1.0
experience: used
options:
  tests: [whole-system, own-code]
requires: [bot-account, issue-to-merge]
related: [specifications, decision-log, upgrade-without-interruptions, dependency-lanes]
ask:
  - Can the whole system start in a machine of the CI? How much memory does it need?
  - What would be the worst thing that could be merged without anybody seeing it?
creates: [.github/workflows/ci.yml, lychee.toml, tests/]
---

# 2.3 Checks in place of a review

## The problem

The developer reviews what matters, and not each line: an agent writes more than a person can read. That is only reasonable if
something else says no, and if the agent cannot remove it.

## What to do

- **One required check**, `ci-ok`, that sums up all the others. The rules of the branch ask for it, and only an administrator
  can change them.
- **Tests of what people do**, with the real components, and not with imitations: sign in, use it, upgrade it.
- **Checks of what is forgotten**: documentation without its links, code without its [specification](specifications.md), images
  without a fixed version, secrets.
- **The test that fails first.** Seeing it fail proves that it tests something.

This does not find everything. What it does not find is a known risk, in the [log of decisions](decision-log.md), and not a surprise.

The agent does not wait for the CI at each step: it runs in its machine the tests of what it touches, and the CI runs all of them
[at the end of the change](issue-to-merge.md#one-pull-request-for-each-change-and-not-for-each-step).

## Options

**`tests`**: `whole-system` (recommended if it is made of several services), that starts everything with Docker Compose; or
`own-code`, if there is only one service and its libraries.

## How

1. Classify what has changed, and do not start the slow tests if it is only documentation. Do it inside the workflow: if the
   workflow does not start, a required check waits forever.
2. Group the tests in jobs that run at the same time and last less than 10 minutes. The last group is "everything else", so
   that a new file is never left out.
3. Add at the end the job that sums up:

   ```yaml
   ci-ok:
     if: always()
     needs: [lint, unit, integration, release]
     runs-on: ubuntu-latest
     steps:
       - run: exit 1
         if: contains(needs.*.result, 'failure') || contains(needs.*.result, 'cancelled')
   ```

4. 👤 Make `ci-ok` the only required check. New jobs only have to be added to `needs`.
5. Fix the version of everything: actions by commit, images by digest.
6. Take the ports of the tests out of the range that the system gives by itself (32768 to 60999 in Linux), or let Docker
   choose them.

## How to check it

- [ ] A pull request that breaks a test cannot be merged, and neither can the bot do it directly.
- [ ] One that only changes documentation ends in less than two minutes.
- [ ] The tests pass ten times in a row on the same commit. A test that sometimes fails is a broken test.

## When not to use it

Without tests of the real use, ask for the approval of a person: `merge: manual` in [`bot-account`](bot-account.md).

## What we learned

- **The check of the links stopped the second version.** The notes of a version link to its tag, that does not exist until it is
  merged. The first version has no such link, so it was not seen until the second one. The addresses of the machine itself fail
  too. The template `lychee.toml` leaves both out.
- **The tests of real use find what the others do not.** Asking for pages during an upgrade passed. Signing in
  and writing in the chat at the same time failed.
- **A test that measures too much lies.** It counted a slow answer as an interruption. Then it counted only failures, and
  could ask for none.
- **A test that sometimes fails is more expensive with automation**, because it sends good changes to somebody.
- **A green CI is not enough.** It accepted a new version of Python that only changed the one of development, and not the one
  that was published.
- **Tests grow until they reach the limit of their job.** The CI failed without any failed test: it was the time.

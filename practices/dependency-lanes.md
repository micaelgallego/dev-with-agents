---
id: dependency-lanes
number: "5.1"
since: 0.1.0
experience: started
options:
  tool: [renovate, dependabot]
  runs: [own-actions, hosted-app]
  patches: [without-review, reviewed]
requires: [bot-account, checks-instead-of-review]
related: [unattended-review, maintenance-branch, safe-containers]
ask:
  - Which dependencies have keys, identities or data?
  - Which ones cannot be tested in the CI?
creates: [.github/renovate.json, .github/workflows/renovate.yml, docs/development/dependencies.md]
---

# 5.1 New versions of the dependencies, in lanes

## The problem

A service made of other projects gets old by itself. Each week there are dozens of new versions, and reading them all is a job.
Accepting them all without looking is a risk, and not accepting any is another one.

## What to do

Everything has a fixed version. A tool looks for the new ones and opens pull requests, and the label of each one says who has
to do something:

| Lane | What | Who merges it |
|---|---|---|
| Automatic | Patches, and minor versions of libraries and tools | Nobody, if the checks pass |
| Agent | Minor and major versions of the services, and what the checks reject | The agent, after reading the notes |
| Maintainer | Major versions of the databases, and what the CI cannot test | The person decides |

- **They arrive once a week**, together, and the fixes of vulnerabilities at any moment.
- **A version waits some days** before it is accepted, in case it is withdrawn or manipulated.
- **What goes together, changes together**: a server and its client, or a tool and what it configures.
- **A patch of a database also merges itself**, and the next upgrade stops the service for some seconds, because a database
  cannot run twice over the same data. Say it in the guide, so that who upgrades chooses the moment.

## Options

**`tool`**: `renovate` (recommended), because it also finds versions inside scripts, code and commands, with rules of your own;
or `dependabot`, if everything is in the usual files.

**`runs`**: `own-actions` (recommended), in your GitHub Actions with the identity of the bot; or `hosted-app`, easier, that gives
write access to a third party.

**`patches`**: `without-review` (recommended with good tests), or `reviewed`.

## How

1. Fix every version, and every image by digest.
2. Before choosing a tool, run it without changing anything and compare what it finds with what there is:

   ```bash
   docker run --rm --volume "$PWD:/repo" --workdir /repo ghcr.io/renovatebot/renovate --platform=local --dry-run=extract
   ```

   It only looks at the files that Git already has.

3. Write the lanes in its configuration. The last rule that matches wins, so the exceptions go at the end.
4. 👤 Give the [bot](bot-account.md) the permissions that Renovate needs, and save its key as a secret. Turn on *Dependabot alerts*, which says which versions have
   vulnerabilities.
5. Start it by hand the first time, and look at each pull request with the person.

## How to check it

- [ ] `grep` for the versions of the repository, and each one is in the list of what the tool detects.
- [ ] A pull request of each lane has the label that it should.
- [ ] The author of the commits is the bot.

## When not to use it

A project that is finished and isolated can only need the alerts of vulnerabilities.

## What we learned

- **We believed that Dependabot was watching, and it was not.** There was no configuration. Look at the pull requests of the
  last month before trusting.
- **Some versions are invisible for the tool**: in variables, in the code, in the commands of the CI. Compare
  its list with yours.
- **Not every registry says when an image was published.** The one of GitHub does not, so "wait 5 days" waits forever. We propose
  them on Mondays and merge them on Saturdays.
- **The same image can have two names.** The tool proposed `1.2.3` when the project signs `v1.2.3`.
- **It can leave half of a change.** Python was updated in the development environment, and not in the published image.

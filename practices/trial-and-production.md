---
id: trial-and-production
number: "3.5"
since: 0.1.0
experience: started
options:
  deployments: [one-with-options, two]
requires: [configuration]
related: [optional-modules, documentation-by-reader]
ask:
  - What has to be seen in the first five minutes?
  - Is there something in the trial that would be dangerous in production?
creates: [the option DEPLOYMENT, example data]
---

# 3.5 A trial and a production deployment

> [!NOTE]
> The trial is used and tested. A production deployment with a public name and a real identity provider has not been tested yet
> in our project.

## The problem

Who arrives wants to see it working before reading anything. Who deploys it wants the opposite: that nothing is there by
default. If the same installation tries to please both, somebody leaves the example password on the Internet.

## What to do

The first question of the installation is which one, and **it cannot be changed later**:

| | Trial | Production |
|---|---|---|
| Time | Minutes, with one command | What it needs |
| People and data | Examples | None |
| Listens | Only on the machine itself | Where it is said |
| Certificate | Its own | From Let's Encrypt, or of the organization |
| Asks | Almost nothing | What cannot be guessed |

A trial never becomes production: another installation, in another directory.

## Options

**`deployments`**: `one-with-options` (recommended if both have the same parts), or `two`, if the trial is something else, such as
a public demo with fixed data that is created again each night.

## How

1. Reject the dangerous combinations: a trial that listens on the network, or production with example people.
2. Write in the guide how much memory and disk it needs, **measured**.
3. After installing the trial, say what to do first: an address, a person and a password.
4. Test both in the CI. What cannot be tested there, such as a public certificate, is written in the guide as not tested.

## How to check it

- [ ] 👤 A person who does not know the project sees it working in less than ten minutes.
- [ ] A trial cannot listen on a public address, even if it is asked.

## When not to use it

If only you deploy it, you do not need a trial: the development environment is enough.

## What we learned

- **The memory that the guide said was not true.** It said 4 GB for everything, and one service took 7.2. Nobody had measured it
  for three versions.
- **What is not tested is always the same: the last meter.** Names, certificates and the identity of the organization. Look for
  a real place to try it soon.

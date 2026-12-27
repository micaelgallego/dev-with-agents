---
id: safe-containers
number: "3.3"
since: 0.1.0
experience: used
options:
  listening: [loopback, network]
requires: [compose-with-a-script]
related: [dependency-lanes, development-and-release]
ask:
  - Which addresses have to be reached from outside?
  - Does any service need the socket of Docker?
creates: [tests of the Compose file]
---

# 3.3 Containers that can do little

## The problem

A Compose file copied from an example runs as root, takes `latest`, and publishes the database on every network of the machine,
because Docker goes over the firewall.

## What to do

For each service:

```yaml
image: example/server:1.2.3@sha256:...      # always the same one
read_only: true                             # if it can
cap_drop: [ALL]
security_opt: [no-new-privileges:true]
```

- **Only the entry listens outside.** The administration of each component, on `127.0.0.1`, and from another machine with
  `ssh -L`.
- **Nobody has the socket of Docker.** Who has it controls the machine.
- **The files of the machine are not mounted**, except the few that are needed, and to read.
- **A test looks at the Compose file**, and fails with a port on every network or an image without digest, except your own.

## Options

**`listening`**: `loopback` (recommended for all that is not the entry), or `network`, a private one, if there are several machines.

## How

1. Start with everything closed, and open what fails. The message of the component usually says what it needs.
2. Look for another way before giving the socket: many tools that ask for it only want to know which containers there are.
3. If somebody really needs it, put a filter in the middle that only lets some requests through.
4. Let the agent [update the versions](dependency-lanes.md): a fixed image that nobody updates is worse than `latest`.

With PostgreSQL, `cap_drop: [ALL]` only works with `user: postgres`: if it starts as root, it needs capabilities to change its
user. There is an example in the [template](../templates/compose-with-a-script/compose.release.yaml).

## How to check it

- [ ] `ss --listening --tcp --numeric` in the machine only shows the ports that you expect.
- [ ] The test fails if you write `ports: ["8080:80"]`, also in the Compose file that is published.
- [ ] Each service of the published file has `cap_drop` and `no-new-privileges`, or a comment with the reason why it cannot.

## When not to use it

In a trial of five minutes in your computer. Not in the one that you publish.

## What we learned

- **What no test asks for is forgotten.** In the first audit of queve-nano, 11 of its 24 services had neither `cap_drop` nor
  `no-new-privileges`, among them the entry and the databases. This practice already counted as used.
- **To know how much disk was free, a tool asked for all the files of the machine.** It was not necessary: from inside, it could
  already see the disk of Docker.
- **The logs could reach their store without the socket**, because Docker sends them by itself.
- **Docker inside Docker with all the privileges does not protect the machine.**

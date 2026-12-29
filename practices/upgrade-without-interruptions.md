---
id: upgrade-without-interruptions
number: "4.3"
since: 0.1.0
experience: used
options:
  machines: [one, several]
requires: [compose-with-a-script, checks-instead-of-review]
related: [backup-and-way-back, maintenance-branch]
ask:
  - Which services can run twice at the same time with the same database?
  - How long can an answer in progress take?
creates: [the function replace of the script, an upgrade test with people]
---

# 4.3 Upgrade without interruptions, on one machine

## The problem

`docker compose up` with new images stops each service, and then starts it. With several that wait for each other, nobody is
answered for a minute or two, and what was in progress is lost.

## What to do

Replace one service at a time: the new container starts **next to** the old one, and when it is healthy, the old one finishes
its answers and leaves. If the new one does not work, it is removed and the old one goes on.

What there is only one of, such as the databases and the entry, stops for some seconds, and only if it changes. The notes of the
version say it.

| Our measure | Without an answer |
|---|---|
| Before | From 81 to 101 seconds |
| After, when the entry changes | About 2 seconds, once, in all the parts at the same time |
| After, when it does not | 0 failed requests of some 9,000 |

The last two rows are of queve-nano, asking each part 20 times a second, and the model 4 times, with a new connection for each
request. It is one run, in a machine without other use. In the last row, two services were replaced. Signing in, writing in the
chat and connections that are reused were not measured.

## Options

**`machines`**: `one` (this practice), or `several`, with the entry and the databases duplicated: no interruption at all, and
much more to maintain.

## How

1. A service that runs twice cannot publish a port of the machine. Everything goes in through the entry, administration too.
2. For each service, in the order in which they need each other:

   ```bash
   old=$(docker compose ps --quiet "$service")
   docker compose up --detach --wait --no-deps --no-recreate --scale "$service=2" "$service"
   docker stop --time 600 "$old" && docker rm "$old"
   ```

   Do it only if its configuration has changed: compare the label `com.docker.compose.config-hash` with
   `docker compose config --hash`.
3. Look at how each component stops: if it finishes its answers, how long it waits, and if it accepts connections before it is
   ready. All of them have an option for that.
   In your own code: when it is told to stop, it answers who has already connected, and then it closes. With connections that
   are reused, close the idle ones, or the old container waits until the limit.
4. **A change in the database has to work with the previous version**, which goes on for some minutes: add, and do not remove.
5. Replace the entry alone, at the end. Make it try again soon when it cannot connect: while a container is replaced, its name
   has two addresses, and one of them may have left. With Caddy, `lb_try_duration` and a `dial_timeout` of half a second.
   If there is a Compose file for development, the entry is the same in both.
6. Test it with people: during the upgrade, ask each part many times a second, and keep a long answer
   open. Twice a second is too little: in a small test service, it found nothing where 20 found a lost request in
   each upgrade. The fault was of the service, that closed badly (step 3), and not of the replacement.
   Measure also how long each request waits, with a limit of 1.5 seconds, and send each one in its own thread: if not, one that
   waits stops the next ones and hides the problem. Replace each service several times, because the fault does not appear in
   each one.
7. If the new one does not start, show its last logs before removing it, and put back the files of the previous version. If not,
   the next start tries the broken one again. The template does it; queve-nano, not yet.

## How to check it

- [ ] The upgrade test fails if a part does not answer for more than some seconds.
- [ ] With a new version that does not start, the old one goes on answering.
- [ ] 👤 Try by hand what the test does not do: sign in, write, and create something while it is upgraded.

## When not to use it

If nobody uses it at night, a minute of interruption costs less than this.

## What we learned

- **No request failed, and some waited 2 seconds.** The entry tried first the address of the container that had just left, and
  Go waits at least 2 seconds before trying the next one. In a small test service it happened in 7 of 11 replacements, and
  trying again soon, the slowest request was of 0.8 seconds. In queve-nano it did not happen in 9, with the same version of
  Caddy, and the reason of the difference is not known.
- **A test with only one replacement passed with the fault inside.** It found it in one run and not in the next one.
- **The first test passed, and it was not enough.** It asked for pages. Signing in and writing in the chat failed, for three
  different reasons.
- **The entry reuses connections.** It went on sending messages to the container that was leaving. A new connection for each
  request solved it, for one more millisecond.
- **A component accepted requests before being ready.** It had an option to wait.
- **The names of the containers change** when they are replaced. A search in the logs used them.
- **It needs more memory while it lasts**: that of the largest service that is replaced.

---
id: optional-modules
number: "3.6"
since: 0.1.0
experience: used
options:
  mechanism: [profiles, overrides]
requires: [compose-with-a-script, configuration]
related: [little-own-code]
ask:
  - Which parts would somebody not want?
  - What does the entry show when a part is not there?
creates: [profiles in the Compose file]
---

# 3.6 Parts that can be left out

## The problem

Not everybody wants everything. If each part is mandatory, the smallest deployment needs the machine of the largest.

## What to do

Each optional part is **one option** for the person, such as `CHAT=yes`, and a
[profile](https://docs.docker.com/compose/how-tos/profiles/) in Compose, that they never see.

- **The rest works without it**: nothing waits for it, and its addresses go to another place.
- **Leaving it out does not delete its data.** If it is chosen again, everything comes back. Deleting is another step, on
  purpose.
- **What is new and expensive starts turned off.** What makes the first impression good starts turned on.

## Options

**`mechanism`**: `profiles` (recommended), or `overrides`, one more Compose file for each part, when it changes services that
already exist.

## How

1. Mark its dependencies as optional, with `required: false` in `depends_on`.
2. Make the entry know if the part is there, and send people to what there is.
3. Remove its containers when it is turned off. Compose does not do it.
4. When everything is deleted, delete also the data of the parts that are turned off: `docker compose --profile '*' down --volumes`.
5. Test the four moments: with it, without it, with it again, and uninstalling when it is turned off.

## How to check it

- [ ] Turning it off and on again keeps the data.
- [ ] Uninstalling with the data, when it is turned off, leaves no volume.
- [ ] Without it, no page shows an error, and no log repeats that something is missing.

## When not to use it

Each optional part doubles what has to be tested. If nobody has asked to leave it out, it is not optional.

## What we learned

- **Uninstalling with all the data left the one of a part that was turned off.** Compose only deletes what is active. The
  conversations of a chat were still on the disk, and the next installation did not start, because it found a database with
  another password.
- **A driver or a format cannot always be chosen with a variable.** Compose rejected the options of one kind of logs with the
  other. The installation writes one or the other.
- **Nobody noticed that the container went on running after turning it off**, until a test looked for it.

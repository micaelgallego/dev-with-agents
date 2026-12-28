---
id: backup-and-way-back
number: "4.2"
since: 0.1.0
experience: used
options:
  copies: [local, remote]
requires: [compose-with-a-script]
related: [upgrade-without-interruptions]
ask:
  - What data cannot be lost, and where is it?
  - How much work can be lost: a day, an hour, nothing?
creates: [the commands backup and restore]
---

# 4.2 A copy before each upgrade, and a way back

## The problem

An upgrade changes the databases, and the previous version cannot read them any more. Without a copy, there is no way back. And
a copy that nobody has restored may not be one.

## What to do

- **`upgrade` always copies first.** If the copy fails, nothing changes.
- **`restore` goes back completely**: the data, the configuration and the version.
- **The copy has all that is needed**: the databases, `.env` with its secrets, and the files of that version.
- **It is tested in each change**, restoring it and looking for something that was there.

## Options

**`copies`**: `local`, on the same machine, that protects from an upgrade; and `remote`, that also protects from losing the
machine. The first one is part of the product. The second one, of each deployment, and the guide has to say it.

## How

1. Use the tool of each database, with the service running.
2. Write the copy with another name, and rename it at the end: a copy with its name is complete.
3. Give it the permission `600`. It has all the secrets.
4. Let `restore` work in an empty directory: the day that it is needed, the machine may be another one.
5. Before restoring, check that the files are not damaged, and ask to write a word: what was written after the copy is lost.
6. Say in the guide that nothing deletes the old copies, or delete them.

## How to check it

- [ ] A test creates something, copies, creates something else, restores, and finds only the first.
- [ ] A copy that fails in the middle stops the upgrade, and the service goes on.

## When not to use it

If there is no data, or if it can be created again.

## What we learned

- **A restore that ignores the errors hides the real ones.** `pg_dumpall --clean` always gives one, because it cannot delete the
  user that is connected. With `pg_dump --create --clean --if-exists` there is none, and the first one stops it.
- **What is in memory is also data.** The counters of what was spent were not in the databases: after a restore they said
  something else, and they are cleaned.
- **Not every format can be read again.** A dump was missing content of an extension, and the files of the database were not.

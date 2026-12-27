---
id: configuration
number: "3.3"
since: 0.1.0
experience: used
options:
  place: [env-file, external]
requires: [compose-with-a-script]
related: [optional-modules, trial-and-production]
ask:
  - Which few options does a person really have to decide?
  - Which secrets can be generated?
creates: [config.py, .env]
---

# 3.3 Options for people, and secrets that are generated

## The problem

A `.env` with sixty variables, half of them secrets, is copied from an example with the same passwords for everybody. A wrong
value is discovered when a container restarts again and again.

## What to do

One file, `.env`, written by the installation, with three parts:

1. **The options**, few, each one with its explanation and its possible values. The only part that a person changes.
2. **The secrets**, generated for that installation. They never change.
3. **What is calculated** from the options each time, such as the parts that start.

And three rules:

- **Check everything before changing anything.** If an option is wrong, it says its name and leaves all as it was.
- **An upgrade adds what is missing**, and keeps the values, the comments and the other lines.
- **There are good default values**, and the examples of the guide work as they are.

## Options

**`place`**: `env-file` (recommended for one machine), or `external`, if there is already a manager of secrets.

## How

1. Define the options in one place of the code: name, explanation, possible values and default value. The parameters, the file
   and the check come from there. The template `config.py` does it in Python: it reads the current `.env` and writes the
   complete one. Connect its `main` to a command of your image, such as `init`, which is the one that the script of
   [`compose-with-a-script`](compose-with-a-script.md) runs to install, to change an option and to upgrade.
2. Create `.env` with the permission `600`, and write it in one step, so that a failure does not leave half of it.
3. Do not accept a password as a parameter, because the other users of the machine can see it. Ask for it, or read a variable.
4. Say in the guide that without `.env` some data cannot be read, and that it must be copied.

## How to check it

- [ ] Two installations have different secrets.
- [ ] A wrong value in each option gives its name, and the file does not change.
- [ ] Installing without questions fails and names what is missing.

## When not to use it

If there are only two or three variables and no secrets.

## What we learned

- **Nobody reads sixty variables, but everybody changes six.**
- **A service may not start with an empty value.** The alerts did not start without a destination: the default is that the file
  is not there.
- **Changing an option has to be the same command as starting.** One command less to remember.

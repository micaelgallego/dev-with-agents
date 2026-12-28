---
id: compose-with-a-script
number: "3.1"
since: 0.1.0
experience: used
options:
  script: [bash, none]
requires: []
related: [configuration, upgrade-without-interruptions, backup-and-way-back]
ask:
  - Is one machine enough?
  - Who installs it: the same people that develop it, or others?
creates: [the script with the name of the product, compose.release.yaml]
---

# 3.1 Docker Compose, with one script

## The problem

A service made of several containers needs an order, files, secrets and commands. If they are in a guide, each person does them
in a different way, and the upgrades are different too.

## What to do

Everything runs with Docker Compose, and **one script** does what has several steps:

```text
./product install | start | stop | status | logs | backup | restore | upgrade | uninstall
```

- **It is only one file.** Who installs downloads it in an empty directory. The rest, the Compose file and `.env`, is written
  by the script, from the image of the version.
- **It only calls Docker.** Nothing else is installed in the machine, and `docker compose` also works in that directory.
- **It has the number of its version**, and each version publishes its own.
- **It asks, or it does not.** Without options, it asks for what it needs. With options, it never asks: for other scripts.

## Options

**`script`**: `bash` (recommended), or `none`, only Compose, if there is nothing to generate or to check.

## How

1. Put the logic that needs a language in a command of your image, such as `init`, and let the script run it with
   `docker run`. The script is only the order of the steps.
2. Put the configuration files inside the Compose file, in `configs:` with `content:`. So the version is a file and some
   images, and nothing is missing in the other machine. Compose cannot do it in a container with `read_only: true`: there, put
   the configuration in a variable, as the entry of the template does.
3. Give a health check to each service, and start with `--wait`: the script ends when it works, or says what does not.
4. Leave a place for the changes of who deploys it: a `compose.override.yaml` that no upgrade touches.
5. Do not let two commands work at the same time: a directory that is created at the beginning is enough as a lock.
6. Before anything that deletes data, ask to write a word.
7. Test the script in the CI as a person uses it: in an empty directory, installing, changing, upgrading and removing.

## How to check it

- [ ] In a machine with only Docker, one command leaves it working.
- [ ] `uninstall` without options keeps the data, and with the option leaves nothing: neither containers nor volumes.
- [ ] `shellcheck` has nothing to say.

## When not to use it

If it needs several machines from the first day, look at Kubernetes or a platform. If you already have one, use it.

## What we learned

- **Compose does not stop what is no longer chosen.** After turning off a part, its container goes on. The script removes it.
- **Compose does not see that the content of a file has changed.** A label with its hash makes it create the container again.
- **A file of configuration cannot be written in a container that is read-only.** It only failed when it was installed for real.

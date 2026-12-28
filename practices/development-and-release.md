---
id: development-and-release
number: "3.4"
since: 0.1.0
experience: used
options:
  files: [two, one-with-overrides]
requires: [compose-with-a-script, checks-instead-of-review]
related: [trial-and-production]
ask:
  - What does who develops need that who deploys must never have?
creates: [compose.yaml, compose.release.yaml, a test that compares them]
---

# 3.4 One Compose file to develop, and another one to publish

## The problem

Developing needs to build the images, to mount the files of the repository, open ports and example people. Deploying needs the
opposite. With only one file full of conditions, a mistake of development reaches production.

## What to do

| | `compose.yaml` | `compose.release.yaml` |
|---|---|---|
| For | Who develops, and the tests | Who deploys |
| Images | Built from the code | Published, with their number |
| Configuration | Files of the repository | Inside the file |
| Restart | No | Always |
| Secrets | Generated for development | Generated in each installation |
| Identity provider, and others | Imitated | The real one |

They are two files, and **a test compares them**: the same services, with the same versions of the images.

## Options

**`files`**: `two` (recommended), or `one-with-overrides`, if the differences are few.

## How

1. Write the file of the release by hand. A generator of the second one from the first is more code than the repetition.
2. When publishing, put the configuration files inside it and the number of the version in the images.
3. Test that no path of the repository is left in it, and that no service of development is there.
4. Give another `name:` to each file. With the same one, they share containers and data in the same machine.
5. In development, publish the ports only on `127.0.0.1`. Docker goes over the firewall of the machine.

## How to check it

- [ ] Changing the version of an image in only one of the files fails.
- [ ] The release starts in a machine without the repository.

## When not to use it

With one or two services, a file and a small override are enough.

## What we learned

- **Almost each change touches both files**, and the agent forgets the second one. The test is what remembers it.
- **Something can work in one and not in the other**: a file mounted as read-only is accepted in development, and the one that is
  inside the Compose file is not.

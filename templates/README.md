# Templates

The files of the practices, in a directory for each one, with the same paths that they have in a project. Most of them
come from a real project, without what was only of it.

| Mark | What to do with it |
|---|---|
| `__PROJECT__` | The name of the repository, which is also the one of the script and of the directories |
| `__OWNER__` | The person or the organization that owns the repository |
| `__IMAGE__` | The name of the published image, such as `ghcr.io/example/shop` |
| `__BOT_NAME__`, `__BOT_EMAIL__` | The identity of the bot in Git. With a GitHub App, `git config user.name` and `user.email` after `scripts/github_app.sh setup` |
| `__MAINTAINER__` | The GitHub user of the person who decides |
| `__PURPOSE__` | One sentence: what it is and for whom |
| `ADAPT` | Something that depends on the project. Read it, change it and remove the mark |

After copying, `grep -rnE '__[A-Z_]+__|ADAPT' .` in the project finds what is left. The versions of the images and the
actions are the ones of when the template was written: [`dependency-lanes`](../practices/dependency-lanes.md) updates them.

Some files are of a practice that you may not use: a comment says which one. In the middle of a set up, a link or a job can
name a file of a later practice. The checks are only right at the end.

The practices without a directory here have no common files: they are applied with their text.

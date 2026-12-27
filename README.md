# SDLC handbook

How to develop, publish and operate a small web service when a coding agent does most of the work and a person decides.

Each practice comes from a real project, where it was used and where it failed. The first one is
[queve-nano](https://github.com/queve-ai/queve-nano), a platform of some 25 services deployed with Docker Compose.

> [!NOTE]
> The first version is being written: the practices are here, and the templates and the skill are not yet.

## What there is

| | For whom | State |
|---|---|---|
| [Practices](practices/README.md) | People, and agents. Each one says which problem it solves, how, with which options, and when not to use it | Ready |
| Templates | A new project: the files of each practice, ready to adapt | Planned |
| Skill | Claude Code: it asks about your project, chooses the practices with you and applies them | Planned |

## Use it in your project

1. Choose the [practices](practices/README.md) and their options. None is mandatory, and few projects need all.
2. Write them in a file [`sdlc-handbook.yaml`](adoption.md), with the version of the handbook. It says on what your
   project is based, and lets you know later what has changed.
3. Follow each one. The steps that only a person can do, such as creating accounts and tokens, are marked.

With an agent, give it the address of this repository and ask it to do the same.

## Versions

The handbook has versions, such as 0.1.0, and each one has its tag and its [changes](CHANGELOG.md):

- **Major**: a practice changes so much that who uses it has to do something.
- **Minor**: a new practice, or a new option.
- **Patch**: a correction, or a better explanation.

Before 1.0.0, a minor version can also ask for changes. It says so.

## License

[Apache 2.0](LICENSE)

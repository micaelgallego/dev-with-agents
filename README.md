# dev-with-agents

How to develop, publish and operate a web service when a coding agent does most of the work and a person decides.

It is an opinionated guide for one developer and a coding agent. It has a development process, and also decisions of technology
for one kind of application: web services deployed with Docker Compose. It is a common framework, and not a rule: there are
optional parts, and a project can do something in another way.

## Why

With coding agents, most of the ceremony of software development is no longer needed. Nobody has to estimate, divide the work
between people, hold a meeting to say how it is going, or wait days for a review. One person says what they want, and has it
working the same day.

But something has to take its place. How do you know that it works, if nobody has read each line? Who published that version?
How is it upgraded without losing data? Why was it done so? Each project that starts without an answer discovers it again,
usually after a failure.

The answers are almost always the same. They are here, written once:

- **A project starts with them**, and spends its time on what makes it different.
- **They are known by whoever arrives**, a person or an agent, because all the projects work in the same way.
- **They improve.** What one project learns is added here, and the others can take it: each one knows on which version it is
  based, and what has changed since then.

Everything comes from real use. Each practice says what failed and when it is not worth it, and how much it has been tested.
The first project is [queve-nano](https://github.com/queve-ai/queve-nano), a platform of some 25 services deployed with Docker
Compose.

## What there is

| | For whom |
|---|---|
| [Practices](practices/README.md) | Each one says which problem it solves, how, with which options, and when not to use it |
| [Templates](templates/README.md) | The files of the practices, ready to adapt: rules for the agent, workflows, scripts |
| [Skill](skills/dev-with-agents/SKILL.md) | Claude Code applies them with you: it asks, proposes few, and says what only you can do |
| [Slides](slides/slides.md) | The same in twenty minutes, to present it to others |

## Use it

With Claude Code, in the directory of your project:

```text
/plugin install dev-with-agents --marketplace micaelgallego/dev-with-agents
/dev-with-agents
```

It sets up a new project, compares an existing one with the practices without changing it, or tells you what is new since
your version. With another agent, give it the address of this repository and ask it to follow
[the skill](skills/dev-with-agents/SKILL.md).

By hand:

1. Read the [index](practices/README.md), and choose. None is mandatory, and few projects need all.
2. Write your choice in [`dev-with-agents.yaml`](adoption.md), with the version of the guide and the options.
3. Apply them in the order of the index. The steps that only a person can do, such as creating accounts, are marked with 👤.

## Versions

The guide has versions, such as 0.1.0, and each one has its tag and its [changes](CHANGELOG.md):

- **Major**: a practice changes so much that who uses it has to do something.
- **Minor**: a new practice, or a new option.
- **Patch**: a correction, or a better explanation.

Before 1.0.0, a minor version can also ask for changes. It says so.

Each change names its practice and its files, and says what a project that already uses it has to do, and who can ignore it.

## Contribute

What your project has learned is what is missing here: a practice that failed, another option, a case where it is not worth it.
Open an issue and say what happened. A practice needs a real project behind it.

## License

[Apache 2.0](LICENSE)

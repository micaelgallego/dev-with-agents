---
name: dev-with-agents
description: Set up, audit or update the development process of a project with the practices of dev-with-agents - bot account, specifications, CI in place of review, releases, Docker Compose deployment, upgrades and dependency maintenance. Use when the user wants to start a project with these conventions, to compare a project with them, or to move to a newer version of the guide, or when the project has a file dev-with-agents.yaml and its process is discussed.
---

# Apply dev-with-agents

The guide is two directories above this file: `${CLAUDE_SKILL_DIR}/../..`. Its files are the source. Do not apply a
practice from memory.

- `practices/README.md`: the index, in the order in which they are applied.
- `practices/<id>.md`: each practice. `templates/<id>/`: its files. `templates/README.md`: the marks to fill in.
- `adoption.md`: the file `dev-with-agents.yaml`. `CHANGELOG.md`: what changed in each version.
- `.claude-plugin/plugin.json`: the version of the guide that you have.

Talk in the language of the user. Write in the repository in the language of the repository.

## Choose what to do

- The project has no `dev-with-agents.yaml`, and is new or almost empty: **set up**.
- It has no `dev-with-agents.yaml`, and there is code: **audit**, and then set up what the user chooses.
- It has it, with an older version than yours: **update**.
- It has it, with the same version: **audit** against what it says that it uses.

## Set up

1. Read the index and the repository. Then only the block at the top of each practice: `ask`, `requires` and `options`.
2. Propose which practices to use, in a short table: the practice, its option, and one line with the reason. Propose few. What
   the project does not need goes to `not-used` with its reason. The section *When not to use it* decides.
3. Ask at once everything that the repository does not answer, and that would change the result. For the rest, take the
   recommended option and say so.
4. After the user says yes, write `dev-with-agents.yaml`, and apply the practices one by one, in the order of the index. For each:
   1. Read it whole.
   2. Copy its templates, with the same paths. Do not overwrite a file that exists: join them.
   3. Fill in the marks. An `ADAPT` that you cannot resolve is a question, and not something to invent.
   4. Go through *How to check it*. Run what can be run.
   5. Commit it apart.
5. The steps with 👤 are of the user: accounts, credentials, and rules of the repository. Join them in one list at the end, in
   order, with the exact address and what to press. Never ask for a secret in the conversation: say where to save it.
6. Finish with what works, what waits for the user, and what has not been checked.

In a new repository, these commits go directly to its default branch, because its rules do not exist yet, and its checks are
only right after the last practice. In one that already has rules, or people who use it, each practice has its own pull request.

## Audit

Change nothing: neither files, nor branches, nor anything in GitHub.

1. Look at the default branch of the remote, and not at the working copy, which can be half done. Ask where the decisions and
   the rest of the process are, if they are not in the repository.
2. Read each practice whole, and compare *What to do* and *How to check it* with what the repository does. The checks alone do
   not cover everything.
3. Do not run a check that needs a push, a pull request or a deployment. Look for proof that it already happened, such as a run
   of the CI, and say which one. If there is none, write *not verified*, and who can do it.
4. Answer with a table: the practice with its number, its state, the evidence, and what it would give. Say what you have seen, and what only a
   document says. The states are:

   | State | When |
   |---|---|
   | `done` | All of *What to do* is seen. What is not verified goes next to it |
   | `partly` | Something of *What to do* is missing |
   | `different` | It is done in another way, and it works |
   | `missing` | It is not done, and it would be useful |
   | `not needed` | *When not to use it* applies |

5. If the project has branches of patches, look first if there is more than one `*.x`, and if its weekly workflow or Renovate look
   at all of them. Say it before anything else: a patch of an old version can be published by itself as the latest one.
6. Put first the three that are worth most for this project, with the reason.

## Update

1. Compare the version of `dev-with-agents.yaml` with yours, and read `CHANGELOG.md` between them.
2. See exactly what changed in the guide. The directory of the guide has no history, so clone the repository in a temporary
   directory, and compare the two tags, for the practices that the project uses:

   ```bash
   git clone https://github.com/micaelgallego/dev-with-agents
   git -C dev-with-agents diff v0.1.0 v0.2.0 -- practices templates
   ```

   What is in that comparison is a change of the guide. Any other difference between a template and the file of the project is
   an adaptation of the project, or something from before: do not touch it. If you cannot clone it, say that you only have the
   changes of `CHANGELOG.md`, and that you cannot separate the rest.
3. Look at what the project has already done: its default branch in the remote, its tags, its maintenance branches and its open
   pull requests. A change can be in a patch and not in the default branch.
4. Tell the user only what affects the practices that they use, and the new ones that could be useful. For each change, say
   what it asks for, in which files, and what whoever has the project installed will notice. Ask for the reason of what they do
   not want.
5. Apply what they choose. Take the change to the file of the project by hand, and keep its adaptations: do not copy the
   template over it. Each change has its own pull request, and the last one changes `version` to your version.
6. Write what they do not want: in `not-used` if it is a whole practice, and in `different` if it is a part of one that they
   use, with the reason and the version in which they saw it. So the next update does not ask again. What does not affect the
   project, because it does not have that part, is not written.

## Rules

- Do not publish, delete, pay or change who has access without a yes of the user to exactly that.
- Do not say that a practice is applied without saying which of its checks have not been done.
- If the project already has a convention that works, the convention wins.
- If a practice is wrong or is not enough, say it, and offer to propose a change in the guide.

---
id: bot-account
number: "1.1"
since: 0.1.0
experience: used
options:
  token: [fine-grained, classic, app]
  merge: [automatic, manual]
requires: []
related: [checks-instead-of-review, unattended-review]
ask:
  - Does the repository belong to an organization, or to a person?
  - Who is responsible for what the bot does?
creates: []
---

# 1.1 An account for the agent

## The problem

If the agent uses the account of a person, everything looks as if the person had done it: commits, comments, merges. Nobody
can tell who decided what. And the agent has all the power of that person, also in their other repositories.

## What to do

Give the agent its own GitHub account. It can write in the repositories where it works, and nothing else: it cannot
change the rules of the branches, the secrets or who has access. Its name says that it is a bot, and its profile, who is
responsible for it.

So the rules that the person sets are real limits: the agent works inside them and cannot remove them.

## Options

**`token`**: what the bot uses in the CI, when a workflow has to act as the bot.

| Value | When | Its limits |
|---|---|---|
| **`fine-grained`** (recommended) | The repository belongs to an organization | The bot has to be a **member** of the organization. It expires |
| `classic` | The repository belongs to a person, or the bot can only be a collaborator | It reaches every repository of the bot |
| `app` | Several repositories, or a team | A GitHub App: more to set up, and its tokens last an hour |

**`merge`**: who merges what the bot does.

| Value | When |
|---|---|
| **`automatic`** (recommended with [`checks-instead-of-review`](checks-instead-of-review.md)) | The bot merges when the required checks pass |
| `manual` | There are few tests, or a mistake is expensive. A person approves each pull request |

## How

### 1. The account 👤

1. Create a GitHub account for the bot, with its own email address. GitHub allows a person one free account of this kind,
   a *machine account*, besides their own.
2. Choose a name that says what it is, such as `ana-perez-bot`. In its profile, write that it is automatic and who is
   responsible.
3. Turn on two-factor authentication.

### 2. Its access 👤

1. In an organization, invite it as **Member**, never as Owner: `https://github.com/orgs/<organization>/people`.
2. Give it the role **Write** in the repository, and not Maintain or Admin:
   `https://github.com/<organization>/<repository>/settings/access`.

### 3. The rules of the branch 👤

In `https://github.com/<organization>/<repository>/settings/rules`, a rule for the default branch, without exceptions for
anybody:

- Require a pull request before merging. With `merge: automatic`, zero approvals.
- Require status checks to pass.
- Block force pushes, and restrict deletions.

### 4. Its identity in the machine of the agent

The commits must have the name of the bot, and an address that is not of a person. GitHub gives one to each account:

```bash
gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"'   # with the session of the bot
git config --global user.name "Ana Pérez (bot)"
git config --global user.email "<the address of the previous command>"
```

### 5. The token for the CI 👤

Only if a workflow has to act as the bot, for example to open pull requests. The one that GitHub Actions gives is not
enough: the pull requests that it opens do not start other workflows without an approval.

1. With the session of the bot, in `https://github.com/settings/personal-access-tokens/new`: *Resource owner*, the
   organization; *Only select repositories*, the one that it needs.
2. Give it only the permissions of its workflows. To open and merge pull requests, *Contents* and *Pull requests* to write.
   If it also changes files of `.github/workflows`, *Workflows*.
3. The organization may have to approve it:
   `https://github.com/organizations/<organization>/settings/personal-access-token-requests`.
4. Save it as a secret of the repository, and write down when it expires.

## How to check it

- [ ] `gh api repos/<owner>/<repository> --jq .permissions`, with the session of the bot, says `"admin": false`.
- [ ] A direct push of the bot to the default branch is rejected.
- [ ] No commit of the agent has the address of a person. Look at the ones of a pull request, because a squash merge hides them:
  `gh api repos/<owner>/<repository>/pulls/<number>/commits --jq '.[].commit.author.email'`.
- [ ] 👤 The list of exceptions of the rule is empty. The session of the bot cannot see it.
- [ ] What a workflow does with the token appears with the name of the bot.

## When not to use it

- If the agent only proposes changes on your computer, and you make each commit.
- If the organization does not allow machine accounts. A GitHub App can do most of it.

## What we learned

- **A collaborator cannot create a fine-grained token for an organization.** We asked for the token before making the bot a
  member. It could only be created with the account of the person, and the first automatic issue had their name.
- **Git takes the global identity of the machine without saying it.** On a machine where a person had also worked, a new
  repository would have published their email address. We set the identity in each repository before the first commit.
- **A token can be copied broken.** A narrow terminal writes it in two lines, and the line break is saved in the secret. The
  error was not about the permissions, although it seemed so.
- **Without a date in the calendar, everything stops the day that the token expires.**

## Example

queve-nano uses `token: fine-grained` and `merge: automatic`. Its
[process](https://github.com/queve-ai/queve-nano/blob/1faf4eb36980cd5a28fba7145905171950883bf9/docs/development/process.md) says what the bot does and what
the person decides, and its
[dependencies](https://github.com/queve-ai/queve-nano/blob/1faf4eb36980cd5a28fba7145905171950883bf9/docs/development/dependencies.md#its-token), for what it
uses the token.

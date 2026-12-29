---
id: bot-account
number: "1.1"
since: 0.1.0
experience: used
options:
  identity: [app, machine-account]
  merge: [automatic, manual]
requires: []
related: [checks-instead-of-review, unattended-review, agent-session]
ask:
  - Does the repository belong to an organization, or to a person?
  - Who is responsible for what the bot does?
  - In which machines does the agent work?
creates: [scripts/github_app.sh]
---

# 1.1 An account for the agent

## The problem

If the agent uses the account of a person, everything looks as if the person had done it: commits, comments, merges. Nobody
can tell who decided what. And the agent has all the power of that person, also in their other repositories.

## What to do

Give the agent its own identity in GitHub. It can write in the repositories where it works, and nothing else: it cannot
change the rules of the branches, the secrets or who has access. Its name says what it is, and who is responsible for it.

So the rules that the person sets are real limits: the agent works inside them and cannot remove them.

**Use it little.** An agent can do in an hour what a person does in a week, and GitHub can suspend an account for its
activity. See [Little activity](#little-activity).

## Options

**`identity`**: who the agent is in GitHub.

| Value | When | Its limits |
|---|---|---|
| **`app`** (recommended) | Almost always. A GitHub App belongs to a person or an organization, and is not another user. You choose its repositories and permissions, and its tokens last an hour | More to set up. It cannot push images to ghcr.io from outside GitHub Actions |
| `machine-account` | A tool does not accept an App | A normal account for a machine. GitHub allows one free account of this kind for each person. Its tokens last months |

**`merge`**: who merges what the bot does.

| Value | When |
|---|---|
| **`automatic`** (recommended with [`checks-instead-of-review`](checks-instead-of-review.md)) | The bot merges when the required checks pass |
| `manual` | There are few tests, or a mistake is expensive. A person approves each pull request |

> [!NOTE]
> We worked with a machine account until GitHub suspended it, and with an App only since then. Its session in the machine of
> the agent is tested: push, pull requests and merges. Its token in the workflows is not tested yet.

## How, with a GitHub App

### 1. Create it 👤

1. Open this address with your account, after changing the name and the address of the project. It fills in the form:

   ```text
   https://github.com/settings/apps/new?name=ana-perez-agent&url=https://github.com/ana-perez/shop&public=false&webhook_active=false&actions=write&contents=write&issues=write&pull_requests=write&workflows=write&checks=read&statuses=read
   ```

2. Look at what it has filled in:
   - *Webhook*, *Active*: not marked.
   - *Repository permissions*: write in *Actions*, *Contents*, *Issues*, *Pull requests* and *Workflows*. Read in *Checks*,
     *Commit statuses* and *Metadata*. Nothing in *Administration* or *Secrets*: with them it could remove its limits.
   - *Where can this GitHub App be installed?*: *Only on this account*. If it has to work also in an organization, *Any
     account*. Others could install it in their repositories, and that gives them nothing in yours.
3. Press *Create GitHub App*, and write down its *App ID* and its *Client ID*. They are not secret.

[Renovate](dependency-lanes.md) asks for more: write in *Checks* and *Commit statuses*, and read in *Dependabot alerts*,
*Administration* and *Members* of the organization. After changing the permissions, each installation has to accept them.

### 2. Install it 👤

In the menu of the App, *Install App*, and in each account: *Only select repositories*, and the ones where the agent works.
The option *All repositories* also gives the private ones and the ones of the future.

### 3. Its key, one for each machine 👤

1. In the menu of the App: *Credentials*, *Key pairs*, *New key*. It downloads a file `.pem`. *Client secrets* is not needed.
2. In the machine of the agent, take it to `~/.config/github-app/key.pem`, and delete it from where it was downloaded:

   ```bash
   mkdir -p -m 700 ~/.config/github-app
   mv <the file>.pem ~/.config/github-app/key.pem && chmod 600 ~/.config/github-app/key.pem
   echo <the App ID> > ~/.config/github-app/id
   ```

With a key for each machine, you can remove one without stopping the others. Any of them opens **all** the repositories where
the App is installed: never paste it in a conversation, nor take it to a machine that you do not trust.

### 4. The session of the agent

The template `scripts/github_app.sh` asks for the tokens, each one only for one repository:

```bash
scripts/github_app.sh setup <owner>/<repository>                         # once in each clone: who signs, and git push
export GH_TOKEN=$(scripts/github_app.sh token <owner>/<repository>)      # for gh, each hour
```

### 5. The workflows 👤

Only if a workflow has to act as the bot: what GitHub Actions does with its own token does not start other workflows, or they
wait for an approval. In `https://github.com/<owner>/<repository>/settings/secrets/actions`:

- In *Variables*, `APP_CLIENT_ID`, with the *Client ID*.
- In *Secrets*, `APP_PRIVATE_KEY`, with all the text of a new key, only for this.

The templates ask for a token with [`create-github-app-token`](https://github.com/actions/create-github-app-token).

## How, with a machine account

1. 👤 Create the account by hand, with its own email address. Choose a name that says what it is, such as `ana-perez-bot`.
   In its profile, write that it is automatic and who is responsible. Turn on two-factor authentication.
2. 👤 In an organization, invite it as **Member**, never as Owner. Give it the role **Write** in the repository, and not
   Maintain or Admin.
3. Its commits have its name, and the address that GitHub gives to each account:

   ```bash
   gh api user --jq '"\(.id)+\(.login)@users.noreply.github.com"'   # with the session of the bot
   ```

4. 👤 Its token for the workflows. In an organization, a *fine-grained* one, only for that repository, with write in *Contents*
   and *Pull requests*, and in *Workflows* if it changes files of `.github/workflows`. The organization may have to approve it.
   In the repository of a person, only a *classic* one works, and it reaches all the repositories of the bot. Save it as a
   secret, and write down when it expires.

## What it signs

The author of a commit or of a pull request already says that it is a bot. So they do not have the lines that some agents add,
such as `Generated with`, `Co-Authored-By` or the address of the session: they say nothing new, and that address is only of the
person. The template `AGENTS.md` says it.

With several sessions, all of them sign as the same App. With one for each repository, it is almost always known which one it
was. How to write it down when it is not is still to be designed.

## The rules of the branch 👤

In `https://github.com/<owner>/<repository>/settings/rules`, a rule for the default branch, without exceptions for anybody, and
not for the bot either:

- Require a pull request before merging. With `merge: automatic`, zero approvals.
- Require status checks to pass.
- Block force pushes, and restrict deletions.

## Little activity

GitHub does not allow
[excessive automated activity](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies),
and does not say how much is too much. Its technical limits are
[80 creations a minute and 500 an hour](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api), and being
under them does not guarantee anything. Write in `AGENTS.md` some limits of your own, much lower. These are ours, and they are a
choice and not a measure:

- **Three or four pull requests a day** in each repository, with the changes grouped.
- **One session for each repository.** The others send it a message, and do not write there.
- **Test in the machine before pushing**, and not with the CI.
- **Do not ask in a loop** if the checks have ended: wait, and look once. Leave a second or more between two writes.
- **If GitHub says that there is a limit, stop** and tell the person. Going on can make it worse.
- **No test repositories** in the account of the bot.

## How to check it

- [ ] A direct push of the bot to the default branch is rejected.
- [ ] With an App, `gh api installation/repositories --jq '.repositories[].full_name'` only says the repository of the token.
- [ ] 👤 In the settings of each installation, the list of repositories is the one that you want.
- [ ] With a machine account, `gh api repos/<owner>/<repository> --jq .permissions` says `"admin": false`.
- [ ] No commit of the agent has the address of a person. Look at the ones of a pull request, because a squash merge hides them:
  `gh api repos/<owner>/<repository>/pulls/<number>/commits --jq '.[].commit.author.email'`.
- [ ] 👤 The list of exceptions of the rule is empty. The session of the bot cannot see it.
- [ ] `git log --format=%B | grep -iE 'generated with|co-authored-by|claude.ai'` finds nothing new.
- [ ] What a workflow does with the token appears with the name of the bot.

## When not to use it

- If the agent only proposes changes on your computer, and you make each commit.

## What we learned

- **GitHub suspended our machine account, and we were not told why.** In two days, two sessions had opened and merged many
  pull requests with it, had published images and had created a repository. We do not know if that was the cause. The person
  appealed, and it is not answered yet.
- **What the account had written disappeared for everybody**: its issues, its pull requests, its repository. The code did not,
  because the repositories were not of the bot. What has to last goes in files of the repository, and the repositories belong to
  a person or an organization.
- **It also broke the checks.** A page linked to an issue of the bot, and the check of the links stopped every pull request.
  And its branches cannot be used again for another pull request, because the hidden one still exists: change their name.
- **Do not create another account while you wait.** It can look like avoiding the suspension.
- **An App was installed in all the repositories of an organization**, also the private ones, without wanting it. Look at the
  list after installing it.
- **A collaborator cannot create a fine-grained token for an organization.** We asked for the token before making the bot a
  member. It could only be created with the account of the person, and the first automatic issue had their name.
- **Git takes the global identity of the machine without saying it.** On a machine where a person had also worked, a new
  repository would have published their email address. We set the identity in each repository before the first commit.
- **A token can be copied broken.** A narrow terminal writes it in two lines, and the line break is saved in the secret. The
  error was not about the permissions, although it seemed so.
- **Without a date in the calendar, everything stops the day that the token expires.**

## Example

queve-nano used `identity: machine-account` and `merge: automatic` until December 2026. Its
[process](https://github.com/queve-ai/queve-nano/blob/1faf4eb36980cd5a28fba7145905171950883bf9/docs/development/process.md) says what the bot does and what
the person decides, and its
[dependencies](https://github.com/queve-ai/queve-nano/blob/1faf4eb36980cd5a28fba7145905171950883bf9/docs/development/dependencies.md#its-token), for what it
uses the token.

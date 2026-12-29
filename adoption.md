# What your project uses: `dev-with-agents.yaml`

A file at the root of your project says which version of the guide it follows, which practices, with which options,
and what it does in another way.

```yaml
version: 0.1.0

practices:
  bot-account:
    token: fine-grained
    merge: automatic
  specifications:
    tool: openspec

different:
  bot-account: The bot can also create releases, because nobody else can in this organization.

not-used:
  maintenance-branch: Only the last version is supported.
```

| Field | What it says |
|---|---|
| `version` | The version that was read when these decisions were taken |
| `practices` | Each practice that is used, by its identifier, with the options that were chosen. Without options, `{}` |
| `different` | What is not done as the guide says, and why |
| `not-used` | What was considered and discarded, and why. So nobody has to think about it again |

The identifiers and the options are at the top of each practice. A practice can need others: they are in `requires`.

## Go to a newer version

1. Read the [changes](CHANGELOG.md) between your version and the new one. Each one names its practice.
2. Look only at the practices that you use, and at the new ones.
3. See what changed in their files with `git diff v0.1.0 v0.2.0 -- practices templates`, in a clone of this repository. The
   other differences with your files are yours.
4. Apply what you want, write the decisions in the file, and change `version`. Not applying something is also a decision: a
   whole practice goes in `not-used`, and a part of one that you use, in `different`. What does not affect you is not written.

An identifier is never used again for something else. If a practice disappears, the changes say what replaces it.

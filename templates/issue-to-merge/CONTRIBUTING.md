# Contributing

## Set up

ADAPT: the tools, and how to start it.

## The process

1. **Issue.** Why, with facts; what changes and what does not; what was discarded; and how to know that it is finished. Somebody
   who has not read any conversation about it has to understand it. A small task needs two sentences: the reason goes first.
2. **Branch**, short, from `main`: `<issue>-<change>`.
3. **Specification**, if the behaviour changes, in `openspec/changes/<change>/`.
4. **Test first.** See it fail, and then write the code and the documentation.
5. **Pull request.** Its title follows [Conventional Commits](https://www.conventionalcommits.org), because it is the message of
   the commit and the line of the notes. Its description has `Closes #N`. If people have to do something to upgrade, it ends
   with `BREAKING CHANGE: what changes and what to do`.
6. **Merge.** By itself, when the checks pass.

| Type | Use it for |
|---|---|
| `feat` | New behaviour |
| `fix` | Correcting behaviour |
| `perf`, `refactor` | Same behaviour, better code |
| `docs`, `test`, `ci`, `build`, `chore`, `revert` | The rest |

`chore`, `ci`, `docs`, `revert` and `test` do not need a specification.

### An example

```bash
gh issue create --title "feat: export the orders" \
  --body "People copy them by hand every month. It is finished when a button downloads them as CSV."   # issue 42
git switch --create 42-export-orders
openspec new change export-orders            # then write the proposal, the scenarios and the tasks
openspec validate --all --strict
# the test that fails, the code, the documentation
openspec archive export-orders --yes        # then write the Purpose of a new capability
openspec validate --all --strict
git add --all && git commit --message "feat: export the orders"
git push --set-upstream origin HEAD
gh pr create --title "feat: export the orders" \
  --body "People copied the orders by hand every month. Now a button downloads them as CSV. Closes #42"
gh pr merge --auto --squash
```

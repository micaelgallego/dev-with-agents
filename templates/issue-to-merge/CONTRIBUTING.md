# Contributing

## Set up

ADAPT: the tools, and how to start it.

## The process

1. **Issue.** It is understood without any previous conversation. If there is a specification, only the reason, in two sentences,
   and a link to it: the details are in the repository, and the discussion in the issue. If not, also what is missing.
2. **Branch**, short, from `main`: `<issue>-<change>`.
3. **Specification**, if the behaviour changes, in `openspec/changes/<change>/`: why, with facts; what changes and what does not;
   what was discarded; and how to know that it is finished. A large change also has a `design.md`.
4. **Test first.** See it fail, and then write the code and the documentation. If there are several steps, one commit for each,
   that passes the tests of what it touches. All of them go in the same pull request, and what is independent, in another one.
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
  --body "People copy them by hand every month."   # issue 42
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

---
id: little-own-code
number: "2.5"
since: 0.1.0
experience: used
options:
  record: [checked, manual]
requires: []
related: [dependency-lanes]
ask:
  - Which existing components could do most of it?
creates: [docs/development/own-code.md, docs/development/own-code.json, scripts/check_own_code.py]
---

# 2.5 As little own code as possible

## The problem

An agent writes code almost for free, so there is always more. But somebody has to maintain it: each line can break with the
next version of something, and each feature is one more to test in every upgrade.

## What to do

Look first for a component that already does it, and configure it. Write code only to join them, and record for each feature:

- **How many lines it costs**, of code and of tests.
- **What would be lost without it.** So the person can decide with numbers.
- **Why no existing component does it**, and **when it can be removed**.

| Feature | Code | Tests | Without it |
|---|---|---|---|
| Alerts | 0 | 40 | You know that something has failed when people complain |
| Batches | 935 | 355 | Each person writes a program that sends their requests, and that goes on after a failure |

## Options

**`record`**: `checked` (recommended), where the CI fails if a file has no reason or a number is old; or `manual`.

## How

1. Before proposing code, search in the documentation of the version that is used, and not from memory. Say in the proposal
   what was found.
2. Keep the list of files of each feature in a JSON file, count the lines with a script, and compare them in the CI with some
   tolerance, such as 20 %.
3. When a component has a new version, look at the column "when it can be removed".

## How to check it

- [ ] Every file of own code is in the record.
- [ ] 👤 The person can say which feature is the most expensive.

## When not to use it

It depends a lot on the project. Less code can also mean fewer features: if what makes the project useful has to be written, write
it. When the code is the product, the record is only for the glue around it.

## What we learned

- **Asking "why our own file?" removed features before they existed.** Several were already in a component.
- **A row that says what you lose is more useful than the number.**
- **The licence is part of the search.** A component had the feature, but only in its commercial edition.

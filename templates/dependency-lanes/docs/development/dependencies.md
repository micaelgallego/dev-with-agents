# New versions of the dependencies

Renovate looks for them each day and opens the pull requests on Mondays, or at any moment if they fix a vulnerability. The label says
who has to do something.

| Lane | What | Who merges it |
|---|---|---|
| `lane: automatic` | Patches, and minor versions of actions and tools | Nobody, if the checks pass |
| `lane: agent` | Minor and major versions of the services | The agent, after reading the notes |
| `lane: maintainer` | Major versions of the databases | The maintainer |

ADAPT: what has to change together, and what no tool detects. A patch of a database merges itself, and stops it for some
seconds in the next upgrade.

It uses the GitHub App of the agent: the variable `APP_CLIENT_ID` and the secret `APP_PRIVATE_KEY`.

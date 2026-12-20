# openseat-git-deploy-test

A test fixture for True Open Seat Hub's deploy-from-Git feature. It holds small
sample apps, one per directory, each with an `openseat.toml`:

| Directory | Content type |
| --- | --- |
| `static-site` | `static` |
| `fastapi-app` | `fastapi` |
| `script-bash` | `script-bash` |

The repository changes on purpose while tests run; do not depend on it.

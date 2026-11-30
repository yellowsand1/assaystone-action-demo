# assaystone-action-demo

A fixture repository for the Assaystone GitHub Action.

- `main` contains a working test suite and a workflow that runs the Action.
- `agent/delete-a-failing-test` is a pull request where an agent deletes a test
  instead of fixing the code. The Action should fail and comment on the PR.

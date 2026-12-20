---
name: noorle-workflows
description: Author, bind, compile, dry-run, publish or debug Noorle workflows. Use for Program drafts, revision conflicts, schedules, schema changes and durable runs waiting on approvals or effects.
---

# Work with a Noorle workflow

Separate editing the draft, publishing an immutable version, activating it for new runs and starting a run. Stop at the stage requested. Confirm the account with `noorle whoami` and resolve the workflow with `noorle workflow list`.

## Edit a draft

For an existing workflow inspect `noorle workflow get "$WORKFLOW"`. Pull into unused paths to keep the source and its metadata together.

```sh
noorle workflow pull "$WORKFLOW" report.yaml --source-file report.py
```

For a new workflow, start with the [Program guide](https://noorle.com/docs/run/workflows/overview) or a Platform draft. The CLI file holds name, description, entrypoint, input_schema, output_schema, metadata and either inline source or a source_file relative to the YAML inside its directory. Keep credentials in bound resources.

- Match declared handles to actual resources. Put review before a sensitive effect using an approved tool call or an await_approval step. A workflow binding authorizes execution. See [workflow approvals](https://noorle.com/docs/run/workflows/human-in-the-loop).
- When authorized to save remotely, use `noorle workflow push report.yaml`. The name can select an existing workflow or create a new one. Keep draft_revision from pull. Push refreshes it in the file. On conflict, pull separately and reconcile edits before retrying.
- Compile and dry-run operate on the saved server draft. Local changes alone do not affect the result.

## Verify the saved revision

```sh
noorle workflow declarations "$WORKFLOW"
noorle workflow resource-options "$WORKFLOW"
noorle workflow bindings "$WORKFLOW"
noorle workflow compile "$WORKFLOW"
```

Compare declarations, available resources and actual bindings. For a missing binding, review the target and use `noorle workflow bindings "$WORKFLOW" -f bindings.yaml` with the management request shape. Recompile after changes.

If compile reports output_schema_changes, inspect the affected handles and downstream consumers. After a human reviews the change, supply the exact reviewed changes and source_hash through `noorle workflow accept-output-schemas "$WORKFLOW" -f reviewed.json`. Recheck the revision and diagnostics.

Use `noorle workflow dry-run "$WORKFLOW" --input sample.yaml` with synthetic input. This simulates effects without starting a run. An uncached MCP connector can still be contacted for tool discovery, refreshing stored OAuth or tool metadata. Skip this step for a strictly offline review.

## Release or diagnose

Compare against the intended baseline with `noorle workflow diff "$WORKFLOW" "$VERSION"`. For an approved release, publish only the reviewed revision with `noorle workflow publish "$WORKFLOW" --draft-revision "$REVISION"`. Activate the returned version explicitly with `noorle workflow activate "$WORKFLOW" --version "$NEW_VERSION"`. Omitting the version can keep the current one. Read back active state and check schedules separately.

For an incident, start with `noorle workflow run list "$WORKFLOW"` and `noorle workflow run get "$WORKFLOW" "$RUN"`. Inspect waits with `noorle workflow run gates "$RUN"` and side effects with `noorle workflow run effects "$WORKFLOW" "$RUN"`. An unknown effect may already have happened. Reconcile with the downstream service before retrying or resolving it.

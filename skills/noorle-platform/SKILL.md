---
name: noorle-platform
description: Design a Noorle Platform integration. Choose among hosted agents, workflows, MCP gateways, model routers and capabilities, including when an existing app should keep control.
---

# Choose the Platform interface

Start with what the caller already owns. Preserve its orchestration if it only needs a model or tools.

| Caller needs | Use | Inspect first |
| --- | --- | --- |
| Model inference with routing across providers | A model router | `noorle router list` |
| Tools inside an existing MCP client | An MCP gateway with selected attachments | `noorle gateway list` |
| A hosted participant that reasons over a conversation and chooses tools | An agent, with AG-UI for an embedded interactive UI or A2A for another agent | `noorle agent list` |
| Repeatable steps, explicit bindings, review points and versioned runs | A workflow | `noorle workflow list` |

For a recurring task, use agent automations for scheduled agent work, check-ins or watchers. Use workflow automation for a scheduled process with defined steps. Check the actual trigger and how any required approval will be delivered.

## Use the installed tools

When available, use noorle-docs to look up current public documentation. Send only public search terms. Use the noorle management server for supported account operations. Inspect the offered tools and confirm the selected account and requested scope before writes. If a tool is missing, check the CLI or management API for the operation. Verify the target account again when switching clients. A customer MCP gateway exposes the tools its owner selected and has its own authentication.

## Choose capabilities

1. Check existing resources with `noorle plugin builtins`, `noorle connector list` and `noorle plugin list`. Prefer an existing connector for a supported external service. Use noorle-plugins when custom code must run as a WASI component.
2. Use knowledge for source material to retrieve and a skill for instructions to follow. Neither grants access to a tool. A capability must be made available to the intended agent, gateway or workflow.
3. For a gateway, inspect `noorle gateway get "$GATEWAY"` and `noorle gateway attachments "$GATEWAY"`. Check client authentication, tool presentation and policy before exposing tools. Gateway attachment writes replace the whole selection of one kind. Verify the resulting tools from the intended client.
4. For agents use noorle-agents. For an action requiring sign-off use noorle-governance. Identify the person who can answer before choosing an unattended trigger.

## Review a workflow draft

Check the profile and account with `noorle whoami`. These commands inspect or test the server-side draft. Use a representative input file without live credentials.

```sh
noorle workflow get "$WORKFLOW"
noorle workflow declarations "$WORKFLOW"
noorle workflow bindings "$WORKFLOW"
noorle workflow compile "$WORKFLOW"
noorle workflow dry-run "$WORKFLOW" --input sample.yaml
```

Resolve missing bindings before publishing. A dry run cannot prove live downstream effects. Pushing writes a draft, publishing creates a version and activation selects the version that runs. When updating, compare with `noorle workflow diff "$WORKFLOW" "$VERSION"` and confirm the intended version after activation.

See [Noorle Platform](https://noorle.com/docs), [gateway behavior](https://noorle.com/docs/run/platform/mcp-gateway) and [workflow approvals](https://noorle.com/docs/run/workflows/human-in-the-loop).

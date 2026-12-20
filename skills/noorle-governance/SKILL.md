---
name: noorle-governance
description: Configure Noorle tool policy, autonomy and human approvals. Diagnose denied actions, pending gates, non_interactive_surface errors and workflow approval requirements.
---

# Trace a decision before changing policy

Identify the account, caller, agent or gateway, specific capability and tool, arguments, execution surface and thread or run ID. Distinguish an unavailable tool or missing credential from an admission decision. A denied call has no pending approval to resolve.

## Inspect effective constraints

```sh
noorle policy get
noorle policy tools
noorle policy get --agent "$AGENT"
noorle policy autonomy "$AGENT"
noorle policy decisions "$AGENT" --limit 20
```

For a user-specific issue inspect `noorle policy user-autonomy "$AGENT" "$USER_ID"`. For other targets use `noorle policy get --gateway "$GATEWAY"` or `noorle policy get --workflow "$WORKFLOW"`. Decisions are autonomy history. Correlate with the thread trace or workflow run for the actual outcome.

- Check account and user restrictions first. An authority denial cannot be fixed by increasing agent autonomy.
- Determine the tool's actual tier. Plugin tools are Act, even for lookups. Connectors have per-tool tiers. Built-in HTTP Client is Act even for GET.
- Normally Read passes, Supervised checks grants for Act and Privileged calls and otherwise asks, Read only denies those calls, and Full allows them. Other restrictions still apply.
- Reviewed tools marked for consequences such as sending externally or moving money always ask in interactive agent use, even at Full. This can also override an agent's own Read only setting. Inherited Read only and gateway Read only ceilings remain hard limits. For a draft-only agent, withhold the send capability.
- For mandatory review of a particular agent tool, check **Agents → Autonomy → Always ask** for the exact capability and tool. Verify with a harmless fixture. Standing approvals are argument-scoped.

## Locate the decision point

| Surface | Expected behavior when review is needed |
| --- | --- |
| Playground, AG-UI, A2A | Chat approval, interrupt or InputRequired respectively. Resume the same interaction after a decision. |
| Slack, Telegram, SMS, email | A would-be pause becomes non_interactive_surface. Use an interactive review path or a workflow gate. |
| MCP gateway | A qualifying client receives input_required. Check [gateway eligibility](https://noorle.com/docs/run/platform/mcp-gateway#when-a-gateway-asks) before promising a prompt. Other clients are denied. |
| Workflow | Binding authorizes execution. Consequence marks alone do not stop a bound call or agent step. Use an approved tool call or an explicit await_approval step before the effect. |

For example, to review a payment in a workflow, show the recipient and amount at the gate. Ensure only the approved branch reaches the payment call, and verify denial and timeout paths cannot pay. See [approvals and signals](https://noorle.com/docs/run/workflows/human-in-the-loop).

## Resolve or change only what was requested

Find a pending gate with `noorle approval list --thread "$THREAD"` or `noorle approval list --run "$RUN"`. Verify the exact action, affected resource, caller, offered scopes and authorized decision maker. Leave the decision to the reviewer unless explicitly authorized to resolve that specific gate. For a one-time decision use `noorle approval approve "$GATE" --scope once` or `noorle approval deny "$GATE" --reason "$REASON"`. A host grant can confer the access displayed even with once. Recheck the original run before retrying any side effect.

For policy edits, export the selected scope with `noorle policy get --agent "$AGENT" -o yaml`. Preserve the original privately, review the complete replacement and recheck for drift. Apply an authorized change with `noorle policy apply --agent "$AGENT" -f reviewed.yaml`. Omitting the selector targets the account root. Machine credentials have a separate command. Read back and test allowed and denied cases on the actual surface. See [autonomy and approvals](https://noorle.com/docs/run/platform/autonomy-and-approvals).

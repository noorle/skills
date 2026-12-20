---
name: noorle-agents
description: Create, configure or debug hosted Noorle agents, including blueprints, instructions, model routers, attached tools, knowledge, skills, automations and thread traces.
---

# Build a hosted agent

Define a representative input, expected output and actions that must stay under human control. For example, a support drafter can read a ticket and suggest a reply without having a send tool. Specify the test before granting capabilities.

## Create or reuse

Confirm the account with `noorle whoami` and check `noorle agent list` for an existing agent. Use IDs when names collide. Choose one creation path when creation is requested.

- For explicit settings use a management request body with `noorle agent create -f agent.yaml` or a small inline request such as `noorle agent create --set name=TicketDrafter --set description='Drafts ticket replies' --set system_prompt='Draft a reply from the supplied ticket. Flag missing facts for review.'`
- For a build blueprint use `noorle agent build lint -f blueprint.yaml` first. Resolve diagnostics, then use `noorle agent build create -f blueprint.yaml` and follow `noorle agent build get "$BUILD"` with the returned build ID. A build ID and an agent ID identify different resources.

For an existing agent, read `noorle agent get "$AGENT"`. Use `noorle agent update "$AGENT" -f changes.yaml` for general settings and `noorle agent set "$AGENT" instructions -f instructions.yaml` for a system_prompt change. Preserve existing instructions outside the requested change.

## Connect only the resources the task needs

```sh
noorle agent router "$AGENT"
noorle agent attachments "$AGENT" --options -o json
noorle agent skills "$AGENT"
noorle agent workflow list "$AGENT"
noorle agent automation list "$AGENT"
```

- Distinguish available options from current attachments. For a plugin change, build a file containing the complete desired list of plugin IDs under `ids`. Recheck for concurrent edits before `noorle agent attach "$AGENT" plugins -f selection.json`. Omitted plugin IDs detach. Read attachments again and compare the set.
- Give an agent an existing procedure with `noorle skill bind "$SKILL" --agent "$AGENT"`. Check [hosted skills](https://noorle.com/docs/run/agents/skills) for binding and import behavior. Use knowledge bases for material the agent should retrieve.
- To expose one existing workflow, use `noorle agent workflow attach "$AGENT" "$WORKFLOW"`. Check the workflow's own bindings and approvals.
- Inspect autonomy with `noorle policy autonomy "$AGENT"`. Use the noorle-governance skill for action policies. Instructions alone cannot enforce a restriction.

## Verify on the intended surface

Check active state, selected router and tool availability. Activate with `noorle agent activate "$AGENT"` only if the intended rollout calls for it. Test with a synthetic ticket in Playground or the target client. Include a missing-information case and verify that no outbound action occurred for a draft-only request.

Find the conversation with `noorle agent thread list "$AGENT"`. Inspect `noorle agent thread debug "$AGENT" "$THREAD"` for model attempts, tool calls and decisions. Redact sensitive input in reports. The thread CLI inspects conversations. Use the actual client for a new turn. Check channel and automation behavior separately before enabling unattended work.

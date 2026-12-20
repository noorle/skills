---
name: noorle-mcp-gateways
description: Configure a Noorle MCP gateway for customer tools, workflows, authentication and approvals. Diagnose missing tools, client sessions or denied calls on a gateway you manage.
---

# Expose tools through a Noorle gateway

Use a gateway when an existing MCP client needs selected capabilities. The client owns the conversation and model loop. For managing Platform resources use the separate Noorle management server. For documentation use noorle-docs.

## Inspect the target

```sh
noorle whoami
noorle gateway list
noorle gateway get "$GATEWAY"
noorle gateway attachments "$GATEWAY" -o json
noorle gateway workflow list "$GATEWAY"
noorle gateway autonomy "$GATEWAY"
```

For a requested new gateway, an example is `noorle gateway create --set name=Inventory --set description='Warehouse lookups'`. Check the resulting access mode and active state before adding tools. Copy its assigned endpoint from General in Platform. Each gateway has its own origin and uses Streamable HTTP. Do not substitute the management endpoint or append an assumed /sse path.

## Limit access and select tools

- Choose Public only for intentionally anonymous access. Private requires a credential. Private with dynamic registration lets compatible clients register themselves. Review the current settings before changing them with `noorle gateway auth "$GATEWAY" -f auth.yaml`.
- Use a bearer token issued for this gateway or an API key from its account with Read access to it. A management OAuth token has a different audience. Keep tokens in the client's credential store.
- For plugins, construct selection.json with an ids array containing the complete desired selection. Re-read attachments, compare retained and removed IDs, then use `noorle gateway attach "$GATEWAY" plugins -f selection.json` for an authorized change. Omitting an existing ID detaches it. Verify the resulting set.
- For one workflow use `noorle gateway workflow attach "$GATEWAY" "$WORKFLOW"`. Check the workflow's active version, input schema and bindings before exposure. The workflow set command replaces the collection.
- Check policy with `noorle policy get --gateway "$GATEWAY"`. Activate with `noorle gateway activate "$GATEWAY"` only when rollout is intended.

## Diagnose from the intended client

1. Verify authentication at this gateway's origin, then request tools/list as the intended caller. Use returned names. Under Adaptive presentation the client may need discovery tools to find a capability. Inspect the gateway's presentation before changing it. Refresh the list after changes.
2. Compare visible tools with attachments and user permissions. Inspect `noorle gateway session list "$GATEWAY"` when troubleshooting a session. Exercise a harmless lookup with synthetic input and verify unintended tools remain inaccessible.
3. A non_interactive_surface denial leaves no queued approval. Check the negotiated protocol, signed-in account membership, client elicitation mode and the gateway's Who approves setting. API keys and anonymous callers cannot answer a prompt. Check [gateway approval requirements](https://noorle.com/docs/run/platform/mcp-gateway#when-a-gateway-asks) for current client eligibility before changing policy.

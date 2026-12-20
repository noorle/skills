---
name: noorle-routers
description: Choose, configure and troubleshoot Noorle model routers, Smart or Custom routing, fallback chains, model limits, version changes and agent assignments.
---

# Manage model selection

A router is a versioned policy shared by agents and available through an OpenAI-compatible address. Determine whether the request affects one agent, a shared router or a direct caller. New agents use the account's Default router. Editing Default can affect many agents.

## Inspect before changing

```sh
noorle whoami
noorle models -o json
noorle router list
noorle router get "$ROUTER" -o yaml
noorle router agents "$ROUTER" --all
noorle router versions "$ROUTER"
```

Check direct API consumers separately from the agent list. Use model IDs and supported settings from the account catalog. For one agent, inspect `noorle agent router "$AGENT"` and consider a dedicated router if other users must retain their current policy.

## Choose a strategy

- **Smart** lets Platform select from the catalog. Use an explicit tier for a cost or capability ceiling. Auto permits movement between tiers. A model-style preference alone does not guarantee a closed set of fallback models.
- **Custom** names the main model, an optional distinct budget model for simpler calls and up to three ordered fallbacks. Use each model once. Only named models can be selected. Retries on another route to the same model can still occur.
- For a strict single-model requirement choose Custom and omit both the budget model and fallbacks. Check token bounds, temperature, reasoning and verbosity support against the selected models. Preserve unrelated limits and payer settings.

## Apply a reviewed policy

Save the output of `noorle router get "$ROUTER" -o yaml` to a fresh private file called router.yaml. Review changes to the full policy, retaining latest_version. Use `noorle router apply -f router.yaml` only after checking account and name. Apply resolves by name and can create a router if the name changes. A stale version should prompt a fresh export and comparison.

For an explicit create use `noorle router create -f new-router.yaml` with a create request. For a targeted change use `noorle router update "$ROUTER" -f changes.yaml`. Inspect the [router API](https://noorle.com/docs/reference/rest/routers) for request fields. Each save makes a new immutable version. To switch just one agent, use `noorle agent router "$AGENT" --set router_id="$ROUTER_ID"` with the actual router ID, then read it back.

## Verify the result

Inspect `noorle router version "$ROUTER" "$VERSION"`. A run takes the latest version at start and keeps it for that run. Test in a new run and compare its recorded router, version and model with the expected policy. Direct calls record usage instead of an agent thread. If reverting, review a previous policy against the current version and save it as a new version. See [routing and resilience](https://noorle.com/docs/run/platform/routers).

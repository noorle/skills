---
name: noorle-plugins
description: Build, validate, package, deploy or debug Noorle WASI plugins. Use for WIT exports, noorle.yaml permissions, .npack archives and custom tools for agents or MCP gateways.
---

# Build a Noorle plugin

Check for an existing connector or built-in capability before writing a new integration. For custom logic, implement a WASI Preview 2 component. Work from the existing project's WIT, build settings and language conventions when present.

## Scaffold and define the tool

For a new project, inspect `noorle plugin list-templates`. Example for Rust in an unused directory:

```sh
noorle plugin init inventory --template rust
cd inventory
noorle plugin prepare --check
```

Review missing dependencies before installing them. In the Rust template, edit the world in `wit/world.wit` and match it in `src/lib.rs`. Give each export a narrowly defined operation, typed arguments, a meaningful result and documentation explaining when to call it. Keep lookup and mutation separate. Handle upstream timeouts, non-success status and malformed data without returning credentials or raw sensitive payloads.

## Scope access

Retain generated build settings in `noorle.yaml`. Grant just the hosts and environment keys the operation needs. For example, merge this fragment with the existing permissions and substitute the real host.

```yaml
permissions:
  network:
    allow:
      - host: inventory.example.com
  environment:
    allow:
      - key: INVENTORY_API_KEY
```

A declared environment key still needs a configured value. Use a managed secret and the deployed version's configuration. Keep secret values out of source, archives and logs. See the [configuration reference](https://noorle.com/docs/build/plugins/configuration).

## Build and release

1. From the plugin root, run `noorle plugin validate`, the project's tests, then `noorle plugin build`. Validation checks configuration. Build compiles and packs into dist/. Inspect the expected archive with `tar -tzf dist/inventory.npack` for the component, WIT and configuration. Use `noorle plugin pack` for an already built component.
2. Stop at the archive for local build requests. For an authorized deployment verify `noorle whoami` and check existing versions. Upload the tested artifact with `noorle plugin deploy dist/inventory.npack`. A successful upload makes the version active. The alternative `noorle plugin publish` rebuilds and deploys.
3. Verify `noorle plugin status inventory` and `noorle plugin versions inventory`. Inspect attachment selections before changing them. Both agent and gateway attachment writes replace the entire selection of that kind.
4. Check the assigned tool name in the capability or the gateway's `tools/list`. Test a benign lookup and a known missing ID. Compare `noorle plugin logs inventory --limit 10` against expected calls. For a regression, identify the prior good version before an authorized `noorle plugin rollback inventory "$VERSION"`.

See the [plugin quickstart](https://noorle.com/docs/build/plugins/quickstart) and [language examples](https://github.com/noorle/plugin-examples).

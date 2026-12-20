---
name: noorle-cli
description: Install, authenticate or troubleshoot the noorle CLI, select a profile and account, script resource operations or call the Platform management API.
---

# Work with the Noorle CLI

Check the installed version and subcommand help. Follow the [installation guide](https://noorle.com/docs/reference/cli/installation) if missing. Distinguish a missing local command from a server permission error.

```sh
noorle --version
noorle auth status
noorle whoami
```

## Target the right account

- A profile holds a server, sign-in and account settings. Use `noorle login --profile staging` for an interactive sign-in when requested. A profile's name alone does not select a different server.
- Inspect the intended identity with `noorle --profile "$PROFILE" whoami`. Pin the same profile and account on subsequent commands, especially writes. Example for scripts `noorle --profile "$PROFILE" --account "$ACCOUNT" -o json agent list`.
- Check environment overrides such as NOORLE_PROFILE, NOORLE_SERVER and NOORLE_ACCOUNT. In CI use the secret store for NOORLE_API_KEY. Avoid dumping the environment or printing tokens.
- Use JSON or YAML on stdout for automation. Keep diagnostics on stderr. Check for pagination and use --all only on commands that offer it. Prefer IDs for ambiguous names. Threads, runs and approval gates use IDs.

## Make a targeted change

1. Read the resource and the exact subcommand's help. For example, compare `noorle agent get "$AGENT" -o yaml` with `noorle agent update --help`.
2. Where supported, pass YAML or JSON with -f, or stdin with `-f -`. Repeated --set values override file fields. Values that parse as JSON retain their types. Quote a numeric-looking string as JSON if it must stay a string.
3. Named commands validate request bodies. Agent updates merge changes, while attachment lists and policy application replace their target. Preserve existing entries and review the diff before a replacement.
4. After an authorized write, read back the affected fields. If a response is lost, check current state before repeating a create, publish or other operation with side effects.

For an endpoint without a dedicated command, consult the [management API index](https://noorle.com/docs/llms.txt). For example, `noorle api GET '/v1/accounts/{account}/agents' --paginate` expands the selected account. Raw API writes send exactly the fields supplied. Check the endpoint's replacement semantics and schema first.

## Local skills and hosted skills

Installing a skill in a coding assistant is local to that assistant. `noorle skill push ./skills/triage` creates or updates a hosted skill by its frontmatter name. Inspect an existing skill with `noorle skill content triage` before overwriting it. Binding to an agent is a separate operation.

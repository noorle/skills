# Noorle Skills

Give your coding assistant instructions for choosing a Noorle product, building a hosted agent, turning an API into a tool and diagnosing approval decisions. Each skill is a standalone [Agent Skills](https://agentskills.io/) folder. Install all six or choose the ones you need.

## Install

Install the native plugin for Codex or Claude Code to get all six skills and both remote MCP servers. Choose the skills-only option if you want instructions without remote connections. The Noorle CLI is a separate install.

### Codex

```sh
codex plugin marketplace add noorle/skills
codex plugin add noorle@noorle
```

Start a new session. Run `codex mcp list` to check for `noorle` and `noorle-docs`. To connect a Platform account, run `codex mcp login noorle` and complete the browser sign-in.

### Claude Code

```text
/plugin marketplace add noorle/skills
/plugin install noorle@noorle
```

Run `/reload-plugins` or restart Claude Code. Open `/mcp` and select the management server to authenticate. Claude Code may display the servers as `plugin:noorle:noorle` and `plugin:noorle:noorle-docs`.

### Skills only

```sh
npx skills add noorle/skills
```

Or use a GitHub CLI version with skill support. For example, install just the discovery skill in the current Codex project.

```sh
gh skill install noorle/skills noorle --agent codex --scope project
```

You can also copy any folder under [skills](skills/) into your client's skills directory.

## MCP servers

Both plugins load the same [.mcp.json](.mcp.json). Each server uses Streamable HTTP.

| Server | Endpoint | Purpose | Access |
| --- | --- | --- | --- |
| `noorle` | `https://mcp.noorle.com/mcp` | Manage Platform resources in the account selected during sign-in. | OAuth. Review the account and requested permissions before granting access. |
| `noorle-docs` | `https://noorle.com/docs/mcp` | Search current documentation and read reference pages. | Public. Keep credentials and private account data out of queries. |

**Check the connection.** Ask “Use Noorle Docs to find the command that builds a plugin and link the source.” Then, after signing in, try “Use Noorle management MCP to list my agents without changing anything.” The first request works independently of Platform sign-in.

If management shows an authentication error, reconnect the server in your client. A missing endpoint (HTTP 404) means the route is unavailable. Check service availability before retrying. A CLI sign-in does not authenticate the plugin. These servers are separate from the MCP gateways you create for your own tools.

See [Noorle’s privacy policy](https://noorle.com/privacy/).

## Try a request

| Skill | Example |
| --- | --- |
| [noorle](skills/noorle/SKILL.md) | Should our support team use Works, build on Platform or work with Studio? |
| [noorle-platform](skills/noorle-platform/SKILL.md) | Our app already runs an agent. How can it call Noorle tools over MCP? |
| [noorle-cli](skills/noorle-cli/SKILL.md) | Show me how to list agents as JSON in a specific account without switching profiles. |
| [noorle-agents](skills/noorle-agents/SKILL.md) | Help me add a plugin to an agent while preserving its current tools. |
| [noorle-plugins](skills/noorle-plugins/SKILL.md) | Build a Rust inventory lookup plugin and stop at a local .npack archive. |
| [noorle-governance](skills/noorle-governance/SKILL.md) | Why does this tool ask for approval in Playground but fail in Slack? |

Clients can select skills from their descriptions. You can also request one by name. For Platform operations, follow the [CLI installation guide](https://noorle.com/docs/reference/cli/installation) and verify the target account. Examples use shell variables such as `$AGENT` for resource names or IDs. Replace sample values and filenames with your own.

## Maintaining the skills

The initial command examples target Noorle CLI 1.0.1. Check the installed version's help and [Platform documentation](https://noorle.com/docs/llms.txt) when behavior changes.

Run `python3 scripts/check.py` for metadata, catalog, MCP configuration and README checks. Add `--cli` with the CLI installed to check command paths, flags and positional argument counts using help only. This does not validate API payloads, authorize actions or exercise live resources.

## License

[Apache License 2.0](LICENSE)

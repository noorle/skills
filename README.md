# Noorle Skills

[![Validate skills](https://github.com/noorle/skills/actions/workflows/validate.yml/badge.svg)](https://github.com/noorle/skills/actions/workflows/validate.yml)

Nine [Agent Skills](https://agentskills.io/) help coding assistants choose a Noorle product and build on Noorle Platform. Start with a request like “Check my workflow draft for changes that could break the nightly run. Stop before publishing.”

## Choose an integration

| What you want to do | Use |
| --- | --- |
| Teach a coding assistant Noorle conventions | [Install these skills](#install) |
| Look up current public examples and API references | [Docs MCP](#mcp-servers) |
| Manage account resources from an assistant | [Management MCP](#mcp-servers) |
| Build and package plugins or script deployments in CI | [Noorle CLI](https://noorle.com/docs/reference/cli/installation) |
| Manage Platform resources from your application | [Management API](https://noorle.com/docs/reference/management-api/overview) |
| Make your own tools available to MCP clients | [MCP gateways](https://noorle.com/docs/run/platform/mcp-gateway) |
| Give a deployed agent a reusable procedure | [Hosted skills](https://noorle.com/docs/run/agents/skills) |

## Install

Choose a native plugin for bundled MCP connections or install just the skill folders. The CLI is a separate install. Avoid installing the same skills twice in one client.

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

### VS Code with GitHub Copilot

In a version with [agent plugins](https://code.visualstudio.com/docs/agent-customization/agent-plugins) enabled, run **Chat: Install Plugin from Source** in the Command Palette and enter `https://github.com/noorle/skills`. Review the plugin and check for both servers in the MCP server list. If plugin installation is unavailable, use the skills-only option below.

### Cursor

The [Cursor plugin manifest](.cursor-plugin/plugin.json) bundles all nine skills and both MCP connections. To install the skills alone, use the command below. The GitHub CLI copies skill folders without registering MCP servers.

```sh
gh skill install noorle/skills --all --agent cursor --scope project
```

### OpenCode, Pi and other skills clients

For GitHub Copilot or OpenCode, replace `cursor` in the command above with `github-copilot` or `opencode`. For Pi, use `gh skill install noorle/skills --all --agent pi --scope user` for user-wide discovery. Open a trusted project and reload your client after installing. You can also use the interactive installer.

```sh
npx skills add noorle/skills
```

Or use a GitHub CLI version with skill support. For example, install just the discovery skill in the current Codex project.

```sh
gh skill install noorle/skills noorle --agent codex --scope project
```

### Manual installation

Copy each desired folder under [skills](skills/) into the directory below, keeping its name and SKILL.md together. These methods install instructions only.

| Client | Directory | Scope |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | Project |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | Project |
| [VS Code / Copilot](https://code.visualstudio.com/docs/agent-customization/agent-skills) | `.agents/skills/` | Project |
| [Cursor](https://cursor.com/docs/context/skills) | `.agents/skills/` | Project |
| [OpenCode](https://opencode.ai/docs/skills/) | `.agents/skills/` | Project |
| [Pi](https://github.com/earendil-works/pi) | `~/.pi/agent/skills/` | User |

For example, the discovery skill in a Codex project lives at `.agents/skills/noorle/SKILL.md`.

**Compatibility checks for 0.3.0** cover native installation in Codex and Claude Code, skill discovery in OpenCode and Pi, and GitHub CLI project installation for Cursor and Copilot. The VS Code plugin and Cursor editor instructions have not been tested in the editors.

## MCP servers

The Codex, Claude Code and [Cursor](.cursor-plugin/plugin.json) manifests all point to the same [.mcp.json](.mcp.json). Each server uses Streamable HTTP.

| Server | Endpoint | Purpose | Access |
| --- | --- | --- | --- |
| `noorle` | `https://mcp.noorle.com/mcp` | Create, update and delete agents and skills, edit workflow drafts, cancel workflow runs, and inspect activity and usage in the account selected during sign-in. | OAuth. Review the account and requested permissions before granting access. |
| `noorle-docs` | `https://noorle.com/docs/mcp` | Search current documentation and read reference pages. | Public. Keep credentials and private account data out of queries. |

**Check the connection.** Ask “Use Noorle Docs to find the command that builds a plugin and link the source.” Then, after signing in, try “Use Noorle management MCP to list my agents without changing anything.” The first request works independently of Platform sign-in.

If management shows an authentication error, reconnect the server in your client. A missing endpoint (HTTP 404) means the route is unavailable. Check service availability before retrying. A CLI sign-in does not authenticate the plugin. These servers are separate from the MCP gateways you create for your own tools.

See [Noorle’s privacy policy](https://noorle.com/privacy/).

## Skill catalog

Clients use each skill's name and description to decide when to load its instructions. Ask in ordinary language or request a skill by name. Start with `noorle` when the product is unclear.

| Skill | Useful for | Example request |
| --- | --- | --- |
| [noorle](skills/noorle/SKILL.md) | Product discovery | Should our team use Works, build on Platform or work with Studio? |
| [noorle-platform](skills/noorle-platform/SKILL.md) | Architecture | Our app has an agent loop. Which parts can we keep? |
| [noorle-cli](skills/noorle-cli/SKILL.md) | Profiles and scripting | List agents as JSON without switching profiles. |
| [noorle-agents](skills/noorle-agents/SKILL.md) | Hosted agents and attachments | Add a plugin while preserving current tools. |
| [noorle-plugins](skills/noorle-plugins/SKILL.md) | WASI development | Package a Rust inventory lookup locally. |
| [noorle-workflows](skills/noorle-workflows/SKILL.md) | Drafts, bindings and durable runs | Why is my published workflow still running the old version? |
| [noorle-mcp-gateways](skills/noorle-mcp-gateways/SKILL.md) | Client access and tool visibility | Why can’t my MCP client see the attached tool? |
| [noorle-routers](skills/noorle-routers/SKILL.md) | Model selection and fallback policies | Limit one agent to a single model without changing the team default. |
| [noorle-governance](skills/noorle-governance/SKILL.md) | Policy and approvals | Why does this call ask in Playground but fail in Slack? |

Check the target account before a Platform operation. Examples use shell variables such as `$AGENT` for resource names or IDs. Replace sample values and filenames with your own.

## Maintaining the skills

[GitHub Actions](.github/workflows/validate.yml) checks plugin manifests, catalogs, image assets, MCP configuration, skill metadata and README links on pull requests, pushes to main and version tags. You can also [run the workflow manually](https://github.com/noorle/skills/actions/workflows/validate.yml).

The workflow uses Noorle CLI 1.0.1 help to check command paths, flags and positional argument counts. It never executes the examples or calls a Platform account. Check the installed version’s help and [Platform documentation](https://noorle.com/docs/llms.txt) for API payloads and current behavior.

## License

[Apache License 2.0](LICENSE)

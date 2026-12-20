# Noorle Skills

Give your coding assistant instructions for choosing a Noorle product, building a hosted agent, turning an API into a tool and diagnosing approval decisions. Each skill is a standalone [Agent Skills](https://agentskills.io/) folder. Install all six or choose the ones you need.

## Install

Pick one method. The plugins bundle instructions only. They do not install the Noorle CLI, sign in, register an MCP server or change your Platform account.

### Codex

```sh
codex plugin marketplace add noorle/skills
codex plugin add noorle@noorle
```

Start a new Codex session after installation.

### Claude Code

```text
/plugin marketplace add noorle/skills
/plugin install noorle@noorle
```

### Other Agent Skills clients

```sh
npx skills add noorle/skills
```

Or use a GitHub CLI version with skill support. For example, install just the discovery skill in the current Codex project.

```sh
gh skill install noorle/skills noorle --agent codex --scope project
```

You can also copy any folder under [skills](skills/) into your client's skills directory.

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

Run `python3 scripts/check.py` for metadata, catalog and README checks. Add `--cli` with the CLI installed to check command paths, flags and positional argument counts using help only. This does not validate API payloads, authorize actions or exercise live resources.

## License

[Apache License 2.0](LICENSE)

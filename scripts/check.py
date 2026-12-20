"""Validate the repository and optionally compare examples with local CLI help."""
import argparse
import json
import re
import shlex
import subprocess
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise SystemExit(message)


@lru_cache(None)
def help_for(path):
    # Only invoke help. Never run examples from a pull request.
    return subprocess.check_output(["noorle", "help", *path], text=True)


def check_command(command):
    words = iter(shlex.split(command)[1:])
    path = ()
    positionals = 0
    for word in words:
        page = help_for(path)
        usage = re.search(r"^Usage: (.+)$", page, re.M).group(1)
        if word.startswith("-"):
            flag = re.search(r"^ +(?:-\w, )?" + re.escape(word) + r"(?=,| |$).*", page, re.M)
            require(flag, f"Unknown flag {word} in {command}")
            if word == "--help":
                return
            if re.search(r" <[A-Z_=]+>", flag.group()):
                require(next(words, None) is not None, f"Missing option value in {command}")
        elif "<COMMAND>" in usage:
            path += (word,)
            help_for(path)
        else:
            positionals += 1
    usage = re.search(r"^Usage: (.+)$", help_for(path), re.M).group(1)
    if "<COMMAND>" not in usage and "..." not in usage:
        minimum = len(re.findall(r"<[^>]+>", usage))
        maximum = minimum + len(re.findall(r"\[(?!OPTIONS\])[^]]+\]", usage))
        require(minimum <= positionals <= maximum, f"{command}\n{usage}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", action="store_true", help="Check command paths, flags and arity")
    args = parser.parse_args()
    plugins = []
    for folder, market in [
        (".claude-plugin", ".claude-plugin"),
        (".codex-plugin", ".agents/plugins"),
        (".cursor-plugin", None),
    ]:
        plugin = json.loads((ROOT / folder / "plugin.json").read_text())
        if market:
            catalog = json.loads((ROOT / market / "marketplace.json").read_text())
            require(catalog["name"] == plugin["name"] == catalog["plugins"][0]["name"], folder)
        if folder == ".cursor-plugin":
            require((ROOT / plugin["logo"]).is_file(), "Missing Cursor logo")
        if folder in (".codex-plugin", ".cursor-plugin"):
            require(plugin.get("skills") == "./skills/", f"{folder} must load ./skills/")
        require(plugin.get("homepage") == "https://noorle.com/platform/", f"Check homepage in {folder}")
        require(plugin.get("mcpServers") == "./.mcp.json", f"{folder} must load .mcp.json")
        plugins.append((plugin["name"], plugin["version"]))
    require(len(set(plugins)) == 1, "Plugin names or versions differ")
    readme = (ROOT / "README.md").read_text()
    endpoints = {
        "noorle": "https://mcp.noorle.com/mcp",
        "noorle-docs": "https://noorle.com/docs/mcp",
    }
    config = json.loads((ROOT / ".mcp.json").read_text())
    expected = {name: {"type": "http", "url": url} for name, url in endpoints.items()}
    require(config == {"mcpServers": expected}, "Unexpected MCP transport, endpoint or settings")
    for name, url in endpoints.items():
        require(f"`{name}` | `{url}`" in readme, f"Check README endpoint for {name}")
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    require(skills, "Missing skills")
    catalog_names = re.findall(r"\]\(skills/([a-z0-9-]+)/SKILL\.md\)", readme)
    require(sorted(catalog_names) == [p.name for p in skills], "README catalog and skill folders differ")
    commands = set()
    for folder in skills:
        file = folder / "SKILL.md"
        content = file.read_text()
        header = re.match(r"^---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n(.+)", content, re.S)
        require(header and header[1] == folder.name, f"Check frontmatter of {file}")
        require(10 <= len(header[2]) <= 200 and len(header[3].encode()) <= 32768, file)
        require(str(file.relative_to(ROOT)) in readme, f"Missing README entry for {folder}")
        commands.update(re.findall(r"(?:^|`)(noorle [^`\n]+)", content, re.M))
    print(f"Checked {len(skills)} skills, {len(plugins)} plugin manifests, both catalogs and MCP endpoints")
    if args.cli:
        for command in sorted(commands):
            check_command(command)
        print(f"Checked {len(commands)} unique examples against local CLI help")


if __name__ == "__main__":
    main()

"""Every file that names the project must agree before a release."""

from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).parent.parent
PROJECT = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]
SERVER = json.loads((ROOT / "server.json").read_text())
PLUGIN = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
MARKETPLACE = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())


def test_names_match() -> None:
    name = PROJECT["name"]
    assert name == "zenodo-cli-mcp"
    assert SERVER["name"] == f"io.github.maehr/{name}"
    assert SERVER["packages"][0]["identifier"] == name
    assert PLUGIN["name"] == name
    assert MARKETPLACE["plugins"][0]["name"] == name


def test_versions_match() -> None:
    citation = re.search(r"^version: (\S+)$", (ROOT / "CITATION.cff").read_text(), re.MULTILINE)
    assert citation is not None
    assert {
        SERVER["version"],
        SERVER["packages"][0]["version"],
        PLUGIN["version"],
        citation[1],
    } == {PROJECT["version"]}


def test_entry_points() -> None:
    # A registry client runs `uvx zenodo-cli-mcp`, so that name must be the server.
    assert PROJECT["scripts"] == {
        "zenodo": "zenodo_cli_mcp.cli:app",
        "zenodo-mcp": "zenodo_cli_mcp.mcp:main",
        "zenodo-cli-mcp": "zenodo_cli_mcp.mcp:main",
    }


def test_plugin_starts_the_mcp_server() -> None:
    config = json.loads((ROOT / ".mcp.json").read_text())
    assert config["mcpServers"]["zenodo"]["args"][-1] == "zenodo-mcp"


def test_readme_has_the_registry_ownership_marker() -> None:
    # The MCP Registry looks for this string in the README on PyPI.
    assert f"<!-- mcp-name: {SERVER['name']} -->" in (ROOT / "README.md").read_text()

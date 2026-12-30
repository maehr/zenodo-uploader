#!/usr/bin/env bash
# Install a pinned mcp-publisher into the current directory.
# To upgrade, change both values. The digest is on the GitHub release page.
set -euo pipefail

version="v1.8.62"
sha256="5cde7ce9e8a4e5e0829d654ad51a93daf745346d359f3f14631ff8a6611e1420"
archive="mcp-publisher_linux_amd64.tar.gz"

curl -fsSL --retry 3 -o "/tmp/${archive}" \
  "https://github.com/modelcontextprotocol/registry/releases/download/${version}/${archive}"
echo "${sha256}  /tmp/${archive}" | sha256sum -c -
tar -xzf "/tmp/${archive}" mcp-publisher

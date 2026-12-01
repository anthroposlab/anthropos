#!/usr/bin/env bash
# Copy the ANTHROPOS skill into an agent's skills folder.
#   ./scripts/install.sh                 -> ~/.claude/skills/anthropos   (Claude Code)
#   ./scripts/install.sh claude          -> ~/.claude/skills/anthropos
#   ./scripts/install.sh hermes          -> ~/.hermes/skills/anthropos
#   ./scripts/install.sh /path/to/skills -> /path/to/skills/anthropos    (any client that reads SKILL.md folders)
# Installing the skill does not register the MCP server; see skills/anthropos/references/connection-and-recovery.md.
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
case "${1:-claude}" in
  claude) dest="$HOME/.claude/skills" ;;
  hermes) dest="$HOME/.hermes/skills" ;;
  *) dest="$1" ;;
esac
mkdir -p "$dest"
rm -rf "$dest/anthropos"
cp -R "$here/skills/anthropos" "$dest/anthropos"
echo "Installed to $dest/anthropos"
echo "Next: register the MCP server once, for example:  claude mcp add anthropos -- npx -y anthropos-mcp"

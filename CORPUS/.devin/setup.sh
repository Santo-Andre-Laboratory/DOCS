#!/usr/bin/env bash
# Santo André Laboratory — Devin environment bootstrap
# Source: CORPUS/.devcontainer/devcontainer.json + AGENTS.md + docs/devin/
# Status: operational setup script, not semantic authority.

set -euo pipefail

echo "=== Santo André Laboratory — Devin Setup ==="

# --- System tools ---
sudo apt-get update -qq
sudo apt-get install -y -qq jq ripgrep curl git python3 python3-pip python3-venv 2>/dev/null || true

# --- Rust (Lab core language) ---
if ! command -v rustc &>/dev/null; then
  curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
  # shellcheck source=/dev/null
  source "$HOME/.cargo/env"
fi
echo "Rust: $(rustc --version 2>/dev/null || echo 'not installed')"

# --- Node.js (Places/App Park/passport surfaces) ---
if ! command -v node &>/dev/null; then
  curl -fsSL https://deb.nodesource.com/setup_lts.x | sudo -E bash - 2>/dev/null || true
  sudo apt-get install -y -qq nodejs 2>/dev/null || true
fi
echo "Node: $(node --version 2>/dev/null || echo 'not installed')"

# --- Python 3.12+ (audit, scripts, notebooks, canon validator) ---
echo "Python: $(python3 --version 2>/dev/null || echo 'not installed')"

# --- Verify repo state (AGENTS.md first rule) ---
echo ""
echo "=== Repo state ==="
git status --short 2>/dev/null || echo "Not a git repo"
echo ""
echo "=== Key files present ==="
for f in AGENTS.md README.md ECOSYSTEM.md LAB_PACK.md \
         .agents/skills/lab-read-first/SKILL.md \
         devin/blueprints/santo-andre-lab.blueprint.yaml \
         mcp/lab.mcp.json \
         .devcontainer/devcontainer.json; do
  if [ -f "$f" ]; then
    echo "  [ok] $f"
  else
    echo "  [missing] $f"
  fi
done

echo ""
echo "=== Setup complete ==="
echo "Remember: Devin output is material/candidate, not semantic truth."
echo "Read AGENTS.md before starting work."

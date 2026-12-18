#!/usr/bin/env bash
set -euo pipefail

TARGET="codex"
while [ $# -gt 0 ]; do
  case "$1" in
    --target)
      TARGET="${2:-}"
      shift 2
      ;;
    --claude)
      TARGET="claude"
      shift
      ;;
    --all)
      TARGET="all"
      shift
      ;;
    -h|--help)
      echo "Usage: bash install.sh [--target codex|claude|all | --claude | --all]"
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 1
      ;;
  esac
done

case "$TARGET" in
  codex|claude|all) ;;
  *)
    echo "Invalid target: $TARGET (expected codex, claude, or all)" >&2
    exit 1
    ;;
esac

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_NAMES=(
  "company"
  "japanese-es-writing"
  "nature-polishing"
  "nature-writing"
)
AGENT_FILES=(
  "es-researcher.md"
  "es-writer.md"
  "es-reviewer.md"
)

install_skills_to() {
  local skills_root="$1"
  mkdir -p "$skills_root"
  for skill_name in "${SKILL_NAMES[@]}"; do
    local source="$PROJECT_ROOT/skills/$skill_name"
    local dest="$skills_root/$skill_name"
    if [ ! -d "$source" ]; then
      echo "Skill source not found: $source" >&2
      exit 1
    fi
    rm -rf "$dest"
    cp -R "$source" "$dest"
    echo "Installed skill $skill_name to $dest"
  done
}

install_agents_to() {
  local agents_root="$1"
  mkdir -p "$agents_root"
  for agent_file in "${AGENT_FILES[@]}"; do
    local source="$PROJECT_ROOT/.claude/agents/$agent_file"
    local dest="$agents_root/$agent_file"
    if [ ! -f "$source" ]; then
      echo "Agent source not found: $source" >&2
      exit 1
    fi
    cp "$source" "$dest"
    echo "Installed agent $agent_file to $dest"
  done
}

if [ "$TARGET" = "codex" ] || [ "$TARGET" = "all" ]; then
  CODEX_HOME_DIR="${CODEX_HOME:-$HOME/.codex}"
  install_skills_to "$CODEX_HOME_DIR/skills"
fi

if [ "$TARGET" = "claude" ] || [ "$TARGET" = "all" ]; then
  CLAUDE_HOME_DIR="${CLAUDE_HOME:-$HOME/.claude}"
  install_skills_to "$CLAUDE_HOME_DIR/skills"
  install_agents_to "$CLAUDE_HOME_DIR/agents"
fi

echo "Done. Restart your agent session to load the updated skills/agents."

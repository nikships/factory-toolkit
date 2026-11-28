#!/usr/bin/env bash
# Pull the latest copy of each bundled skill from its source repository.
# Usage: scripts/sync-skills.sh
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

SKILLS=(
  "nikships/factory-design:factory-design"
  "nikships/factory-guild-submit:factory-guild-submit"
)

for entry in "${SKILLS[@]}"; do
  repo="${entry%%:*}"
  skill="${entry##*:}"
  git clone -q --depth 1 "https://github.com/$repo.git" "$TMP/$skill"
  rsync -a --delete "$TMP/$skill/skills/$skill/" "$ROOT/skills/$skill/"
  echo "synced $skill from $repo@$(git -C "$TMP/$skill" rev-parse --short HEAD)"
done

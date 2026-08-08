#!/usr/bin/env bash
set -euo pipefail

# Populates repos/ with local mirrors of the VeloServe product repositories.
#
# repos/ is gitignored, so it is empty on every fresh checkout. Several crews are
# configured to read files out of it (crews/*/config/context.yaml) and the runner now
# refuses to start when those files are missing, so this script is what makes those
# crews runnable on a new machine or in CI.

BASE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
REPOS="$BASE/repos"
GIT_BASE="${VELOSERVE_GIT_BASE:-https://github.com/veloserve}"

REPO_NAMES=(veloserve velopanel platform licensing community)

info() { echo -e "\033[0;36m[sync-repos]\033[0m $*"; }
ok() { echo -e "\033[0;32m[ok]\033[0m $*"; }
warn() { echo -e "\033[0;33m[warn]\033[0m $*" >&2; }

usage() {
  cat <<EOF
Usage: $(basename "$0") [repo ...]

Clones or fast-forwards the VeloServe product repositories into:
  $REPOS

With no arguments every repository is synced: ${REPO_NAMES[*]}

Environment:
  VELOSERVE_GIT_BASE  Git remote prefix (default: https://github.com/veloserve)

Mirrors are read-only context for the crews. This script never discards local
commits: it fast-forwards where it can and warns where it cannot.
EOF
}

sync_repo() {
  local name="$1"
  local dir="$REPOS/$name"
  local url="$GIT_BASE/$name.git"

  if [[ ! -d "$dir/.git" ]]; then
    info "cloning $name"
    if git clone --quiet "$url" "$dir"; then
      ok "$name cloned"
      return 0
    fi
    warn "$name: clone failed from $url"
    return 1
  fi

  info "updating $name"
  if ! git -C "$dir" fetch --quiet --prune origin; then
    warn "$name: fetch failed"
    return 1
  fi

  # An empty placeholder repo has no commits and nothing to fast-forward.
  if ! git -C "$dir" rev-parse --verify --quiet HEAD >/dev/null; then
    ok "$name up to date (no commits yet)"
    return 0
  fi

  if git -C "$dir" merge --ff-only --quiet '@{upstream}' 2>/dev/null; then
    ok "$name up to date"
    return 0
  fi

  warn "$name: could not fast-forward (local commits, detached HEAD, or no upstream) — left as is"
  return 0
}

main() {
  if [[ "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
    usage
    exit 0
  fi

  local requested=("$@")
  if [[ ${#requested[@]} -eq 0 ]]; then
    requested=("${REPO_NAMES[@]}")
  fi

  mkdir -p "$REPOS"

  local failed=()
  for name in "${requested[@]}"; do
    sync_repo "$name" || failed+=("$name")
  done

  echo ""
  if [[ ${#failed[@]} -gt 0 ]]; then
    warn "failed: ${failed[*]}"
    warn "private repositories need git credentials with access to $GIT_BASE"
    exit 1
  fi

  ok "mirrors ready in $REPOS"
}

main "$@"

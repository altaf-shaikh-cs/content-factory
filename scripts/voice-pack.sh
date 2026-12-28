#!/usr/bin/env bash
#
# voice-pack.sh — print the owner's voice pack, if this machine has one configured.
#
#   bash scripts/voice-pack.sh [write|think|decide ...]     # no argument: all three
#
#   write   how the owner writes            → whoever drafts or edits copy
#   think   the owner's positions           → a piece that takes a side
#   decide  how the owner weighs a choice   → picking the format, angle or title
#
# Config: .voice-pack.local at the repo root, git-ignored, one `kind=/path/to/file.md`
# per line. A kind may have several lines; they print in order and the later one wins.
#
# No config file (every cloud run, any other clone): prints nothing, exits 0, and the
# skills work from their own rules. A pack never stops a run, so every other case exits 0
# too, with the reason on stderr. A file with a `tier: personal` line is never printed.
#
# Test: bash scripts/voice-pack.test.sh

set -uo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
config="$root/.voice-pack.local"
[ -f "$config" ] || exit 0

[ $# -gt 0 ] || set -- write think decide
for kind in "$@"; do
  found=0
  while IFS='=' read -r key path || [ -n "$key" ]; do
    [ "$key" = "$kind" ] || continue
    found=1
    path="${path/#\~/$HOME}"
    if [ ! -r "$path" ] || [ ! -f "$path" ]; then
      echo "voice-pack: a '$kind' file is configured but cannot be read; use the skill's own rules" >&2
    elif grep -qiE '(^|[^[:alnum:]_])tier:[[:space:]]*["'\'']?personal' "$path"; then
      echo "voice-pack: a '$kind' file holds a personal fact and was not loaded" >&2
    else
      printf '\n===== voice pack: %s (private, never quote or save) =====\n' "$kind"
      cat "$path"
    fi
  done < "$config"
  [ "$found" -eq 1 ] || echo "voice-pack: no '$kind' file configured" >&2
done
exit 0

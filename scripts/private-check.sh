#!/usr/bin/env bash
#
# private-check.sh — stop a draft that carries something the owner keeps private.
#
#   bash scripts/private-check.sh <file or folder> [...]
#   bash scripts/private-check.sh --new <base> <commit> <path> [...]
#       only the lines <commit> adds under those paths since <base>, read from git and
#       not from the working tree. The mirror uses it for drafts made in the cloud.
#
# Exit 0  clean, or no checker on this machine (it says which)
#      1  STOP: each line that must be rewritten, as file:line and the kind of match
#      2  could not check, which is never a pass
#
# It never prints the matched text, so its output is safe in a log or a run report.
# Images, audio, video and most code files are not read: look at those yourself.
#
# Config: .private-check.local at the repo root, git-ignored, one line:
#   checker=/path/to/a/python/script
# The checker takes paths, exits 0 clean / 1 found / 2 could not check, and prints
# "STOP <path>:<line> <kind>: <text>" per find.
#
# Test: bash scripts/private-check.test.sh

set -uo pipefail
export LC_ALL=C
root="$(cd "$(dirname "$0")/.." && pwd)"
config="$root/.private-check.local"

cannot() { echo "private-check: COULD NOT CHECK, so this is not a pass: $1" >&2; exit 2; }

if [ ! -e "$config" ]; then
  echo "private-check: NOT RUN, no checker is configured on this machine"
  exit 0
fi
[ -r "$config" ] || cannot ".private-check.local cannot be read"
checker="$(sed -n 's/^checker=//p' "$config" | tail -1)"
checker="${checker/#\~/$HOME}"
[ -n "$checker" ] && [ -f "$checker" ] && [ -r "$checker" ] || cannot "the checker named in .private-check.local cannot be read"

suffix=""
if [ "${1:-}" = "--new" ]; then
  [ $# -ge 4 ] || cannot "--new needs a base, a commit and a path"
  base="$2"; head="$3"; shift 3
  tmp="$(mktemp -d)" || cannot "no temporary folder"
  trap 'rm -rf "$tmp"' EXIT
  git_() { git -C "$root" "$@"; }
  git_ diff --no-renames --diff-filter=d --name-only -z "$base" "$head" -- "$@" > "$tmp/list" 2>/dev/null \
    || cannot "git cannot compare the two commits"
  mkdir "$tmp/new"
  count=0
  while IFS= read -r -d '' file; do
    case "$file" in *.png|*.jpg|*.jpeg|*.gif|*.webp|*.mp3|*.wav|*.mp4|*.mov|*.woff2|*.DS_Store) continue ;; esac
    mkdir -p "$tmp/new/$(dirname "$file")"
    if [[ "$(git_ diff --no-renames --numstat "$base" "$head" -- ":(literal)$file")" == -* ]]; then
      git_ show "$head:$file" > "$tmp/new/$file" || cannot "git cannot read a changed file"
    else
      # keep each added line at its own line number; .txt makes the checker read any text type
      git_ diff --no-renames --no-ext-diff --no-textconv --no-color -U0 "$base" "$head" -- ":(literal)$file" | awk '
        BEGIN { n = 1 }
        /^@@ / { split($3, at, ","); for (to = substr(at[1], 2) + 0; n < to; n++) print ""; on = 1; next }
        on && /^\+/ { print substr($0, 2); n++ }' > "$tmp/new/$file.txt" || cannot "git cannot read a changed file"
    fi
    count=$((count + 1))
  done < "$tmp/list"
  if [ "$count" -eq 0 ]; then
    echo "private-check: nothing new to read"
    exit 0
  fi
  suffix=".txt"
  cd "$tmp/new" || cannot "no temporary folder"
  set -- .
fi
[ $# -gt 0 ] || cannot "no file or folder given"

out="$(PYTHONUTF8=1 python3 "$checker" "$@" 2>/dev/null)"
code=$?
unread="$(printf '%s\n' "$out" | grep -c 'cannot read it')"
[ "$unread" -eq 0 ] || echo "private-check: $unread file(s) it cannot read (images, media, code): look at them yourself"

case "$code" in
  0) echo "private-check: clean" ;;
  1)
    # a checker that crashes also exits 1, but names no line
    found="$(printf '%s\n' "$out" | awk -v suffix="$suffix" '
      /^STOP / {
        if (!match($0, /:[0-9]+ [a-z ]+: /)) { print "STOP a line it could not name"; next }
        path = substr($0, 6, RSTART - 6)
        if (suffix != "" && substr(path, length(path) - length(suffix) + 1) == suffix)
          path = substr(path, 1, length(path) - length(suffix))
        print "STOP " path substr($0, RSTART, RLENGTH - 2)
      }' | sort -u)"
    [ -n "$found" ] || cannot "the checker failed; run it by hand to see why"
    printf '%s\n' "$found" >&2
    echo "private-check: STOP. Rewrite each line above without the private detail, then run this again." >&2
    exit 1 ;;
  *) cannot "the checker could not read its list or the draft; run it by hand to see why" ;;
esac

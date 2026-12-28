#!/usr/bin/env bash
#
# voice-pack.test.sh — each case of voice-pack.sh, in a temporary copy.
#
#   bash scripts/voice-pack.test.sh

set -uo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/scripts"; cp "$here/voice-pack.sh" "$tmp/scripts/"

pass=0; fail=0
check() { # <name> <command...>
  local name="$1"; shift
  if "$@"; then pass=$((pass + 1)); echo "ok   $name"
  else fail=$((fail + 1)); echo "FAIL $name"; printf '%s\n' "$out" "$err" | sed 's/^/     /'; fi
}
load() { out="$(bash "$tmp/scripts/voice-pack.sh" "$@" 2>"$tmp/err")"; code=$?; err="$(cat "$tmp/err")"; }
config() { printf '%s\n' "$@" > "$tmp/.voice-pack.local"; }
says() { [[ "$out" == *"$1"* ]]; }
silent() { ! says "$1"; }
warns() { [[ "$err" == *"$1"* ]]; }

echo "WRITE-ONE" > "$tmp/w1.md"; echo "WRITE-TWO" > "$tmp/w 2.md"; echo "DECIDE" > "$tmp/d.md"
printf -- '---\ntier: private\n---\nOPEN\n- SECRET\n  tier: personal\n' > "$tmp/p.md"

load write
check "no config: prints nothing at all" [ -z "$out$err" ]
check "no config: exits 0" [ "$code" -eq 0 ]

config "write=$tmp/w1.md" "write=$tmp/w 2.md" "decide=$tmp/d.md"
load write
check "write: both files, in order" eval '[[ "$out" == *WRITE-ONE*WRITE-TWO* ]]'
check "write: not the decide file" silent DECIDE
load
check "no argument: loads every kind" says DECIDE
check "a kind with no file: says so, exits 0" eval 'warns "no '"'think'"' file" && [ "$code" -eq 0 ]'

config "write=$tmp/gone.md"; load write
check "file missing: warns, prints nothing, exits 0" eval 'warns "cannot be read" && [ -z "$out" ] && [ "$code" -eq 0 ]'

config "write=$tmp/p.md"; load write
check "personal fact: whole file held back" eval '[ -z "$out" ] && warns "personal"'

echo "$pass passed, $fail failed"
[ "$fail" -eq 0 ]

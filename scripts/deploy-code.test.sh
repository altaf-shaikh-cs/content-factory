#!/usr/bin/env bash
#
# deploy-code.test.sh — what deploy-code.sh says for each push outcome, against
# a temporary bare repo. Never touches the real fork.
#
#   bash scripts/deploy-code.test.sh

set -uo pipefail
here="$(cd "$(dirname "$0")" && pwd)"

# A git hook exports GIT_DIR, which would send these commits to the real repo.
unset $(git rev-parse --local-env-vars)
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
export GIT_AUTHOR_NAME=test GIT_AUTHOR_EMAIL=test@example.com
export GIT_COMMITTER_NAME=test GIT_COMMITTER_EMAIL=test@example.com

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git init -q --bare "$tmp/fork.git"
git init -q "$tmp/work"
git -C "$tmp/work" symbolic-ref HEAD refs/heads/main
git -C "$tmp/work" remote add fork "$tmp/fork.git"
mkdir "$tmp/work/scripts"
cp "$here/deploy-code.sh" "$tmp/work/scripts/"

pass=0; fail=0
check() { # <name> <command...>
  local name="$1"; shift
  if "$@"; then pass=$((pass + 1)); echo "ok   $name"
  else fail=$((fail + 1)); echo "FAIL $name"; printf '%s\n' "$out" | sed 's/^/     /'; fi
}
deploy() { out="$(bash "$tmp/work/scripts/deploy-code.sh" 2>&1)"; code=$?; }
commit() { git -C "$tmp/work" commit -q --allow-empty -m "$1"; }
says() { [[ "$out" == *"$1"* ]]; }
silent() { ! says "$1"; }
landed() { [ "$(git -C "$tmp/fork.git" rev-parse main)" = "$(git -C "$tmp/work" rev-parse main)" ]; }

routines="The routines will pick this up"
nothing="Nothing was shipped"

commit one; deploy
check "first push: commit landed" landed
check "first push: prints the routines line" says "$routines"

commit two; deploy
check "new commit: commit landed" landed
check "new commit: prints the routines line" says "$routines"
check "new commit: does not say nothing shipped" silent "$nothing"
check "new commit: exits 0" [ "$code" -eq 0 ]

deploy
check "up to date: says nothing was shipped" says "$nothing"
check "up to date: no routines line" silent "$routines"
check "up to date: exits 0" [ "$code" -eq 0 ]

git -C "$tmp/work" commit -q --amend --allow-empty -m "diverged"; deploy
check "rejected: says nothing was shipped" says "$nothing"
check "rejected: no routines line" silent "$routines"
check "rejected: exit code unchanged (0)" [ "$code" -eq 0 ]

echo "$pass passed, $fail failed"
[ "$fail" -eq 0 ]

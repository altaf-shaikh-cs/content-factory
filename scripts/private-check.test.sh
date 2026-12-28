#!/usr/bin/env bash
#
# private-check.test.sh — each case of private-check.sh, and the mirror's hold, in
# temporary repos with a stand-in checker. "Zorblat" is a made-up name.
#
#   bash scripts/private-check.test.sh

set -uo pipefail
here="$(cd "$(dirname "$0")" && pwd)"

# A git hook exports GIT_DIR, which would send these commits to the real repo.
unset $(git rev-parse --local-env-vars)
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
export GIT_AUTHOR_NAME=test GIT_AUTHOR_EMAIL=test@example.com
export GIT_COMMITTER_NAME=test GIT_COMMITTER_EMAIL=test@example.com

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
repo="$tmp/repo"
git init -q "$repo"; git -C "$repo" symbolic-ref HEAD refs/heads/main
mkdir "$repo/scripts" "$repo/x-posts"
cp "$here/private-check.sh" "$repo/scripts/"

cat > "$tmp/checker.py" <<'PY'
import re, sys
from pathlib import Path
read = stops = 0
for target in map(Path, sys.argv[1:]):
    if not target.exists():
        sys.exit(2)
    for path in [target] if target.is_file() else sorted(p for p in target.rglob("*") if p.is_file()):
        if path.suffix not in (".md", ".txt"):
            print(f"LOOK {path}: this script cannot read it, so look at it yourself")
            continue
        read += 1
        for number, line in enumerate(path.read_text().splitlines(), 1):
            for hit in re.finditer("zorblat", line, re.I):
                stops += 1
                print(f"STOP {path}:{number} private name: {line}")
sys.exit(int(stops > 0) if read else 2)
PY
echo 'raise SystemError("Zorblat")' > "$tmp/crash.py"

pass=0; fail=0
check() { # <name> <command...>
  local name="$1"; shift
  if "$@"; then pass=$((pass + 1)); echo "ok   $name"
  else fail=$((fail + 1)); echo "FAIL $name"; printf '%s\n' "$out" | sed 's/^/     /'; fi
}
run() { out="$(cd "$repo" && bash scripts/private-check.sh "$@" 2>&1)"; code=$?; }
config() { printf '%s\n' "$1" > "$repo/.private-check.local"; }
exits() { [ "$code" -eq "$1" ]; }
says() { [[ "$out" == *"$1"* ]]; }
silent() { ! says "$1"; }
save() { git -C "$repo" add -A -- x-posts code 2>/dev/null; git -C "$repo" commit -qm "$1"; git -C "$repo" rev-parse HEAD; }

mkdir -p "$repo/x-posts/bad one" "$repo/x-posts/good" "$repo/x-posts/pics" "$repo/code"
printf 'fine\nZorblat did it at 10:30 today: yes\n' > "$repo/x-posts/bad one/final-post.md"
echo "a clean line" > "$repo/x-posts/good/final-post.md"
echo x > "$repo/x-posts/pics/a.png"; echo x > "$repo/code/a.txt"

run "x-posts/bad one"
check "no config: one line says it did not run" [ "$out" = "private-check: NOT RUN, no checker is configured on this machine" ]
check "no config: exits 0" exits 0

config "checker=$tmp/checker.py"
run x-posts/good
check "clean draft: exits 0 and says clean" eval 'exits 0 && says "private-check: clean"'
run "x-posts/bad one"
check "STOP: exits 1" exits 1
check "STOP: names the file, line and kind" says "STOP x-posts/bad one/final-post.md:2 private name"
check "STOP: never prints the matched text" eval 'silent Zorblat && silent "10:30"'
cp "$repo/x-posts/pics/a.png" "$repo/x-posts/good/"; run x-posts/good
check "unread image: said, does not fail a clean draft" eval 'exits 0 && says "1 file(s) it cannot read"'
rm "$repo/x-posts/good/a.png"

run x-posts/pics
check "nothing readable: could not check, exits 2" eval 'exits 2 && says "COULD NOT CHECK" && silent "private-check: clean"'
run x-posts/gone
check "draft missing: exits 2" eval 'exits 2 && says "COULD NOT CHECK"'
run
check "no argument: exits 2" exits 2
config "checker=$tmp/crash.py"; run x-posts/good
check "checker crashes: exits 2, not a STOP, prints none of it" eval 'exits 2 && says "COULD NOT CHECK" && silent Zorblat'
config "checker=$tmp/gone.py"; run x-posts/good
check "checker missing: exits 2 without printing its path" eval 'exits 2 && silent "$tmp"'
config ""; run x-posts/good
check "empty config: exits 2" exits 2

config "checker=$tmp/checker.py"
one="$(save one)"
printf 'top\nfine\nZorblat did it at 10:30 today: yes\nnew and clean\n' > "$repo/x-posts/bad one/final-post.md"
echo Zorblat > "$repo/code/a.txt"
two="$(save two)"
printf 'top\nfine\nZorblat did it at 10:30 today: yes\nnew and clean\nZorblat again\n' > "$repo/x-posts/bad one/final-post.md"
three="$(save three)"
echo y > "$repo/x-posts/pics/b.png"; four="$(save four)"
echo "uncommitted Zorblat" > "$repo/x-posts/good/final-post.md"

run --new "$one" "$two" x-posts
check "--new: ignores old lines, other folders and the working tree" eval 'exits 0 && says "private-check: clean"'
run --new "$two" "$three" x-posts
check "--new: names an added line at its real number" eval 'exits 1 && says "STOP x-posts/bad one/final-post.md:5 private name"'
check "--new: only the added line" [ "$(printf '%s\n' "$out" | grep -c '^STOP ')" -eq 1 ]
run --new "$three" "$four" x-posts
check "--new: images alone pass as nothing to read" eval 'exits 0 && says "nothing new to read"'
run --new nowhere "$two" x-posts
check "--new: unknown commit exits 2" eval 'exits 2 && says "COULD NOT CHECK"'

# The mirror, against temporary bare repos and a stand-in osascript.
git init -q --bare "$tmp/fork.git"; git init -q --bare "$tmp/personal.git"
sed "s|^FORK_URL=.*|FORK_URL=\"$tmp/fork.git\"|" "$here/mirror-personal.sh" > "$repo/scripts/mirror-personal.sh"
mkdir "$tmp/bin"; printf '#!/bin/sh\necho told > "%s/told"\n' "$tmp" > "$tmp/bin/osascript"; chmod +x "$tmp/bin/osascript"
git -C "$repo" remote add origin "$tmp/personal.git"
git -C "$repo" push -q origin "$two:refs/heads/main"; git -C "$repo" fetch -q origin
mirror() { git -C "$repo" push -q "$tmp/fork.git" "$1:refs/heads/main"; out="$(PATH="$tmp/bin:$PATH" bash "$repo/scripts/mirror-personal.sh" 2>&1)"; code=$?; }
copied() { [ "$(git -C "$tmp/personal.git" rev-parse main)" = "$1" ]; }

mirror "$three"
check "mirror: a STOP holds the copy, exits 1 and notifies" eval 'exits 1 && says HELD && copied "$two" && [ -f "$tmp/told" ]'
config "checker=$tmp/gone.py"; mirror "$three"
check "mirror: could not check holds the copy too" eval 'exits 1 && says HELD && copied "$two"'
config "checker=$tmp/checker.py"
printf 'top\nfine\nnew and clean\nfixed\n' > "$repo/x-posts/bad one/final-post.md"; echo ok > "$repo/x-posts/good/final-post.md"
fixed="$(save fixed)"; mirror "$fixed"
check "mirror: copies once the draft is fixed" eval 'exits 0 && copied "$fixed"'

echo "$pass passed, $fail failed"
[ "$fail" -eq 0 ]

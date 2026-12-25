#!/usr/bin/env python3
"""A read-only copy of the Cue Studio playbooks the channel skills use, for runs that cannot read the studio repo.

    python3 scripts/studio-craft.py           write the copy to agents/studio-craft/
    python3 scripts/studio-craft.py --check   exit 1 and name each file that is stale, missing or edited by hand

Reads the studio's committed text (HEAD), never its working tree, so half-finished edits are not copied.
Each copy starts with a header naming its source file and the last commit that changed it.
An index table row whose first cell links to a playbook that is not copied is left out, and the header says so.
STUDIO=<path> overrides the studio's location. Without a studio to read, both forms exit 2: not checked.

The copy is committed so cloud runs have it. The studio repo is private and this repo is public, so committing a
regenerated copy publishes it: read the diff first.
"""
import os
import posixpath
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "agents" / "studio-craft"
STUDIO = Path(os.environ.get("STUDIO", Path.home() / "Work" / "ai-cue-graph-studio"))
# The pages Altaf approved for this public repo: seven, his decision (2026-12-25). Only he widens this list.
# A page in FILES that is not here stops the script. Never add one here to get past that: ask him first.
ALLOWED = frozenset({
    "platforms/README.md",
    "platforms/linkedin.md",
    "platforms/linkedin-video.md",
    "platforms/instagram-reels.md",
    "formats/short-reel.md",
    "formats/post-image.md",
    "formats/image-generation.md",
})
FILES = [
    "platforms/README.md",
    "platforms/linkedin.md",
    "platforms/linkedin-video.md",
    "platforms/instagram-reels.md",
    "formats/short-reel.md",
    "formats/post-image.md",
    "formats/image-generation.md",
]


def git(*args):
    r = subprocess.run(["git", "-C", str(STUDIO), *args], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"studio-craft: git {' '.join(args)} failed in the studio: {r.stderr.strip()}")
    return r.stdout


def drop_uncopied_rows(name, text):
    """Leave out table rows whose first cell links to a platforms/ or formats/ page that is not in FILES."""
    kept = []
    for line in text.splitlines(keepends=True):
        m = re.match(r"\|\s*\[[^\]]*\]\(([^)#:]+\.md)(?:#[^)]*)?\)", line)
        target = posixpath.normpath(posixpath.join(posixpath.dirname(name), m[1])) if m else ""
        if target.startswith(("platforms/", "formats/")) and target not in FILES:
            continue
        kept.append(line)
    return "".join(kept)


def expected(name):
    commit = git("log", "-1", "--format=%h", "HEAD", "--", name).strip()
    source = git("show", f"HEAD:{name}")
    text = drop_uncopied_rows(name, source)
    note = "     Table rows for pages that are not in this copy are left out.\n" if text != source else ""
    return (
        f"<!-- GENERATED, read-only. Source: ai-cue-graph-studio/{name} at commit {commit}.\n"
        "     Change the studio's file, then run: python3 scripts/studio-craft.py\n"
        f"{note}"
        "     Links to files outside this folder do not open here. -->\n\n"
    ) + text


def main():
    args = sys.argv[1:]
    if args not in ([], ["--check"]):
        print(__doc__)
        return 64
    refused = [n for n in FILES if n not in ALLOWED]
    if refused:
        print("\n".join(f"not approved for the public copy: {n}" for n in refused))
        print("studio-craft: REFUSED, nothing written. Only Altaf adds a page to ALLOWED.")
        return 1
    if not (STUDIO / ".git").exists():
        print(f"studio-craft: NOT CHECKED, no studio repo at {STUDIO}")
        return 2
    want = {OUT / n: expected(n) for n in FILES}
    extra = [p for p in OUT.rglob("*.md") if p not in want] if OUT.exists() else []
    if args:
        bad = [f"{'missing' if not p.exists() else 'stale'}: {p.relative_to(ROOT)}"
               for p, text in want.items() if not p.exists() or p.read_text() != text]
        bad += [f"not in the list: {p.relative_to(ROOT)}" for p in extra]
        if bad:
            print("\n".join(bad))
            print(f"studio-craft: STALE, {len(bad)} of {len(want)} files. Run: python3 scripts/studio-craft.py")
            return 1
        print(f"studio-craft: current, {len(want)} files match the studio's commits")
        return 0
    for p in extra:
        p.chmod(0o644)
        p.unlink()
    for p, text in want.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        if p.exists():
            p.chmod(0o644)
        p.write_text(text)
        p.chmod(0o444)
    print(f"studio-craft: wrote {len(want)} files to {OUT.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())

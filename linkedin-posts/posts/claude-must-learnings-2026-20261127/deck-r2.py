#!/usr/bin/env python3
"""
Round 2 directions for the claude-must-learnings-2026 carousel: three systems, slide 1 (cover) and
slide 2 (Claude Code) each, at 1080x1350. Altaf picks one; the winner becomes deck.py with all 7.

  a-workbench  the account's house system (cream, Helvetica Neue, orange, ink terminal), editorial split
  b-poster     signal-yellow poster, Futura Condensed ExtraBold caps, a giant outline numeral per feature
  c-editor     every slide is a markdown file open in an editor: line gutter, tab, docked terminal

Every word comes from 02-carousel-copy.md. The terminal lines are the visual device the copy names
("a prompt, then Read, Edit, Bash steps, then the tests pass"). Text is measured with ImageMagick
against the real font; a line that would overflow its box stops the build. Slide 3's one line (the
longest) is fitted in each system too, and the result printed, so the system is checked against it.

    python3 deck-r2.py            # writes exports/round-2/<direction>-{1-cover,2-claude-code}.png
"""
import functools
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "exports", "round-2")
SVG_OUT = os.path.join(OUT, "svg")
W, H = 1080, 1350
N = 7
NAME, HANDLE = "Altaf Shaikh", "@teachmebro"

# ---- copy (02-carousel-copy.md, verbatim) ----------------------------------------------------
T1_TITLE = "Claude is not a chat box."
T1_SUB = "6 features every developer should learn before 2026 ends"
SAVE_CUE = "save for later"
ITEMS = ["Claude Code", "Artifacts", "Scheduled tasks", "Connectors", "Plugins",
         "Bonus: background subagents"]
S2 = {
    "name": "Claude Code",
    "line": "Reads your repo, edits the files, runs the commands.",
    "bullets": [
        [("Terminal, VS Code, JetBrains, desktop and web", "sans")],
        [("Connect Chrome and it checks the page it built", "sans")],
        [("/context /mcp /tasks:", "mono"), ("context, connectors and background jobs", "sans")],
    ],
}
S3_LINE = "Ask for a thing, not an answer. It opens beside the chat."   # longest one line, fit-checked
# the terminal frame (visual device, not a claim)
TERM_PROMPT = "fix the failing signup test"
TERM_STEPS = [("Read", "src/signup.ts"), ("Edit", "src/signup.ts"), ("Bash", "npm test")]
TERM_DONE = "tests passed"

# ---- fonts: key -> (ImageMagick name or file for measuring, svg family, weight, stretch) --------
SPACE = os.path.expanduser("~/Library/Fonts")
FONTS = {
    "hn-bold": ("Helvetica-Neue-Bold", "Helvetica Neue", 700, "normal"),
    "hn-med": ("Helvetica-Neue-Medium", "Helvetica Neue", 500, "normal"),
    "fut": ("Futura-Condensed-ExtraBold", "Futura", 800, "condensed"),
    "av-bold": ("Avenir-Next-Bold", "Avenir Next", 700, "normal"),
    "av-demi": ("Avenir-Next-Demi-Bold", "Avenir Next", 600, "normal"),
    "av-med": ("Avenir-Next-Medium", "Avenir Next", 500, "normal"),
    "menlo": ("Menlo-Regular", "Menlo", 400, "normal"),
    "menlo-b": ("Menlo-Bold", "Menlo", 700, "normal"),
    "sm": (os.path.join(SPACE, "SpaceMono-Regular.ttf"), "Space Mono", 400, "normal"),
    "sm-b": (os.path.join(SPACE, "SpaceMono-Bold.ttf"), "Space Mono", 700, "normal"),
}


@functools.lru_cache(maxsize=None)
def width(text, font, size):
    """Advance width in px, measured by ImageMagick with the real font (+3% for pango rounding)."""
    if not text:
        return 0
    arg = ("\\" + text) if text[:1] in "@" else text
    lead = len(text) - len(text.lstrip(" "))
    trail = len(text) - len(text.rstrip(" "))
    core = arg.strip(" ") or "x"
    out = subprocess.run(["magick", "-font", FONTS[font][0], "-pointsize", str(size),
                          "label:" + core, "-format", "%w", "info:"],
                         capture_output=True, text=True, check=True).stdout
    space = size * 0.28
    return int(out.strip()) * 1.03 + (lead + trail) * space


def wrap(text, font, size, maxw, where=""):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if cur and width(trial, font, size) > maxw:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    lines.append(cur)
    for ln in lines:
        if width(ln, font, size) > maxw:
            sys.exit(f"overflow{where}: '{ln}' is wider than {maxw}px at {size}px {font}")
    return lines


def wrap_runs(runs, sizes, fonts, maxw, where=""):
    """Wrap a list of (text, role) runs. Each word keeps its role. Returns lines of [(text, role)]."""
    words = []
    for text, role in runs:
        for wd in text.split():
            words.append((wd, role))
    lines, cur = [], []

    def w_of(seq):
        total, prev = 0, None
        for i, (wd, role) in enumerate(seq):
            if i:
                total += sizes[role] * (0.6 if role == "mono" else 0.28)
            total += width(wd, fonts[role], sizes[role])
        return total

    for wd in words:
        trial = cur + [wd]
        if cur and w_of(trial) > maxw:
            lines.append(cur)
            cur = [wd]
        else:
            cur = trial
    lines.append(cur)
    for ln in lines:
        if w_of(ln) > maxw:
            sys.exit(f"overflow{where}: '{' '.join(w for w, _ in ln)}' too wide")
    return lines


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace("'", "&#8217;"))


def fattr(font, size):
    _, fam, wt, st = FONTS[font]
    a = f'font-family="{fam}" font-size="{size}" font-weight="{wt}"'
    if st != "normal":
        a += f' font-stretch="{st}"'
    return a


def txt(x, y, s, font, size, fill, anchor="start", ls=None, extra=""):
    a = f'x="{x}" y="{y}" {fattr(font, size)} fill="{fill}"'
    if anchor != "start":
        a += f' text-anchor="{anchor}"'
    if ls is not None:
        a += f' letter-spacing="{ls}"'
    return f'<text {a} {extra}>{esc(s)}</text>'


def runs_txt(x, y, runs):
    """runs: [(text, font, size, fill)] laid inline from x."""
    parts = []
    for i, (t, font, size, fill) in enumerate(runs):
        lead = " " if i else ""
        parts.append(f'<tspan {fattr(font, size)} fill="{fill}">{esc(lead + t)}</tspan>')
    return f'<text x="{x}" y="{y}" xml:space="preserve">{"".join(parts)}</text>'


def rect(x, y, w, h, fill, r=0, stroke=None, sw=0, extra=""):
    a = f'x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"'
    if r:
        a += f' rx="{r}"'
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{sw}"'
    return f'<rect {a} {extra}/>'


def check(x, y, s, color, sw=None):
    """A drawn tick (no glyph): (x, y) is the left of its baseline box, s its size."""
    sw = sw or max(3, s * 0.16)
    return (f'<path d="M{x} {y - s*0.45} L{x + s*0.36} {y - s*0.08} L{x + s} {y - s*0.85}" '
            f'fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')


def bookmark(x, y, h, color):
    """A drawn bookmark (the save icon), top-left at (x, y), height h."""
    w = h * 0.72
    return (f'<path d="M{x} {y} H{x + w} V{y + h} L{x + w/2} {y + h*0.72} L{x} {y + h} Z" fill="{color}"/>')


def svg(body, bg, title=T1_TITLE):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<title>{esc(title)}</title><rect width="{W}" height="{H}" fill="{bg}"/>' + "\n".join(body) + "</svg>")


def terminal(x, y, w, t):
    """The shared device: one terminal, one task, Read / Edit / Bash, tests pass.
    t: theme dict (bg, head, hair, text, mute, accent, ok, tool, mono, mono_b, size, label, r)."""
    size, lh, pad = t["size"], int(t["size"] * t.get("lh", 1.5)), 36
    head = t.get("head_h", 60)
    rows = 1 + len(TERM_STEPS) + 1
    h = head + pad + lh * rows - (lh - size) + pad - 6
    out = [rect(x, y, w, h, t["bg"], r=t["r"], stroke=t.get("stroke"), sw=t.get("sw", 0))]
    if head:
        out.append(rect(x, y + head - 2, w, 2, t["hair"]))
        out.append(txt(x + t.get("pad_x", pad), y + head * 0.64, t["label"], t["mono"], int(size * 0.8), t["mute"], ls=2))
    cy = y + head + pad + size * 0.8
    tx = x + t.get("pad_x", pad)
    maxw = w - 2 * t.get("pad_x", pad)
    # prompt
    if width("> " + TERM_PROMPT, t["mono"], size) > maxw:
        sys.exit("overflow: terminal prompt")
    out.append(runs_txt(tx, cy, [(">", t["mono_b"], size, t["accent"]),
                                 (TERM_PROMPT, t["mono"], size, t["text"])]))
    for tool, arg in TERM_STEPS:
        cy += lh
        out.append(f'<circle cx="{tx + size*0.28}" cy="{cy - size*0.34}" r="{size*0.2}" fill="{t["tool"]}"/>')
        call = runs_txt(tx + size * 0.95, cy, [(tool, t["mono_b"], size, t["text"])])
        out.append(call.replace("</text>", f'<tspan {fattr(t["mono"], size)} fill="{t["mute"]}">({esc(arg)})</tspan></text>'))
    cy += lh
    out.append(check(tx + 1, cy - size * 0.02, size * 0.56, t["ok"]))
    out.append(txt(tx + size * 0.95, cy, TERM_DONE, t["mono_b"], size, t["ok"]))
    return out, h


FIT_REPORT = []


def fit_s3(direction, font, size, maxw, max_lines):
    lines = wrap(S3_LINE, font, size, maxw, f" [{direction} slide-3 line]")
    s2 = wrap(S2["line"], font, size, maxw)
    ok = len(lines) <= max_lines
    FIT_REPORT.append(f"{direction}: slide-3 line wraps to {len(lines)} lines (slide 2: {len(s2)}), "
                      f"box allows {max_lines} -> {'fits' if ok else 'DOES NOT FIT'}")
    if not ok:
        sys.exit(FIT_REPORT[-1])


# =============================================================================================
# A - WORKBENCH: the account's house system, extended. Cream, Helvetica Neue, one orange, an ink
# terminal. Editorial column: name, line, the window, the bullets. Borrowed from inspiration 04
# (mono eyebrow, one accent, page count) and the house decks; gives up surprise for continuity.
# =============================================================================================
A = dict(bg="#EDEAE3", ink="#1A1A18", soft="#3B3832", grey="#67625A", hair="#D2CEC4",
         accent="#B53A08", field="#FFFFFF", term="#1A1F26", term_text="#F2EEE7",
         term_mute="#C3C9D2", term_hair="#2E343F", ok="#7BC96F")
AM = 88


def a_chrome(n, eyebrow, save=False):
    if save:
        o = [bookmark(AM, 112, 36, A["accent"]),
             txt(AM + 46, 141, eyebrow.upper(), "menlo-b", 28, A["accent"], ls=5)]
    else:
        o = [rect(AM, 128, 46, 5, A["accent"]),
             txt(AM + 66, 141, eyebrow.upper(), "menlo-b", 26, A["grey"], ls=5)]
    o.append(rect(AM, 1224, W - 2 * AM, 2, A["hair"]))
    o.append(runs_txt(AM, 1282, [(NAME, "hn-bold", 32, A["ink"]), (HANDLE, "hn-med", 32, A["accent"])]))
    o.append(txt(W - AM, 1282, f"{n} / {N}", "menlo", 30, A["grey"], anchor="end"))
    return o


def a_cover():
    o = a_chrome(1, SAVE_CUE, save=True)
    col = W - 2 * AM
    l1, l2 = "Claude is not", "a chat box."
    size = 118
    # the strange detail: "a chat box." sits inside a drawn chat field (cursor + send button)
    while width(l2, "hn-bold", size) + 44 + 34 + 128 > col:
        size -= 2
    o.append(txt(AM, 316, l1, "hn-bold", size, A["ink"], ls=-2))
    fy, fh = 362, int(size * 1.32)
    fw = int(width(l2, "hn-bold", size) + 44 + 34 + 128)
    o.append(rect(AM, fy, fw, fh, A["field"], r=fh // 2, stroke=A["hair"], sw=3))
    base = fy + fh * 0.5 + size * 0.36
    o.append(txt(AM + 44, base, l2, "hn-bold", size, A["ink"], ls=-2))
    cx = AM + 44 + width(l2, "hn-bold", size) + 6
    o.append(rect(cx, fy + fh * 0.2, 7, fh * 0.6, A["accent"]))
    bx, by, br = AM + fw - fh / 2, fy + fh / 2, fh * 0.32
    o.append(f'<circle cx="{bx}" cy="{by}" r="{br}" fill="{A["ink"]}"/>')
    o.append(f'<path d="M{bx} {by + br*0.5} L{bx} {by - br*0.5} M{bx - br*0.42} {by - br*0.1} '
             f'L{bx} {by - br*0.52} L{bx + br*0.42} {by - br*0.1}" fill="none" stroke="#FFFFFF" '
             f'stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>')
    y = fy + fh + 92
    for ln in wrap(T1_SUB, "hn-med", 46, col, " [A cover sub]"):
        o.append(txt(AM, y, ln, "hn-med", 46, A["soft"]))
        y += 58
    y += 46
    rh = 70
    for i, it in enumerate(ITEMS):
        o.append(rect(AM, y, col, 2, A["hair"]))
        o.append(txt(AM, y + 48, f"0{i + 1}", "menlo-b", 30, A["accent"]))
        if width(it, "hn-med", 40) > col - 92:
            sys.exit("overflow: A cover item")
        o.append(txt(AM + 92, y + 49, it, "hn-med", 40, A["ink"]))
        y += rh
    if y > 1200:
        sys.exit(f"overflow: A cover list ends at {y}")
    return svg(o, A["bg"])


def a_feature():
    o = a_chrome(2, "feature 01")
    col = W - 2 * AM
    o.append(txt(AM, 286, S2["name"], "hn-bold", 112, A["ink"], ls=-2))
    y = 370
    lines = wrap(S2["line"], "hn-med", 46, col, " [A line]")
    fit_s3("a-workbench", "hn-med", 46, col, 2)
    for ln in lines:
        o.append(txt(AM, y, ln, "hn-med", 46, A["soft"]))
        y += 58
    y += 2 * 58 - len(lines) * 58 - 2    # the window sits at the same y whatever the line count
    t, th = terminal(AM, y, col, dict(bg=A["term"], hair=A["term_hair"], text=A["term_text"],
                                      mute=A["term_mute"], accent="#F08A4B", ok=A["ok"], tool="#F08A4B",
                                      mono="menlo", mono_b="menlo-b", size=34, label="$ claude",
                                      r=22, head_h=60, lh=1.58))
    o += t
    y += th + 72
    sizes, fonts = {"sans": 37, "mono": 32}, {"sans": "hn-med", "mono": "menlo-b"}
    for b in S2["bullets"]:
        o.append(rect(AM, y - 24, 16, 16, A["accent"]))
        for ln in wrap_runs(b, sizes, fonts, col - 44, " [A bullet]"):
            o.append(runs_txt(AM + 44, y, [(wd, fonts[r], sizes[r], A["ink"] if r == "sans" else A["accent"])
                                           for wd, r in ln]))
            y += 48
        y += 24
    if y - 24 > 1196:
        sys.exit(f"overflow: A bullets end at {y}")
    return svg(o, A["bg"])


# =============================================================================================
# B - POSTER: a signal-yellow field, Futura Condensed ExtraBold caps, one black. The feature number
# is the picture (a giant outline numeral), the terminal a hard black card. Borrowed from
# inspiration 01 and 06 (display type as the image, a tag-colour field); gives up calm for reach.
# =============================================================================================
B = dict(bg="#FFD43B", ink="#111111", soft="#2B2610", band="#111111", band_text="#FFFFFF",
         band_num="#FFD43B", term="#111111", term_text="#F5F1E6", term_mute="#D6D0BE", ok="#9BE27A")
BM = 80


def b_chrome(n):
    o = [rect(BM, 1228, W - 2 * BM, 5, B["ink"])]
    o.append(runs_txt(BM, 1288, [(NAME, "av-bold", 32, B["ink"]), (HANDLE, "av-med", 32, B["ink"])]))
    o.append(txt(W - BM, 1292, f"{n} / {N}", "fut", 44, B["ink"], anchor="end", ls=1))
    return o


def b_cover():
    o = b_chrome(1)
    col = W - 2 * BM
    o.append(bookmark(BM, 90, 36, B["ink"]))
    o.append(txt(BM + 46, 119, SAVE_CUE.upper(), "av-bold", 28, B["ink"], ls=6))
    size = 172
    l1, l2, l3 = "CLAUDE IS", "NOT A", "CHAT BOX."
    pad = 34
    while width(l3, "fut", size) + 2 * pad + 12 > col:
        size -= 2
    o.append(txt(BM - 4, 300, l1, "fut", size, B["ink"]))
    o.append(txt(BM - 4, 300 + int(size * 0.92), l2, "fut", size, B["ink"]))
    # the strange detail: CHAT BOX. inside a speech-bubble outline
    by = 300 + int(size * 0.92) + 44
    bw, bh = width(l3, "fut", size) + 2 * pad, int(size * 1.06)
    o.append(f'<path d="M{BM + 36} {by + bh} L{BM + 30} {by + bh + 54} L{BM + 104} {by + bh}" '
             f'fill="{B["ink"]}"/>')
    o.append(rect(BM, by, bw, bh, B["ink"], r=34))
    o.append(txt(BM + pad, by + bh * 0.5 + size * 0.36, l3, "fut", size, B["bg"]))
    y = by + bh + 118
    for ln in wrap(T1_SUB, "av-demi", 44, col, " [B cover sub]"):
        o.append(txt(BM, y, ln, "av-demi", 44, B["ink"]))
        y += 56
    y += 14
    band_top = y
    rows, rh = 3, 66
    o.append(rect(0, band_top, W, rows * rh + 52, B["band"]))
    # left column holds the short names, the right one the long bonus name: one size for all six
    o.append(rect(BM + 356 - 22, band_top + 34, 2, rows * rh - 16, "#3A3A3A"))
    colx = [BM, BM + 356]
    avail = [356 - 66 - 20, W - 2 * BM - 356 - 66]
    for i, it in enumerate(ITEMS):
        c, r = i // 3, i % 3
        yy = band_top + 30 + r * rh + 44
        o.append(txt(colx[c], yy, f"0{i + 1}", "fut", 40, B["band_num"]))
        if width(it, "av-demi", 33) > avail[c]:
            sys.exit(f"overflow: B cover item '{it}' ({width(it, 'av-demi', 34):.0f} > {avail[c]})")
        o.append(txt(colx[c] + 66, yy, it, "av-demi", 33, B["band_text"]))
    if band_top + rows * rh + 52 > 1200:
        sys.exit(f"overflow: B band ends at {band_top + rows * rh + 52}")
    return svg(o, B["bg"])


def b_feature():
    o = b_chrome(2)
    col = W - 2 * BM
    # the giant outline numeral is the progress indicator and the picture
    # the feature number is the picture: solid, top-left, its label set on its baseline
    o.append(txt(BM - 6, 196, "01", "fut", 150, B["ink"]))
    o.append(txt(BM + width("01", "fut", 150) + 18, 196, "FEATURE", "av-bold", 28, B["ink"], ls=6))
    name = S2["name"].upper()
    size = 150
    while width(name, "fut", size) > col:
        size -= 2
    o.append(txt(BM - 4, 360, name, "fut", size, B["ink"]))
    y = 432
    lines = wrap(S2["line"], "av-demi", 44, col, " [B line]")
    fit_s3("b-poster", "av-demi", 44, col, 2)
    for ln in lines:
        o.append(txt(BM, y, ln, "av-demi", 44, B["ink"]))
        y += 56
    y += 2 * 56 - len(lines) * 56 - 6
    t, th = terminal(BM, y, col, dict(bg=B["term"], hair="#2C2C2C", text=B["term_text"], mute=B["term_mute"],
                                      accent=B["bg"], ok=B["ok"], tool=B["bg"], mono="menlo",
                                      mono_b="menlo-b", size=34, label="$ claude", r=0, head_h=0, lh=1.62))
    o += t
    y += th + 64
    sizes, fonts = {"sans": 37, "mono": 33}, {"sans": "av-med", "mono": "menlo-b"}
    for b in S2["bullets"]:
        o.append(rect(BM, y - 25, 18, 18, B["ink"]))
        for ln in wrap_runs(b, sizes, fonts, col - 46, " [B bullet]"):
            o.append(runs_txt(BM + 46, y, [(wd, fonts[r], sizes[r], B["ink"]) for wd, r in ln]))
            y += 47
        y += 20
    if y - 20 > 1196:
        sys.exit(f"overflow: B bullets end at {y}")
    return svg(o, B["bg"])


# =============================================================================================
# C - EDITOR: every slide is a markdown file open in an editor. Line gutter, one tab per slide
# (the file name is the feature), the terminal docked under the file, an amber status bar carrying
# the footer. Space Mono for the file's syntax, Avenir Next for its prose. Borrowed from
# inspiration 05 (a UI frame doing the explaining) and 07 (contents as a list); gives up warmth.
# =============================================================================================
C = dict(bg="#17181B", bar="#0E0F11", tab="#17181B", gutter="#6A6E78", text="#ECEAE4", soft="#C9C6BE",
         mute="#B4B6BC", accent="#F5A524", ok="#7FD68B", hair="#2A2C31", term="#0E0F11")
GX, CX = 92, 132           # gutter right edge, content left edge
CR = W - 48                # content right edge
TAB_H, STATUS_Y = 92, 1262


def c_chrome(n, fname, save=False):
    o = [rect(0, 0, W, TAB_H, C["bar"])]
    tw = width(fname, "sm", 30) + 2 * 40
    o.append(rect(0, 0, tw, TAB_H, C["tab"]))
    o.append(rect(0, 0, tw, 5, C["accent"]))
    o.append(txt(40, 58, fname, "sm", 30, C["text"]))
    if save:
        lw = width(SAVE_CUE, "sm-b", 28)
        o.append(txt(W - 40, 58, SAVE_CUE, "sm-b", 28, C["accent"], anchor="end"))
        o.append(bookmark(W - 40 - lw - 40, 30, 32, C["accent"]))
    o.append(rect(0, STATUS_Y, W, H - STATUS_Y, C["accent"]))
    o.append(runs_txt(40, STATUS_Y + 56, [(NAME, "sm-b", 30, C["bar"]), (HANDLE, "sm", 30, C["bar"])]))
    o.append(txt(W - 40, STATUS_Y + 56, f"{n} / {N}", "sm-b", 30, C["bar"], anchor="end"))
    return o


def gut(o, num, y):
    o.append(txt(GX, y, str(num), "sm", 26, C["gutter"], anchor="end"))


def c_cover():
    o = c_chrome(1, "README.md", save=True)
    col = CR - CX
    size = 84
    hw = width("# ", "sm-b", size)
    while width("# Claude is not", "sm-b", size) > col:
        size -= 2
    ln, y = 1, 250
    gut(o, ln, y)
    o.append(txt(CX, y, "#", "sm-b", size, C["accent"]))
    o.append(txt(CX + hw, y, "Claude is not", "sm-b", size, C["text"]))
    y += int(size * 1.18)          # soft-wrapped heading: no new line number
    o.append(txt(CX + hw, y, "a chat box.", "sm-b", size, C["text"]))
    ln += 1; y += 72; gut(o, ln, y)
    ln += 1; y += 64; gut(o, ln, y)
    o.append(rect(CX, y - 40, 6, 2 * 56 - 4, C["accent"]))
    for i, l in enumerate(wrap(T1_SUB, "av-med", 44, col - 34, " [C cover sub]")):
        o.append(txt(CX + 34, y + i * 56, l, "av-med", 44, C["soft"]))
    y += 56
    ln += 1; y += 70; gut(o, ln, y)
    for i, it in enumerate(ITEMS):
        ln += 1; y += 74; gut(o, ln, y)
        num = f"{i + 1}."
        o.append(txt(CX, y, num, "sm-b", 36, C["accent"]))
        if width(it, "av-demi", 40) > col - 64:
            sys.exit("overflow: C cover item")
        o.append(txt(CX + 64, y, it, "av-demi", 40, C["text"]))
    # an empty last line with the cursor on it: the file is yours to continue
    ln += 1; y += 64; gut(o, ln, y)
    o.append(rect(CX, y - 34, 20, 42, C["accent"]))
    if y > STATUS_Y - 40:
        sys.exit(f"overflow: C cover ends at {y}")
    return svg(o, C["bg"])


def c_feature():
    o = c_chrome(2, "01-claude-code.md")
    col = CR - CX
    ln, y = 1, 206
    size = 80
    hw = width("# ", "sm-b", size)
    gut(o, ln, y)
    o.append(txt(CX, y, "#", "sm-b", size, C["accent"]))
    o.append(txt(CX + hw, y, S2["name"], "sm-b", size, C["text"]))
    ln += 1; y += 64; gut(o, ln, y)
    ln += 1; y += 70; gut(o, ln, y)
    lines = wrap(S2["line"], "av-med", 44, col - 34, " [C line]")
    fit_s3("c-editor", "av-med", 44, col - 34, 2)
    o.append(rect(CX, y - 40, 6, len(lines) * 56 - 4, C["accent"]))
    for i, l in enumerate(lines):
        o.append(txt(CX + 34, y + i * 56, l, "av-med", 44, C["text"]))
    y += (len(lines) - 1) * 56
    ln += 1; y += 64; gut(o, ln, y)
    sizes, fonts = {"sans": 37, "mono": 32}, {"sans": "av-med", "mono": "sm-b"}
    for b in S2["bullets"]:
        ln += 1; y += 62; gut(o, ln, y)
        o.append(txt(CX, y, "-", "sm-b", 36, C["accent"]))
        for k, l in enumerate(wrap_runs(b, sizes, fonts, col - 46, " [C bullet]")):
            if k:
                y += 48
            o.append(runs_txt(CX + 46, y, [(wd, fonts[r], sizes[r], C["soft"] if r == "sans" else C["accent"])
                                           for wd, r in l]))
    # the terminal, docked under the file the way an editor docks it: full width, its own tab
    t_y = y + 64
    t, th = terminal(0, t_y, W, dict(bg=C["term"], hair=C["hair"], text=C["text"], mute=C["mute"],
                                     accent=C["accent"], ok=C["ok"], tool=C["accent"], mono="sm",
                                     mono_b="sm-b", size=31, label="TERMINAL", r=0, head_h=62, pad_x=CX))
    o.append(rect(0, t_y, W, STATUS_Y - t_y, C["term"]))
    o += t
    o.append(rect(0, t_y, W, 2, C["hair"]))
    o.append(rect(CX - 0, t_y + 58, width("TERMINAL", "sm", 24) + 4, 4, C["accent"]))
    if t_y + th > STATUS_Y:
        sys.exit(f"overflow: C terminal ends at {t_y + th}, status bar at {STATUS_Y}")
    return svg(o, C["bg"])


DIRECTIONS = {
    "a-workbench": (a_cover, a_feature),
    "b-poster": (b_cover, b_feature),
    "c-editor": (c_cover, c_feature),
}


def main():
    os.makedirs(SVG_OUT, exist_ok=True)
    only = sys.argv[1:] or list(DIRECTIONS)
    for d in only:
        cover, feat = DIRECTIONS[d]
        for fn, slug in ((cover, "1-cover"), (feat, "2-claude-code")):
            s = os.path.join(SVG_OUT, f"{d}-{slug}.svg")
            p = os.path.join(OUT, f"{d}-{slug}.png")
            with open(s, "w") as f:
                f.write(fn())
            subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), s, "-o", p], check=True)
            print(p)
    print("\n".join(FIT_REPORT))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Round 3: the full carousel in direction B (poster), 7 slides at 1080x1350, plus the PDF LinkedIn takes.

Altaf picked B on 2026-11-27 and the TeachMeBro purple and white for it. B's layout, type and
hierarchy stay: Futura Condensed ExtraBold caps as the image, Avenir Next for reading, one deep UI
frame per feature that shows the feature working. Every colour lives in PALETTES; add a palette with
the same keys and `--palette <name>` re-renders every slide in it.

    python3 deck-r3.py                       # 7 PNGs + claude-is-not-a-chat-box.pdf in exports/round-3/
    python3 deck-r3.py --palette <name>      # the same deck in another palette (files get a -<name> suffix)
    DECK_OUT=/some/dir python3 deck-r3.py    # write somewhere else (palette trials)

Every word comes from 02-carousel-copy.md with the round-1 fact-check wording (04-fact-check.md).
The UI frames are a visual device (a task, a panel, a list), not claims. Text is measured with
ImageMagick against the real font; a line that overflows its box stops the build.
"""
import functools
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("DECK_OUT") or os.path.join(HERE, "exports", "round-3")
SVG_OUT = os.path.join(OUT, "svg")
W, H = 1080, 1350
M = 80                       # page margin
COL = W - 2 * M
N = 7
NAME, HANDLE = "Altaf Shaikh", "@teachmebro"

# ---- palette: the ONLY place colour is set. Every key is used; a new palette sets them all. -----
# The TeachMeBro theme (Altaf, 2026-11-27: "purple and white, the TeachMeBro theme colours").
# No brand palette is written down anywhere in content-factory or the lab's knowledge; the purple
# is the one TeachMeBro posts already use most, #7C3AED (gen-ai-roadmap-20260614, the best
# performer at 7.69%, plus fable5-hybrid-orchestration and joke-on-say-the-word). The deep purple
# and the light tint are its own family (violet 950 and 300), so the system reads as two colours:
# purple and white. Recorded for reuse in teachmebro-theme.md beside this script.
#   bg/grid           the purple field and its faint grid     ink/soft  white type, its tint (handle)
#   accent/on_accent  the cover's CHAT BOX. bubble (white) and its type (purple)
#   key/key_bg        key words in a slide's one line: purple type on a white marker box
#   now/past/track    progress: this slide, read, unread       rule/bullet  footer rule, bullet squares
#   pill_bg/pill_text the FEATURE nn tag; bonus_bg/bonus_text the BONUS tag
#   band/band_text/band_num  the cover's index band (deep purple)
#   f_*               inside the UI frames: deep purple screens  card*/bar*: the light panel in a frame
#   ok                success marks in a frame (white: the tick shape carries the meaning)
TEACHMEBRO = dict(
    bg="#7C3AED", grid="#8445EF", ink="#FFFFFF", soft="#EDE7FF",
    accent="#FFFFFF", on_accent="#7C3AED", key="#7C3AED", key_bg="#FFFFFF",
    now="#FFFFFF", past="#A27CF3", track="#6527D6", rule="#FFFFFF", bullet="#FFFFFF",
    pill_bg="#FFFFFF", pill_text="#7C3AED", bonus_bg="#2E1065", bonus_text="#FFFFFF",
    band="#2E1065", band_text="#FFFFFF", band_num="#C4B5FD",
    f_bg="#2E1065", f_stroke="#2E1065", f_hair="#4A2390", f_raise="#3D1A7A",
    f_text="#FFFFFF", f_mute="#C4B5FD", f_dot="#C4B5FD", f_accent="#C4B5FD", f_on_accent="#2E1065",
    card="#FFFFFF", card_ink="#2E1065", card_mute="#6D5BA8", bar="#C4B5FD", bar_hi="#7C3AED",
    ok="#FFFFFF")
PALETTES = {"teachmebro": TEACHMEBRO}
CHOSEN = "teachmebro"
P = dict(PALETTES[CHOSEN])

# ---- copy ---------------------------------------------------------------------------------------
TITLE = ("CLAUDE IS", "NOT A", "CHAT BOX.")
SUB = "6 features every developer should learn before 2026 ends"
SAVE_CUE = "save for later"
EDITION = "2026 EDITION"
COVER_ITEMS = ["Claude Code", "Artifacts", "Scheduled tasks", "Connectors", "Plugins",
               "Background subagents"]

SLIDES = [
    dict(slug="2-claude-code", tag="FEATURE 01", name=["CLAUDE CODE"],
         line="One session reads the code, runs it and [checks the page].",
         bullets=["Terminal, VS Code, JetBrains, desktop and web",
                  "Connect Chrome and it checks the page it built",
                  "Context, connectors and background jobs in the same app"],
         frame="code"),
    dict(slug="3-artifacts", tag="FEATURE 02", name=["ARTIFACTS"],
         line="Ask for [a thing, not an answer.] It opens beside the chat.",
         bullets=["Docs, diagrams, dashboards, small working tools",
                  "Private until you share it",
                  "Some can call Claude themselves"],
         frame="artifact"),
    dict(slug="4-scheduled-tasks", tag="FEATURE 03", name=["SCHEDULED", "TASKS"],
         line="A prompt plus a trigger. It [runs in the cloud.]",
         bullets=["Close the laptop, it keeps going",
                  "Formerly “routines”, now a research preview"],
         frame="schedule"),
    dict(slug="5-connectors", tag="FEATURE 04", name=["CONNECTORS"],
         line="Your tools, [wired into Claude.]",
         bullets=["Built on MCP, from the Connectors directory",
                  "Add one in Claude, it shows up in Claude Code",
                  "Works on web, desktop and mobile"],
         frame="connectors"),
    dict(slug="6-plugins", tag="FEATURE 05", name=["PLUGINS"],
         line="Your whole setup in [one install.]",
         bullets=["Install from a marketplace with /plugin",
                  "Share the same setup with your team"],
         frame="plugin"),
    dict(slug="7-background-subagents", tag="BONUS", name=["BACKGROUND", "SUBAGENTS"],
         line="A helper session inside yours. Hand it a long task, [it reports back.]",
         bullets=["Its own context window, so yours stays clean",
                  "No worktrees to manage by default"],
         frame="subagent"),
]

# ---- fonts: key -> (ImageMagick name or file for measuring, svg family, weight, stretch) --------
FONTS = {
    "fut": ("Futura-Condensed-ExtraBold", "Futura", 800, "condensed"),
    "av-bold": ("Avenir-Next-Bold", "Avenir Next", 700, "normal"),
    "av-demi": ("Avenir-Next-Demi-Bold", "Avenir Next", 600, "normal"),
    "av-med": ("Avenir-Next-Medium", "Avenir Next", 500, "normal"),
    "menlo": ("Menlo-Regular", "Menlo", 400, "normal"),
    "menlo-b": ("Menlo-Bold", "Menlo", 700, "normal"),
}
# the type scale (px on the 1080 canvas; /3 for a 360 phone feed)
NAME_SIZE = 136
LINE_SIZE, LINE_LH = 42, 62
BUL_SIZE, BUL_LH, BUL_GAP = 36, 46, 18
FOOT_Y = 1228


@functools.lru_cache(maxsize=None)
def width(text, font, size):
    """Advance width in px, measured by ImageMagick with the real font (+3% for pango rounding)."""
    if not text:
        return 0
    core = text.strip(" ") or "x"
    if core[:1] == "@":
        core = "\\" + core
    out = subprocess.run(["magick", "-font", FONTS[font][0], "-pointsize", str(size),
                          "label:" + core, "-format", "%w", "info:"],
                         capture_output=True, text=True, check=True).stdout
    lead = len(text) - len(text.lstrip(" "))
    trail = len(text) - len(text.rstrip(" "))
    return int(out.strip()) * 1.03 + (lead + trail) * size * 0.28


def wx(text, font, size):
    """Width without the safety margin: for placing, not for fitting."""
    return width(text, font, size) / 1.03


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
    # no single-word last line (a widow) when the text runs to two lines or more
    if len(lines) > 1 and " " not in lines[-1]:
        head = lines[-2].rsplit(" ", 1)
        if len(head) == 2 and width(head[1] + " " + lines[-1], font, size) <= maxw:
            lines[-2], lines[-1] = head[0], head[1] + " " + lines[-1]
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


def txt(x, y, s, font, size, fill, anchor="start", ls=None):
    a = f'x="{x:.1f}" y="{y:.1f}" {fattr(font, size)} fill="{fill}"'
    if anchor != "start":
        a += f' text-anchor="{anchor}"'
    if ls is not None:
        a += f' letter-spacing="{ls}"'
    return f'<text {a} xml:space="preserve">{esc(s)}</text>'


def runs(x, y, parts):
    """parts: [(text, font, size, fill)] laid inline from x, no added spaces."""
    sp = "".join(f'<tspan {fattr(f, s)} fill="{c}">{esc(t)}</tspan>' for t, f, s, c in parts)
    return f'<text x="{x:.1f}" y="{y:.1f}" xml:space="preserve">{sp}</text>'


def rect(x, y, w, h, fill, r=0, stroke=None, sw=0):
    a = f'x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}"'
    if r:
        a += f' rx="{r}"'
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{sw}"'
    return f'<rect {a}/>'


def tick(x, y, s, color, sw=None):
    """A drawn tick, (x, y) the left of its baseline box, s its size."""
    sw = sw or max(3, s * 0.16)
    return (f'<path d="M{x:.1f} {y - s*0.45:.1f} L{x + s*0.36:.1f} {y - s*0.08:.1f} '
            f'L{x + s:.1f} {y - s*0.85:.1f}" fill="none" stroke="{color}" stroke-width="{sw:.1f}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def bookmark(x, y, h, color):
    w = h * 0.72
    return f'<path d="M{x} {y} H{x + w} V{y + h} L{x + w/2} {y + h*0.72} L{x} {y + h} Z" fill="{color}"/>'


def arrow_circle(cx, cy, r, color):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="4"/>'
            f'<path d="M{cx - r*0.42} {cy} H{cx + r*0.4} M{cx + r*0.08} {cy - r*0.32} L{cx + r*0.42} {cy} '
            f'L{cx + r*0.08} {cy + r*0.32}" fill="none" stroke="{color}" stroke-width="4" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def page(body, title):
    bg = [f'<rect width="{W}" height="{H}" fill="{P["bg"]}"/>']
    if P["grid"]:
        bg.insert(0, '<defs><pattern id="g" width="54" height="54" patternUnits="userSpaceOnUse">'
                     f'<path d="M54 0 H0 V54" fill="none" stroke="{P["grid"]}" stroke-width="1.5"/>'
                     '</pattern></defs>')
        bg.append(f'<rect width="{W}" height="{H}" fill="url(#g)"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<title>{esc(title)}</title>' + "".join(bg) + "\n".join(body) + "</svg>")


# ---- chrome: progress (top), footer (bottom); identical on every slide ------------------------
def chrome(n):
    o = []
    gap = 10
    seg = (COL - gap * (N - 1)) / N
    for i in range(N):
        fill = P["now"] if i == n - 1 else (P["past"] if i < n - 1 else P["track"])
        o.append(rect(M + i * (seg + gap), 44, seg, 8, fill, r=4))
    o.append(rect(M, FOOT_Y, COL, 3, P["rule"]))
    o.append(runs(M, 1290, [(NAME, "av-bold", 32, P["ink"]), ("  " + HANDLE, "av-med", 32, P["soft"])]))
    if n < N:
        o.append(arrow_circle(W - M - 30, 1278, 30, P["ink"]))
        o.append(txt(W - M - 84, 1294, f"{n} / {N}", "fut", 44, P["ink"], anchor="end", ls=1))
    else:
        o.append(bookmark(W - M - 30, 1252, 44, P["ink"]))
        o.append(txt(W - M - 50, 1290, "SAVE IT", "av-bold", 28, P["ink"], anchor="end", ls=4))
        o.append(txt(W - M - 50 - width("SAVE IT", "av-bold", 28) - 44, 1294, f"{n} / {N}", "fut", 44,
                     P["ink"], anchor="end", ls=1))
    return o


def pill(x, y, label, fill, color, size=26, h=52, ls=5):
    w = width(label, "av-bold", size) + len(label) * ls + 2 * 26
    return [rect(x, y, w, h, fill, r=h / 2),
            txt(x + 26, y + h / 2 + size * 0.36, label, "av-bold", size, color, ls=ls)], w


# ---- cover ---------------------------------------------------------------------------------------
def cover():
    o = chrome(1)
    o.append(bookmark(M, 96, 36, P["ink"]))
    o.append(txt(M + 46, 125, SAVE_CUE.upper(), "av-bold", 28, P["ink"], ls=6))
    ew = width(EDITION, "av-bold", 24) + len(EDITION) * 4 + 52
    p_, _ = pill(W - M - ew, 92, EDITION, P["pill_bg"], P["pill_text"], size=24, h=46, ls=4)
    o += p_
    size, pad = 176, 36
    while width(TITLE[2], "fut", size) + 2 * pad + 12 > COL:
        size -= 2
    y1 = 306
    o.append(txt(M - 4, y1, TITLE[0], "fut", size, P["ink"]))
    o.append(txt(M - 4, y1 + int(size * 0.92), TITLE[1], "fut", size, P["ink"]))
    # the strange detail (kept from B): CHAT BOX. set inside a speech bubble
    by = y1 + int(size * 0.92) + 46
    bw, bh = width(TITLE[2], "fut", size) + 2 * pad, int(size * 1.06)
    o.append(f'<path d="M{M + 40} {by + bh - 2} L{M + 32} {by + bh + 56} L{M + 112} {by + bh - 2}" '
             f'fill="{P["accent"]}"/>')
    o.append(rect(M, by, bw, bh, P["accent"], r=34))
    o.append(txt(M + pad, by + bh * 0.5 + size * 0.36, TITLE[2], "fut", size, P["on_accent"]))
    y = by + bh + 112
    for ln in wrap(SUB, "av-demi", 46, COL, " [cover sub]"):
        o.append(txt(M, y, ln, "av-demi", 46, P["ink"]))
        y += 58
    band_top = y + 14
    rows, rh, top_pad = 3, 68, 30
    band_h = rows * rh + top_pad * 2 - 8
    if band_top + band_h > FOOT_Y - 30:
        sys.exit(f"overflow: cover band ends at {band_top + band_h}")
    o.append(rect(0, band_top, W, band_h, P["band"]))
    split = 400
    o.append(rect(M + split - 26, band_top + top_pad + 4, 2, rows * rh - 22, P["f_hair"]))
    colx = [M, M + split]
    avail = [split - 66 - 36, COL - split - 66]
    for i, it in enumerate(COVER_ITEMS):
        c, r = i // 3, i % 3
        yy = band_top + top_pad + r * rh + 40
        num = f"0{i + 1}" if i < 5 else "+1"
        o.append(txt(colx[c], yy, num, "fut", 42, P["band_num"]))
        if width(it, "av-demi", 36) > avail[c]:
            sys.exit(f"overflow: cover item '{it}' ({width(it, 'av-demi', 36):.0f} > {avail[c]})")
        o.append(txt(colx[c] + 66, yy, it, "av-demi", 36, P["band_text"]))
    return page(o, "Claude is not a chat box.")


# ---- the UI frame: a dark card with a header label; body drawn by one function per feature -----
def frame(x, y, w, h, label, right=None):
    o = [rect(x, y, w, h, P["f_bg"], r=24, stroke=P["f_stroke"], sw=2), rect(x, y + 64, w, 2, P["f_hair"]),
         txt(x + 34, y + 43, label, "menlo", 26, P["f_mute"])]
    if right:
        o.append(txt(x + w - 34, y + 43, right, "menlo-b", 26, P["f_accent"], anchor="end"))
    return o, (x + 34, y + 66, w - 68, h - 66)


def centre(box, content_h, where):
    bx, by, bw, bh = box
    if content_h > bh - 40:
        sys.exit(f"overflow: frame '{where}' needs {content_h + 40}px, has {bh}")
    return by + (bh - content_h) / 2


def code_rows(x, y, rows, size=32, lh=52):
    """rows: list of ('prompt'|'tool'|'ok'|'note', a, b)."""
    o = []
    for kind, a, b in rows:
        if kind == "prompt":
            o.append(runs(x, y, [("> ", "menlo-b", size, P["f_accent"]), (a, "menlo", size, P["f_text"])]))
        elif kind == "tool":
            o.append(f'<circle cx="{x + size*0.28:.1f}" cy="{y - size*0.34:.1f}" r="{size*0.2:.1f}" fill="{P["f_dot"]}"/>')
            o.append(runs(x + size * 0.95, y, [(a, "menlo-b", size, P["f_text"]), (f"({b})", "menlo", size, P["f_mute"])]))
        elif kind == "ok":
            o.append(tick(x + 1, y - size * 0.02, size * 0.56, P["ok"]))
            o.append(txt(x + size * 0.95, y, a, "menlo-b", size, P["ok"]))
        if kind != "ok" and width(("> " if kind == "prompt" else "    ") + a + (f"({b})" if b else ""),
                                  "menlo", size) > 900:
            sys.exit("overflow: code row")
        y += lh
    return o


def f_code(x, y, w, h):
    o, box = frame(x, y, w, h, "$ claude")
    rows = [("prompt", "fix the failing signup test", None), ("tool", "Read", "src/signup.ts"),
            ("tool", "Edit", "src/signup.ts"), ("tool", "Bash", "npm test"), ("ok", "tests passed", None)]
    top = centre(box, 4 * 52 + 32, "code")
    o += code_rows(box[0], top + 26, rows)
    return o


def f_artifact(x, y, w, h):
    o, (bx, by, bw, bh) = frame(x, y, w, h, "chat", right="artifact")
    left_w = 318
    # the split, as the app draws it: chat on the left, the artifact open beside it
    o.append(rect(x + 34 + left_w + 22, y + 66, 2, h - 66, P["f_hair"]))
    lines = wrap("Build me a signup dashboard", "av-med", 30, left_w - 48)
    ph = len(lines) * 40 + 36
    content = ph + 30 + 2 * 38
    top = centre((bx, by, bw, bh), max(content, 300), "artifact")
    o.append(rect(bx + 18, top, left_w - 18, ph, P["f_raise"], r=20))
    for i, ln in enumerate(lines):
        o.append(txt(bx + 42, top + 18 + 30 + i * 40, ln, "av-med", 30, P["f_text"]))
    ry = top + ph + 30 + 30
    for i, ln in enumerate(wrap("Here it is, open on the right.", "av-med", 28, left_w - 10)):
        o.append(txt(bx + 4, ry + i * 38, ln, "av-med", 28, P["f_mute"]))
    # the artifact panel: a light card holding the thing that was asked for
    px, pw = bx + left_w + 50, bw - left_w - 50
    py, phh = by + 24, bh - 48
    o.append(rect(px, py, pw, phh, P["card"], r=18))
    o.append(txt(px + 28, py + 52, "Signups", "av-bold", 32, P["card_ink"]))
    o.append(txt(px + 28, py + 88, "this week", "av-med", 26, P["card_mute"]))
    # a bar chart: shape only, no values
    bars = [0.38, 0.52, 0.45, 0.7, 0.62, 0.86, 0.78]
    chart_top, chart_bot = py + 118, py + phh - 96
    bw_ = (pw - 56 - 6 * 14) / 7
    for i, v in enumerate(bars):
        hh = (chart_bot - chart_top) * v
        o.append(rect(px + 28 + i * (bw_ + 14), chart_bot - hh, bw_, hh,
                      P["bar_hi"] if i == 5 else P["bar"], r=5))
    o.append(rect(px + 28, chart_bot + 2, pw - 56, 2, P["card_mute"]))
    # private until shared
    o.append(rect(px + 28, py + phh - 70, 132, 48, "none", r=24, stroke=P["card_mute"], sw=2.5))
    o.append(txt(px + 28 + 66, py + phh - 37, "Private", "av-demi", 24, P["card_ink"], anchor="middle"))
    sw_ = 120
    o.append(rect(px + pw - 28 - sw_, py + phh - 70, sw_, 48, P["card_ink"], r=24))
    o.append(txt(px + pw - 28 - sw_ / 2, py + phh - 37, "Share", "av-bold", 24, P["card"], anchor="middle"))
    return o


def chip(x, y, label, on, size=28, h=54):
    w = width(label, "av-demi", size) + 48
    if on:
        return [rect(x, y, w, h, P["f_accent"], r=h / 2),
                txt(x + 24, y + h / 2 + size * 0.36, label, "av-demi", size, P["f_on_accent"])], w
    return [rect(x, y, w, h, "none", r=h / 2, stroke=P["f_mute"], sw=2.5),
            txt(x + 24, y + h / 2 + size * 0.36, label, "av-demi", size, P["f_text"])], w


def f_schedule(x, y, w, h):
    o, (bx, by, bw, bh) = frame(x, y, w, h, "new scheduled task")
    content = 40 + 40 + 30 + 54 + 44 + 2 + 30 + 40
    top = centre((bx, by, bw, bh), content, "schedule")
    yy = top + 36
    o.append(txt(bx, yy, "Triage new issues", "av-bold", 36, P["f_text"]))
    yy += 54
    o.append(txt(bx, yy, "TRIGGER", "menlo-b", 26, P["f_mute"], ls=3))
    yy += 20
    cx = bx
    for label, on in (("Schedule", True), ("API call", False), ("GitHub event", False)):
        c, cw = chip(cx, yy, label, on)
        o += c
        cx += cw + 16
    if cx - 16 > bx + bw:
        sys.exit("overflow: schedule chips")
    yy += 54 + 40
    o.append(rect(bx, yy - 8, bw, 2, P["f_hair"]))
    yy += 44
    o.append(runs(bx, yy, [("Every weekday ", "av-med", 30, P["f_mute"]), ("09:00", "menlo-b", 30, P["f_text"])]))
    o.append(f'<circle cx="{bx + bw - width("Active", "av-demi", 30) - 24:.1f}" cy="{yy - 10}" r="9" fill="{P["ok"]}"/>')
    o.append(txt(bx + bw, yy, "Active", "av-demi", 30, P["ok"], anchor="end"))
    return o


def toggle(x, y, on):
    w, h = 76, 42
    o = [rect(x, y, w, h, P["ok"] if on else P["f_hair"], r=h / 2)]
    kx = x + w - h / 2 if on else x + h / 2
    o.append(f'<circle cx="{kx}" cy="{y + h/2}" r="{h/2 - 6}" fill="{P["f_bg"] if on else P["f_mute"]}"/>')
    return o


def f_connectors(x, y, w, h):
    o, (bx, by, bw, bh) = frame(x, y, w, h, "connectors", right="+ add")
    rows = [("Issue tracker", True), ("Team chat", True), ("Wiki", True), ("Database", False)]
    rh = 72
    n_rows = len(rows)
    while n_rows * rh > bh - 40 and n_rows > 2:
        n_rows -= 1
    top = centre((bx, by, bw, bh), n_rows * rh, "connectors")
    for i, (label, on) in enumerate(rows[:n_rows]):
        yy = top + i * rh
        if i:
            o.append(rect(bx, yy, bw, 2, P["f_hair"]))
        # a generic tile: the tool's initial, no logos
        o.append(rect(bx, yy + 13, 46, 46, P["f_raise"], r=10))
        o.append(txt(bx + 23, yy + 46, label[0], "av-bold", 28, P["f_mute"], anchor="middle"))
        o.append(txt(bx + 70, yy + 48, label, "av-demi", 34, P["f_text"]))
        o += toggle(bx + bw - 76, yy + 15, on)
    return o


def f_plugin(x, y, w, h):
    o, (bx, by, bw, bh) = frame(x, y, w, h, "/plugin")
    content = 48 + 96 + 22 + 72 + 60
    top = centre((bx, by, bw, bh), content, "plugin")
    yy = top + 40
    o.append(rect(bx, yy - 40, 48, 48, P["f_accent"], r=10))
    o.append(f'<path d="M{bx + 24} {yy - 30} V{yy - 2} M{bx + 10} {yy - 16} H{bx + 38}" stroke="{P["f_bg"]}" stroke-width="6" stroke-linecap="round"/>')
    o.append(txt(bx + 70, yy - 4, "team-setup", "menlo-b", 34, P["f_text"]))
    bw_ = width("Install", "av-bold", 28) + 56
    o.append(rect(bx + bw - bw_, yy - 46, bw_, 56, P["f_accent"], r=28))
    o.append(txt(bx + bw - bw_ / 2, yy - 8, "Install", "av-bold", 28, P["f_on_accent"], anchor="middle"))
    o.append(txt(bx + 70, yy + 34, "from your team marketplace", "av-med", 28, P["f_mute"]))
    yy += 96
    o.append(txt(bx, yy, "ONE INSTALL BUNDLES", "menlo-b", 26, P["f_mute"], ls=3))
    yy += 22
    items = ["Skills", "Subagents", "Hooks", "MCP servers"]
    cw = (bw - 20) / 2
    for i, it in enumerate(items):
        cx, cy = bx + (i % 2) * (cw + 20), yy + (i // 2) * 72
        o.append(rect(cx, cy, cw, 60, P["f_raise"], r=14))
        o.append(tick(cx + 22, cy + 42, 26, P["ok"]))
        o.append(txt(cx + 64, cy + 42, it, "av-demi", 32, P["f_text"]))
    return o


def f_subagent(x, y, w, h):
    o, (bx, by, bw, bh) = frame(x, y, w, h, "your session")
    size, lh = 30, 48
    content = 2 * lh + 18 + 3 * lh + 10
    top = centre((bx, by, bw, bh), content, "subagent")
    yy = top + 26
    o += code_rows(bx, yy, [("prompt", "redesign the checkout page", None),
                            ("tool", "Edit", "checkout.tsx")], size=size, lh=lh)
    # the nested idea: a helper session drawn inside the main one, indented, its own rail
    ny = yy + 2 * lh - 12
    nx = bx + 30
    nh = 3 * lh + 6
    o.append(rect(nx, ny - 10, bw - 30, nh, P["f_raise"], r=14))
    o.append(rect(nx, ny - 10, 6, nh, P["f_accent"], r=3))
    o.append(txt(nx + 28, ny + 30, "background subagent", "menlo-b", 26, P["f_accent"]))
    o += code_rows(nx + 28, ny + 30 + lh, [("tool", "Read", "tests/"), ("ok", "done, report sent back", None)],
                   size=size, lh=lh)
    return o


# body height each frame needs (its content plus nothing); the frame adds header + 44 px each side
BODY = dict(code=240, artifact=330, schedule=276, connectors=288, plugin=300, subagent=268)
FRAMES = dict(code=f_code, artifact=f_artifact, schedule=f_schedule, connectors=f_connectors,
              plugin=f_plugin, subagent=f_subagent)


# ---- an inner slide: tag, name, one line, the frame, bullets (bottom-anchored) -----------------
def feature(n, s):
    o = chrome(n)
    is_bonus = s["tag"] == "BONUS"
    p_, _ = pill(M, 92, s["tag"], P["bonus_bg"] if is_bonus else P["pill_bg"],
                 P["bonus_text"] if is_bonus else P["pill_text"])
    o += p_
    y = 144 + 32 + int(NAME_SIZE * 0.74)
    for i, ln in enumerate(s["name"]):
        if width(ln, "fut", NAME_SIZE) > COL:
            sys.exit(f"overflow: name '{ln}' at {NAME_SIZE}")
        if i:
            y += int(NAME_SIZE * 0.9)
        o.append(txt(M - 4, y, ln, "fut", NAME_SIZE, P["ink"]))
    y += 74
    plain = s["line"].replace("[", "").replace("]", "")
    lines = wrap(plain, "av-demi", LINE_SIZE, COL, f" [{s['slug']} line]")
    if len(lines) > 2:
        sys.exit(f"overflow: {s['slug']} line runs to {len(lines)} lines")
    # each word keeps its colour: words inside [ ] are the key words, set on a marker box
    keyed, on = [], False
    for wd in s["line"].split():
        if wd.startswith("["):
            on = True
        keyed.append(on)
        if wd.endswith("]") or wd.rstrip(".,").endswith("]"):
            on = False
    # words are placed one by one, so a key run's marker box sits exactly under its words
    sp = wx("a a", "av-demi", LINE_SIZE) - 2 * wx("a", "av-demi", LINE_SIZE)
    k = 0
    for i, ln in enumerate(lines):
        yy, x, placed = y + i * LINE_LH, M, []
        prev = None
        for wd in ln.split():
            if prev is not None and prev != keyed[k] and P["key_bg"]:
                x += 16                 # air between a marker box and the plain words beside it
            placed.append((x, wd, keyed[k]))
            x += wx(wd, "av-demi", LINE_SIZE) + sp
            prev = keyed[k]
            k += 1
        if x - sp > M + COL:
            sys.exit(f"overflow: {s['slug']} keyed line {i + 1} ends at {x - sp:.0f}")
        j = 0
        while j < len(placed):          # one box per contiguous key run on this line
            if placed[j][2] and P["key_bg"]:
                e = j
                while e + 1 < len(placed) and placed[e + 1][2]:
                    e += 1
                x0 = placed[j][0] - 10
                x1 = placed[e][0] + wx(placed[e][1], "av-demi", LINE_SIZE) + 10
                o.append(rect(x0, yy - LINE_SIZE * 0.86, x1 - x0, LINE_SIZE * 1.2, P["key_bg"], r=8))
                j = e + 1
            else:
                j += 1
        for x0, wd, kk in placed:
            o.append(txt(x0, yy, wd, "av-demi", LINE_SIZE, P["key"] if kk else P["ink"]))
    line_end = y + (len(lines) - 1) * LINE_LH
    # bullets from the bottom up, so the footer gap is the same on every slide
    blines = [wrap(b, "av-med", BUL_SIZE, COL - 46, f" [{s['slug']} bullet]") for b in s["bullets"]]
    if any(len(b) > 2 for b in blines) or not 2 <= len(blines) <= 3:
        sys.exit(f"bullets: {s['slug']}")
    total = sum(len(b) for b in blines) * BUL_LH - BUL_LH + (len(blines) - 1) * BUL_GAP
    fh = 66 + BODY[s["frame"]] + 88
    room_top, room_bot = line_end + 48, FOOT_Y - 56
    block = fh + 52 + BUL_SIZE * 0.74 + total
    if block > room_bot - room_top:
        sys.exit(f"overflow: {s['slug']} block {block:.0f} > room {room_bot - room_top:.0f}")
    f_top = room_top + (room_bot - room_top - block) / 2
    o += FRAMES[s["frame"]](M, f_top, COL, fh)
    by = f_top + fh + 52 + BUL_SIZE * 0.74
    for b in blines:
        o.append(rect(M, by - 25, 18, 18, P["bullet"]))
        for ln in b:
            o.append(txt(M + 46, by, ln, "av-med", BUL_SIZE, P["ink"]))
            by += BUL_LH
        by += BUL_GAP
    return page(o, " ".join(s["name"]).title())


def render(svg_text, stem):
    os.makedirs(SVG_OUT, exist_ok=True)
    s = os.path.join(SVG_OUT, stem + ".svg")
    p = os.path.join(OUT, stem + ".png")
    with open(s, "w") as f:
        f.write(svg_text)
    subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), s, "-o", p], check=True)
    print(p)
    return p


def main():
    global P
    args = sys.argv[1:]
    name = CHOSEN
    if "--palette" in args:
        name = args[args.index("--palette") + 1]
    P = dict(PALETTES[name])
    suffix = "" if name == CHOSEN else f"-{name}"
    pngs = [render(cover(), f"1-cover{suffix}")]
    for i, s in enumerate(SLIDES):
        pngs.append(render(feature(i + 2, s), s["slug"] + suffix))
    pdf = os.path.join(OUT, f"claude-is-not-a-chat-box{suffix}.pdf")
    # LinkedIn takes a PDF document; one page per slide at the slide's own size
    subprocess.run(["magick", *pngs, "-units", "PixelsPerInch", "-density", "144", "-quality", "92",
                    "-compress", "jpeg", pdf], check=True)
    print(pdf)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Round 5: the round-4 teaching carousel (B poster, TeachMeBro purple and white), value first.

Altaf on round 4 (2026-11-28): commands make a reader think they must run them, when the point is that
Claude does the work in the same window. The copy is 02-carousel-copy-r5.md. What changes from r4:

    slide 3   the terminal + /init slide is a designed ONE SCREEN slide: a redrawn, stylised desktop
              window with 8 icon-led components (pins on the window, a legend with one caption line
              each), the start step and the closing callout. Neutral sample content only.
    TRY IT    no terminal frame and no shell command anywhere. Two grammars:
                ask    a chat message: a prompt box with a send arrow, labelled "Just ask Claude"
                click  a click path in the body face, a pointer in the hanging column, > as a chevron
              The r4 devices stay where they still tell the truth: cron card, schedule card,
              connectors list, the "a plugin can bundle" chips. The bonus YAML file is gone.

The look, the cover, the order, the footer, the progress bar and the r4 type sizes are unchanged.

    python3 deck-r5.py                       # 13 PNGs + claude-is-not-a-chat-box.pdf in exports/round-5/
    DECK_OUT=/some/dir python3 deck-r5.py    # write somewhere else (trials)

Text is measured with ImageMagick against the real font; a line that overflows its box stops the build.
One type preset is chosen for the whole deck: the roomiest that fits every slide.
"""
import functools
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("DECK_OUT") or os.path.join(HERE, "exports", "round-5")
SVG_OUT = os.path.join(OUT, "svg")
W, H = 1080, 1350
M = 80                       # page margin
COL = W - 2 * M
NAME, HANDLE = "Altaf Shaikh", "@teachmebro"

# ---- palette: unchanged from round 3 (teachmebro-theme.md) ---------------------------------------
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
P = dict(TEACHMEBRO)

# ---- copy: cover unchanged from round 3 ------------------------------------------------------------
TITLE = ("CLAUDE IS", "NOT A", "CHAT BOX.")
SUB = "6 features every developer should learn before 2026 ends"
SAVE_CUE = "save for later"
EDITION = "2026 EDITION"
COVER_ITEMS = ["Claude Code", "Artifacts", "Scheduled tasks", "Connectors", "Plugins",
               "Background subagents"]

# ---- copy: 02-carousel-copy-r5.md, word for word. **lead** is bold, `code` is mono ------------------
# try: the TRY IT slide, top to bottom
#   ("ask", label, message, result)   a chat message: prompt box + send arrow; result = a device below it
#   ("click", text)                   a UI step: pointer in the hanging column, " > " drawn as a chevron
#   ("note", text)                    a caption under the block above it
#   ("device", result)                a device on its own deep panel
#   ("bundle", label, items)          outlined chips on the page
ASK = "Just ask Claude"
FEATURES = [
    dict(slug="claude-code", tag="FEATURE 01", name=["CLAUDE CODE"],
         line="It replaced my editor. [I moved my day into it.]",
         what="An agent that works inside your repo: it reads the code, edits it, runs it and checks the page.",
         why="Editor, terminal and browser sit in one window. You ask, and the work happens there.",
         uses=[("Learn a new repo.", "Ask how a request flows through the code, file by file."),
               ("Fix a failing test.", "It runs the suite, reads the error, edits, runs it again."),
               ("Plan first.", "Plan mode (Shift+Tab) explores and writes a plan without editing your code."),
               ("Ship it.", "“Commit my changes with a descriptive message”, then “create a pr”.")],
         screen=dict(
             headline="One window. [My whole dev day.]",
             start="**Start:** Open the desktop app, click the Code tab, open your repo folder, type what you want.",
             parts=[("terminal", "Terminal", "Run a command without leaving the session."),
                    ("browser", "Browser", "Your dev server loads right in the pane."),
                    ("diff", "Diff", "Review every change, file by file."),
                    ("context", "Context", "See how full the session is."),
                    ("model", "Model", "Switch the model mid-session."),
                    ("background", "Background tasks", "Subagents and long commands keep running."),
                    ("connectors", "Connectors", "Your tools, managed from Customize."),
                    ("sessions", "Past sessions", "Every session in the sidebar. Open one, see what happened.")],
             close="Arrange the panes side by side. **One window gives you all of it.**",
             # sample content inside the mockup: neutral, named in the copy file, nothing from a real app
             sessions=["Fix signup test", "Add rate limiter", "Review open PRs", "Draft release notes",
                       "Migrate config to YAML"],
             repo="shop-api", branch="main",
             prompt="find the failing test, fix it, run the tests again",
             model="Opus")),
    dict(slug="artifacts", tag="FEATURE 02", name=["ARTIFACTS"],
         line="Ask for [a thing], not an answer. It opens beside the chat.",
         what="Something Claude builds in its own window beside the chat: a document, code, a single-page "
              "site, a diagram, a dashboard or a small interactive tool.",
         why="You get something you can use, keep and share.",
         uses=[("Draw the system.", "A diagram or flowchart from a plain description of your services."),
               ("Read your data.", "Paste the numbers, get a dashboard you can click through."),
               ("Build the small tool.", "A regex tester, a JSON diff, a cron previewer."),
               ("Mock the page.", "A single-page site to agree on before you build the real one."),
               ("Make it an app.", "Artifacts can call Claude, keep data between sessions and use your connectors.")],
         try_=[("ask", ASK, "Build an interactive tool: I paste a cron expression, it shows the next 5 run times",
                "cron")],
         tip=("GOTCHA", "Artifacts start private. Share one that calls Claude and the usage counts against "
                        "each viewer’s own plan, not yours.")),
    dict(slug="scheduled-tasks", tag="FEATURE 03", name=["SCHEDULED TASKS"],
         line="A prompt plus a trigger. It [runs in the cloud.]",
         what="Formerly routines, now a research preview (Pro and up). Save it once and it runs without you.",
         why="Recurring work keeps going with the laptop closed.",
         chips=("Three triggers", ["Schedule", "API", "GitHub"]),
         uses=[("Review PRs on a clock.", "Every day at 9, before standup."),
               ("Triage new issues.", "A GitHub issue event starts the run."),
               ("Draft release notes.", "A GitHub release event starts it."),
               ("Run it from your pipeline.", "An HTTP POST to the task’s API trigger.")],
         try_=[("ask", ASK + " Code", "/schedule daily PR review at 9am", "schedule"),
               ("click", "**Or click:** claude.ai/code/routines > New\u00a0task.")],
         tip=("GOTCHA", "Every run is a new session on a fresh clone of the repo, and it pushes to a branch "
                        "starting `claude/` unless your prompt says otherwise. Cloud runs are at most once "
                        "an hour.")),
    dict(slug="connectors", tag="FEATURE 04", name=["CONNECTORS"],
         line="Your tools, [wired into Claude.]",
         what="MCP servers that let Claude read and act in your tools. Add one in Claude and it works on "
              "web, desktop, mobile and in Claude Code.",
         why="Claude works from your live tickets, docs and data.",
         uses=[("Start from the ticket.", "Claude reads it, then makes the change it asks for."),
               ("Bring the spec in.", "Pull the design doc into the session before planning."),
               ("Connect your own service.", "Add a custom connector by its URL."),
               ("Share the setup.", "Project scope writes `.mcp.json`; commit it and the team gets the same servers."),
               ("Feed an artifact.", "An artifact can use your connectors for live data.")],
         try_=[("click", "**Click:** Customize > Connectors, pick your tool, Connect\u00a0to\u00a0Claude."),
               ("click", "**Your own server:** Add > Add\u00a0custom\u00a0connector, paste its URL."),
               ("ask", "Then just ask Claude", "Read the login-timeout ticket and make the change it asks for.", None)],
         tip=("GOTCHA", "Trust a server before you connect it: one that fetches outside content can carry "
                        "prompt injection. Set risky tools to Needs approval.")),
    dict(slug="plugins", tag="FEATURE 05", name=["PLUGINS"],
         line="Your whole setup in [one install.]",
         what="A bundle of skills, commands, subagents, hooks and MCP servers (LSP servers too) that "
              "installs in one step.",
         why="Your setup, or your team’s, installs in one step on every machine.",
         uses=[("Start from the official marketplace.", "Claude Code adds it on first launch."),
               ("Package your team’s workflow.", "Review and commit commands, shipped as one plugin."),
               ("Automate the boring step.", "A hook runs a shell command after every edit, like your formatter."),
               ("Carry the integrations.", "Bundle the MCP servers the project needs.")],
         try_=[("click", "**Click:** Customize > Plugins > Discover, open one and install it."),
               ("click", "**In the Code tab:** the + next to the prompt\u00a0box > Add\u00a0plugins."),
               ("bundle", "a plugin can bundle", ["Skills", "Commands", "Subagents", "Hooks", "MCP servers",
                                                  "LSP servers"])],
         tip=("GOTCHA", "A plugin runs code on your machine with your privileges. Read what it does, hooks "
                        "first, before you install it.")),
    dict(slug="background-subagents", tag="BONUS", name=["BACKGROUND", "SUBAGENTS"],
         line="A helper session inside yours. Hand it a long task, [it reports back.]",
         what="A subagent with its own context window, running in the background. Only its summary comes back to you.",
         why="Long, noisy work stays out of your context, and you keep working.",
         uses=[("Run the full suite.", "Get back only the failures."),
               ("Search a big codebase.", "The built-in Explore agent reads, it never edits."),
               ("Review your diff.", "A reviewer limited to read-only tools."),
               ("Cheap jobs, cheaper model.", "Set `model` per helper.")],
         try_=[("ask", ASK + " Code", "Use a subagent to run the test suite and report only the failing tests with "
                            "their error messages.", None),
               ("note", "It runs beside you; only the summary comes back. Already running one in the "
                        "terminal? Ctrl+B moves it to the background.")],
         tip=("GOTCHA", "It works in your checkout. Two helpers editing the same files collide, so add "
                        "`isolation: worktree` to give one its own copy.")),
]
N = 1 + 2 * len(FEATURES)

# ---- fonts: key -> (ImageMagick name for measuring, svg family, weight, stretch) ------------------
FONTS = {
    "fut": ("Futura-Condensed-ExtraBold", "Futura", 800, "condensed"),
    "av-bold": ("Avenir-Next-Bold", "Avenir Next", 700, "normal"),
    "av-demi": ("Avenir-Next-Demi-Bold", "Avenir Next", 600, "normal"),
    "av-med": ("Avenir-Next-Medium", "Avenir Next", 500, "normal"),
    "menlo": ("Menlo-Regular", "Menlo", 400, "normal"),
    "menlo-b": ("Menlo-Bold", "Menlo", 700, "normal"),
}
# The type scale (px on the 1080 canvas; /3 for a 360 phone feed). NAME 112 puts SCHEDULED TASKS on
# one line (853 px), so only the bonus name takes two, and every name block starts in the same place.
NAME_SIZE = 112
TRY_NAME = 78               # BACKGROUND SUBAGENTS on one line: 877 px
LINE_SIZE, LINE_LH = 42, 58
MONO, MONO_LH = 30, 46       # the try-it terminal: 10 px on a 360 feed, the brief's mono floor
# body presets, roomiest first; the deck takes the first that fits every slide. 32 is the floor.
PRESETS = [dict(body=36, lh=48), dict(body=35, lh=47), dict(body=34, lh=45), dict(body=34, lh=44), dict(body=33, lh=44),
           dict(body=32, lh=43)]
FOOT_Y = 1228
ROOM_BOT = FOOT_Y - 52

_CACHE_PATH = os.path.join(os.environ.get("TMPDIR", "/tmp"), "deck-r5-measure.json")
try:
    with open(_CACHE_PATH) as _f:
        _DISK = json.load(_f)
except (OSError, ValueError):
    _DISK = {}


@functools.lru_cache(maxsize=None)
def _magick_w(core, font, size):
    key = f"{font}|{size}|{core}"
    if key in _DISK:
        return _DISK[key]
    arg = core.replace("%", "%%")
    if arg[:1] in "@":
        arg = "\\" + arg
    out = subprocess.run(["magick", "-font", FONTS[font][0], "-pointsize", str(size),
                          "label:" + arg, "-format", "%w", "info:"],
                         capture_output=True, text=True, check=True).stdout
    _DISK[key] = int(out.strip())
    return _DISK[key]


def width(text, font, size):
    """Advance width in px, measured by ImageMagick with the real font (+3% for pango rounding)."""
    if not text:
        return 0
    core = text.strip(" ") or "x"
    lead = len(text) - len(text.lstrip(" "))
    trail = len(text) - len(text.rstrip(" "))
    if font.startswith("menlo"):          # monospace: spaces are a full advance
        return _magick_w(core, font, size) * 1.03 + (lead + trail) * size * 0.602
    return _magick_w(core, font, size) * 1.03 + (lead + trail) * size * 0.28


def wx(text, font, size):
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
    bg = ['<defs><pattern id="g" width="54" height="54" patternUnits="userSpaceOnUse">'
          f'<path d="M54 0 H0 V54" fill="none" stroke="{P["grid"]}" stroke-width="1.5"/>'
          '</pattern></defs>',
          f'<rect width="{W}" height="{H}" fill="{P["bg"]}"/>',
          f'<rect width="{W}" height="{H}" fill="url(#g)"/>']
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<title>{esc(title)}</title>' + "".join(bg) + "\n".join(body) + "</svg>")


# ---- rich text: **lead** bold, `code` mono; words wrap, code spans never break ---------------------
def parse(text):
    """-> list of words; a word is a list of (piece, role), role in body|lead|code."""
    words, cur, piece, role, i = [], [], "", "body", 0
    def flush():
        nonlocal piece
        if piece:
            cur.append((piece, role))
            piece = ""
    while i < len(text):
        if text.startswith("**", i):
            flush()
            role = "body" if role == "lead" else "lead"
            i += 2
            continue
        c = text[i]
        if c == "`":
            flush()
            role = "body" if role == "code" else "code"
        elif c == " " and role != "code":
            flush()
            if cur:
                words.append(cur)
                cur = []
        else:
            piece += c
        i += 1
    flush()
    if cur:
        words.append(cur)
    out = []
    for w in words:
        if out and out[-1] == [(">", "sep")]:
            out[-1] = out[-1] + w
        elif w == [(">", "body")]:
            out.append([(">", "sep")])
        else:
            out.append(w)
    return out


CODE_PAD = 7                     # inline code sits on a chip: its edges end the code, so `.mcp.json;`
                                 # no longer reads the semicolon as part of the name (user critic, r3)


def styles(size, scheme="page"):
    sp = wx("a a", "av-med", size) - 2 * wx("a", "av-med", size)
    if scheme == "card":
        return dict(sp=sp, body=("av-med", size, P["card_ink"]), lead=("av-bold", size, P["card_ink"]),
                    code=("menlo-b", round(size * 0.86), P["bg"]), chip=P["soft"])
    return dict(sp=sp, body=("av-med", size, P["ink"]), lead=("av-bold", size, P["ink"]),
                code=("menlo-b", round(size * 0.86), P["ink"]), chip=P["track"])


def piece_w(p, r, st):
    if r == "sep":
        return wx(SEP, "av-bold", round(st["body"][1] * 1.2)) + st["sp"]
    return wx(p, st[r][0], st[r][1]) + (2 * CODE_PAD if r == "code" else 0)


SEP = "\u203a"                    # a click path's > is set as the breadcrumb chevron, in the run


def rich_lines(text, size, maxw, scheme="page", where=""):
    st = styles(size, scheme)
    sp = wx("a a", "av-med", size) - 2 * wx("a", "av-med", size)
    def ww(word):
        return sum(piece_w(p, r, st) for p, r in word)
    lines, cur, cw = [], [], 0
    for word in parse(text):
        w_ = ww(word)
        if cur and (cw + sp + w_) * 1.03 > maxw:
            lines.append(cur)
            cur, cw = [word], w_
        else:
            cw = cw + sp + w_ if cur else w_
            cur.append(word)
    lines.append(cur)
    for ln in lines:
        if (sum(ww(w) for w in ln) + sp * (len(ln) - 1)) * 1.03 > maxw:
            sys.exit(f"overflow{where}: a word is wider than {maxw}px")
    if len(lines) > 1 and len(lines[-1]) == 1 and len(lines[-2]) > 2:      # no widow
        moved = lines[-2][-1]
        trial = [moved] + lines[-1]
        if (sum(ww(w) for w in trial) + sp * (len(trial) - 1)) * 1.03 <= maxw:
            lines[-2], lines[-1] = lines[-2][:-1], trial
    return lines, st


def rich_draw(x, y, lines, st, lh):
    """Plain runs flow as one svg text (the renderer spaces them); a code piece sits on its chip at
    the measured x and the run after it starts again from there, so measuring error never builds up."""
    o = []
    size = st["body"][1]
    sp = wx("a a", "av-med", size) - 2 * wx("a", "av-med", size)
    for i, ln in enumerate(lines):
        xx, yy, run, run_x = x, y + i * lh, [], x
        def flush():
            if run:
                o.append(runs(run_x, yy, list(run)))
                run.clear()
        for j, word in enumerate(ln):
            if j:
                run.append((" ", *st["body"]))
                xx += sp
            for p, r in word:
                if r == "sep":                 # a breadcrumb chevron, set in the run so the renderer spaces it
                    if not run:
                        run_x = xx
                    run.append((SEP, "av-bold", round(size * 1.2), st["body"][2]))
                    run.append((" ", *st["body"]))
                    xx += wx(SEP, "av-bold", round(size * 1.2)) + sp
                    continue
                f_, s_, c_ = st[r]
                if r == "code":
                    flush()
                    cw = wx(p, f_, s_)
                    o.append(rect(xx, yy - size * 0.78, cw + 2 * CODE_PAD, size * 1.04, st["chip"], r=7))
                    o.append(txt(xx + CODE_PAD, yy - 1, p, f_, s_, c_))
                    xx += cw + 2 * CODE_PAD
                    run_x = xx
                else:
                    if not run:
                        run_x = xx
                    run.append((p, f_, s_, c_))
                    xx += wx(p, f_, s_)
        flush()
    return o


# ---- chrome: progress grouped by feature (cover, then six pairs), footer ---------------------------
def chrome(n):
    o = []
    groups = [[1]] + [[2 + 2 * i, 3 + 2 * i] for i in range(len(FEATURES))]
    g_in, g_out = 6, 18
    seg = (COL - g_out * (len(groups) - 1) - g_in * sum(len(g) - 1 for g in groups)) / N
    x = M
    for gi, g in enumerate(groups):
        for k, s in enumerate(g):
            fill = P["now"] if s == n else (P["past"] if s < n else P["track"])
            o.append(rect(x, 44, seg, 8, fill, r=4))
            x += seg + (g_in if k < len(g) - 1 else g_out)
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


# ---- cover: round 3, unchanged except the page count ----------------------------------------------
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
            sys.exit(f"overflow: cover item '{it}'")
        o.append(txt(colx[c] + 66, yy, it, "av-demi", 36, P["band_text"]))
    return page(o, "Claude is not a chat box.")


# ---- the shared head of a feature slide: tag, step marker, name -----------------------------------
def head(n, f, step, show_name=True):
    o = chrome(n)
    is_bonus = f["tag"] == "BONUS"
    p_, _ = pill(M, 92, f["tag"], P["bonus_bg"] if is_bonus else P["pill_bg"],
                 P["bonus_text"] if is_bonus else P["pill_text"])
    o += p_
    # step marker, right of the tag row: one pill in two halves, LEARN | TRY IT, this slide's half
    # filled - the tag pill's grammar, so the pairing reads at phone size (r3: the squares were cryptic)
    hs, ls_, hh = 24, 4, 52
    halves = ["LEARN", "TRY IT"]
    ws_ = [width(t, "av-bold", hs) + len(t) * ls_ + 44 for t in halves]
    x0 = W - M - sum(ws_)
    o.append(rect(x0 + 1.5, 93.5, sum(ws_) - 3, hh - 3, "none", r=(hh - 3) / 2, stroke=P["ink"], sw=3))
    xx = x0
    for k, t in enumerate(halves):
        if k == step:
            o.append(rect(xx, 92, ws_[k], hh, P["pill_bg"], r=hh / 2))
        o.append(txt(xx + 22, 92 + hh / 2 + hs * 0.36, t, "av-bold", hs,
                     P["pill_text"] if k == step else P["ink"], ls=ls_))
        xx += ws_[k]
    # LEARN sets the name as the poster (112); TRY sets it as a running head on one line (78), so the
    # terminal is the hero there. Same place, same face; still the largest type on either slide.
    size = NAME_SIZE if step == 0 else TRY_NAME
    names = f["name"] if step == 0 else [" ".join(f["name"])]
    y = 144 + 30 + int(size * 0.74)
    for i, ln in enumerate(names if show_name else []):
        if width(ln, "fut", size) > COL:
            sys.exit(f"overflow: name '{ln}' at {size}")
        if i:
            y += int(size * 0.9)
        o.append(txt(M - 4, y, ln, "fut", size, P["ink"]))
    return o, y


def keyed_line(o, y, line, slug, size=LINE_SIZE, lh=LINE_LH):
    """The one line, key words on the white marker box (round 3's device). Returns the last baseline."""
    plain = line.replace("[", "").replace("]", "")
    lines = wrap(plain, "av-demi", size, COL, f" [{slug} line]")
    if len(lines) > 2:
        sys.exit(f"overflow: {slug} line runs to {len(lines)} lines")
    keyed, on = [], False
    for wd in line.split():
        if wd.startswith("["):
            on = True
        keyed.append(on)
        if wd.endswith("]") or wd.rstrip(".,").endswith("]"):
            on = False
    tails = {}                      # word index -> punctuation that follows its ] (drawn in ink)
    for idx, wd in enumerate(line.split()):
        if "]" in wd and not wd.endswith("]"):
            tails[idx] = wd[wd.index("]") + 1:]
    sp = wx("a a", "av-demi", size) - 2 * wx("a", "av-demi", size)
    k = 0
    for i, ln in enumerate(lines):
        yy, x, placed, prev = y + i * lh, M, [], None
        for wd in ln.split():
            if prev is not None and prev != keyed[k]:
                x += 16
            placed.append((x, wd, keyed[k], tails.get(k, "")))
            x += wx(wd, "av-demi", size) + sp + (14 if tails.get(k) and keyed[k] else 0)
            prev = keyed[k] and not tails.get(k)
            k += 1
        if x - sp > M + COL:
            sys.exit(f"overflow: {slug} keyed line {i + 1}")
        j = 0
        while j < len(placed):
            if placed[j][2]:
                e = j
                while e + 1 < len(placed) and placed[e + 1][2]:
                    e += 1
                x0 = placed[j][0] - 10
                core = placed[e][1][:len(placed[e][1]) - len(placed[e][3])]
                x1 = placed[e][0] + wx(core, "av-demi", size) + 10
                o.append(rect(x0, yy - size * 0.86, x1 - x0, size * 1.2, P["key_bg"], r=8))
                j = e + 1
            else:
                j += 1
        for x0, wd, kk, tail in placed:
            if kk and tail:
                core = wd[:len(wd) - len(tail)]
                o.append(txt(x0, yy, core, "av-demi", size, P["key"]))
                o.append(txt(x0 + wx(core, "av-demi", size) + 12, yy, tail, "av-demi", size, P["ink"]))
            else:
                o.append(txt(x0, yy, wd, "av-demi", size, P["key"] if kk else P["ink"]))
    return y + (len(lines) - 1) * lh


# ---- a vertical stack: blocks of known height, extra room shared out between them -----------------
def stack(o, top, bottom, blocks, gap, max_extra, where, centre=False):
    """blocks: [(height, draw(y_top) -> [svg])]. Gaps grow by up to max_extra each; the rest stays
    below, or (centre) is split 40 / 60 above and below so a short slide sits in its room."""
    need = sum(h for h, _ in blocks) + gap * (len(blocks) - 1)
    room = bottom - top
    if os.environ.get("DECK_DEBUG"):
        print(f"  {where}: room {room:.0f} need {need:.0f} spare {room - need:.0f}", file=sys.stderr)
    if need > room:
        return need - room
    extra = min(max_extra, (room - need) / max(1, len(blocks))) if len(blocks) > 1 else 0
    y = top + extra * 0.5
    if centre:
        y += (room - need - extra * len(blocks)) * 0.4
    for i, (h, draw) in enumerate(blocks):
        o += draw(y)
        y += h + gap + extra
    return 0


ASC, DESC = 0.76, 0.30           # Avenir: baseline sits 0.76 em below a block's top


def para_block(text, size, lh, maxw, x, scheme="page", where="", bar=False):
    lines, st = rich_lines(text, size, maxw, scheme, where)
    h = size * ASC + (len(lines) - 1) * lh + size * DESC
    def draw(y):
        o = rich_draw(x, y + size * ASC, lines, st, lh)
        if bar:
            o.insert(0, rect(M, y + 2, 6, h - 4, P["ink"], r=3))
        return o
    return h, draw


# ---- LEARN: one line, what it is, why you care, what you can do -----------------------------------
def learn_blocks(f, pr):
    b, lh = pr["body"], pr["lh"]
    blocks = [para_block(f["what"], b, lh, COL, M, where=f" [{f['slug']} what]"),
              para_block("**Why you care:** " + f["why"], b, lh, COL - 30, M + 30,
                         where=f" [{f['slug']} why]", bar=True)]
    if f.get("chips"):
        label, chips = f["chips"]
        ch = 58
        def draw_chips(y, label=label, chips=chips):
            o = [txt(M, y + ch / 2 + b * 0.36, label, "av-bold", b, P["ink"])]
            x = M + width(label, "av-bold", b) + 22
            for c in chips:
                cw = width(c, "av-demi", 30) + 48
                o.append(rect(x, y + 2, cw, ch - 4, "none", r=(ch - 4) / 2, stroke=P["ink"], sw=3))
                o.append(txt(x + 24, y + ch / 2 + 30 * 0.36, c, "av-demi", 30, P["ink"]))
                x += cw + 14
            if x > M + COL:
                sys.exit("overflow: chips")
            return o
        blocks.append((ch, draw_chips))
    # what you can do: a label with a rule, then numbered items, numerals in a hanging column
    lab_h = 30
    def draw_label(y):
        lw = width("WHAT YOU CAN DO", "av-bold", 26) + 15 * 5
        return [txt(M, y + 25, "WHAT YOU CAN DO", "av-bold", 26, P["ink"], ls=5),
                rect(M + lw + 18, y + 14, COL - lw - 18, 3, P["past"])]
    items = []
    for i, (lead, detail) in enumerate(f["uses"]):
        h, d = para_block(f"**{lead}** {detail}", b, lh, COL - 72, M + 72, where=f" [{f['slug']} use {i+1}]")
        items.append((h, d, i))
    gap_i = 12
    uses_h = lab_h + 16 + sum(h for h, _, _ in items) + gap_i * (len(items) - 1)
    def draw_uses(y):
        o = draw_label(y)
        yy = y + lab_h + 16
        for h, d, i in items:
            o += d(yy)
            o.append(txt(M, yy + b * ASC + 1, f"{i + 1:02d}", "fut", round(b * 1.12), P["soft"]))
            yy += h + gap_i
        return o
    blocks.append((uses_h, draw_uses))
    return blocks


def learn(n, f, pr):
    o, y = head(n, f, 0)
    last = keyed_line(o, y + 72, f["line"], f["slug"])
    over = stack(o, last + LINE_SIZE * DESC + 34, ROOM_BOT, learn_blocks(f, pr), 26, 34, f["slug"])
    return o, over


# ---- icons: one line set, 24-unit grid, 2-unit stroke, round caps (drawn, never pasted) ----------
ICONS = {
    "terminal": '<rect x="3" y="3.5" width="18" height="17" rx="2.5"/><path d="M7 9.5 L10 12.5 L7 15.5 M12.5 16 H17"/>',
    "browser": '<rect x="2.5" y="4" width="19" height="16" rx="2.5"/><path d="M2.5 9 H21.5 M6 6.5 H6.01 M9 6.5 H9.01"/>',
    "diff": '<path d="M14.5 2.5 H6.5 A2 2 0 0 0 4.5 4.5 V19.5 A2 2 0 0 0 6.5 21.5 H17.5 A2 2 0 0 0 19.5 19.5 V7.5 Z"/>'
            '<path d="M12 7.5 V13.5 M9 10.5 H15 M9 17 H15"/>',
    "context": '<circle cx="12" cy="12" r="8.5" stroke-width="1.2"/><path d="M12 3.5 A8.5 8.5 0 1 1 5.49 17.46" stroke-width="3.2"/>',
    "model": '<rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/>'
             '<path d="M9.5 2 V5 M14.5 2 V5 M9.5 19 V22 M14.5 19 V22 M2 9.5 H5 M2 14.5 H5 M19 9.5 H22 M19 14.5 H22"/>',
    "background": '<path d="M21 4 V10 H15"/><path d="M19.2 15 A8 8 0 1 1 17.6 6.6 L21 10"/>',
    "connectors": '<path d="M12 21.5 V17 M9 8 V2.5 M15 8 V2.5"/><path d="M18 8 V12 A5 5 0 0 1 13 17 H11 A5 5 0 0 1 6 12 V8 Z"/>',
    "sessions": '<path d="M3 12 A9 9 0 1 0 12 3 A9.75 9.75 0 0 0 5.26 5.74 L3 8"/><path d="M3 3 V8 H8 M12 7.5 V12 L15.5 14"/>',
    "chat": '<path d="M21 15 A2 2 0 0 1 19 17 H8 L3.5 21 V5 A2 2 0 0 1 5.5 3 H19 A2 2 0 0 1 21 5 Z"/>',
    "send": '<path d="M12 19 V5 M5.5 11.5 L12 5 L18.5 11.5"/>',
    "plus": '<path d="M12 5 V19 M5 12 H19"/>',
    "branch": '<path d="M6 3 V15 M18 9 A9 9 0 0 1 9 18"/><circle cx="18" cy="6" r="3"/><circle cx="6" cy="18" r="3"/>',
    "chev": '<path d="M7 10 L12 15 L17 10"/>',
}
POINTER = ('<path d="M4.04 4.69 a.5.5 0 0 1 .65-.65 l16 6.5 a.5.5 0 0 1-.06.95 l-6.12 1.58 a2 2 0 0 0-1.44 1.44 '
           'l-1.58 6.12 a.5.5 0 0 1-.95.06 z"/>')


def icon(kind, cx, cy, s, color, sw=2):
    k = s / 24
    return (f'<g transform="translate({cx - s / 2:.1f} {cy - s / 2:.1f}) scale({k:.4f})" fill="none" '
            f'stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
            f'{ICONS[kind]}</g>')


def disc(kind, cx, cy, r, fill=None, color=None):
    """A component's mark: a white disc with the purple icon. The same disc sits on the window and in
    the legend, so the eye pairs them without numbers."""
    return [f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill or P["card"]}"/>',
            icon(kind, cx, cy, r * 1.3, color or P["bg"], sw=2.7)]


def pointer(x, y, s, color):
    k = s / 24
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f})" fill="{color}" stroke="{color}" '
            f'stroke-width="1.2" stroke-linejoin="round">{POINTER}</g>')


# ---- TRY IT: the ask (a chat message), the click path, the devices, the tip card -----------------
FR_PAD = 30


def r_cron():
    h = 246
    def draw(x, y, w):
        o = [rect(x, y, w, h, P["card"], r=18)]
        px = x + 28
        o.append(txt(px, y + 50, "Cron preview", "av-bold", 32, P["card_ink"]))
        pw = width("Private", "av-demi", 24) + 40
        o.append(rect(x + w - 28 - pw, y + 20, pw, 44, "none", r=22, stroke=P["card_mute"], sw=2.5))
        o.append(txt(x + w - 28 - pw / 2, y + 50, "Private", "av-demi", 24, P["card_ink"], anchor="middle"))
        o.append(rect(px, y + 80, w - 56, 58, "none", r=10, stroke=P["card_mute"], sw=2.5))
        o.append(txt(px + 22, y + 120, "0 9 * * 1-5", "menlo-b", 30, P["card_ink"]))
        tw = (w - 56 - 4 * 12) / 5
        for i, d in enumerate(["Mon", "Tue", "Wed", "Thu", "Fri"]):
            tx = px + i * (tw + 12)
            o.append(rect(tx, y + 156, tw, 66, P["soft"], r=10))
            o.append(txt(tx + tw / 2, y + 184, d, "av-demi", 24, P["card_mute"], anchor="middle"))
            o.append(txt(tx + tw / 2, y + 212, "09:00", "menlo-b", 26, P["card_ink"], anchor="middle"))
        return o
    return h, draw


def r_schedule():
    h = 40 + 26 + 32
    def draw(x, y, w):
        o = [txt(x, y + 30, "Daily PR review", "av-bold", 34, P["f_text"])]
        yy = y + 40 + 26 + 26
        o.append(runs(x, yy, [("Schedule  ·  every day ", "av-med", 30, P["f_mute"]), ("09:00", "menlo-b", 30, P["f_text"])]))
        o.append(f'<circle cx="{x + w - width("Active", "av-demi", 30) - 24:.1f}" cy="{yy - 10}" r="9" fill="{P["ok"]}"/>')
        o.append(txt(x + w, yy, "Active", "av-demi", 30, P["ok"], anchor="end"))
        return o
    return h, draw


RESULTS = dict(cron=r_cron, schedule=r_schedule)


def ask_block(label, message, result, pr):
    """The ask: a chat message in a prompt box, a send arrow, never a $ or a > prompt (copy r5)."""
    b, lh = pr["body"], pr["lh"]
    inner = COL - 2 * FR_PAD
    bp = 26                                    # prompt-box padding
    lines = wrap(message, "av-med", b, inner - 2 * bp, f" [ask '{message[:20]}']")
    text_h = b * ASC + (len(lines) - 1) * lh + b * DESC
    lab_h, btn = 32, 52
    box_h = bp + text_h + 22 + btn + 16
    res = RESULTS[result]() if result else None
    sep = 30
    h = FR_PAD + lab_h + 20 + box_h + FR_PAD + ((sep + res[0] + 6) if res else 0)
    def draw(y):
        x = M
        o = [rect(x, y, COL, h, P["f_bg"], r=24)]
        o.append(icon("chat", x + FR_PAD + 15, y + FR_PAD + 16, 30, P["f_mute"], sw=2.2))
        o.append(txt(x + FR_PAD + 44, y + FR_PAD + 26, label, "av-bold", 28, P["f_mute"]))
        by = y + FR_PAD + lab_h + 20
        o.append(rect(x + FR_PAD, by, inner, box_h, P["f_raise"], r=20, stroke=P["f_hair"], sw=2))
        yy = by + bp + b * ASC
        for ln in lines:
            o.append(txt(x + FR_PAD + bp, yy, ln, "av-med", b, P["f_text"]))
            yy += lh
        cy = by + box_h - 16 - btn / 2
        o.append(icon("plus", x + FR_PAD + bp + 14, cy, 30, P["f_mute"], sw=2.4))
        sx = x + FR_PAD + inner - bp - btn / 2 + 6
        o.append(f'<circle cx="{sx:.1f}" cy="{cy:.1f}" r="{btn / 2}" fill="{P["card"]}"/>')
        o.append(icon("send", sx, cy, 30, P["f_bg"], sw=2.8))
        if res:
            ry = by + box_h + FR_PAD
            o.append(rect(x, ry, COL, 2, P["f_hair"]))
            o += res[1](x + FR_PAD, ry + sep, inner)
        return o
    return h, draw


def click_block(texts, pr):
    """UI steps: a pointer in the hanging column, the path in the body face, > drawn as a chevron."""
    b, lh = pr["body"], pr["lh"]
    hang = 56
    items = []
    for t in texts:
        lines, st = rich_lines(t, b, COL - hang, where=f" [click '{t[:24]}']")
        items.append((lines, st, b * ASC + (len(lines) - 1) * lh + b * DESC))
    gap_i = 16
    h = sum(it[2] for it in items) + gap_i * (len(items) - 1)
    def draw(y):
        o, yy = [], y
        for lines, st, ih in items:
            o.append(pointer(M, yy + b * ASC - b * 0.82, b * 0.95, P["ink"]))
            o += rich_draw(M + hang, yy + b * ASC, lines, st, lh)
            yy += ih + gap_i
        return o
    return h, draw


def connectors_panel():
    """The connectors list as Customize > Connectors shows it: two connected, one to connect."""
    rows = [("Issue tracker", True), ("Wiki", True), ("Design docs", False)]
    rh = 62
    h = FR_PAD + len(rows) * rh - 10 + FR_PAD - 8
    def draw(y):
        x, inner = M, COL - 2 * FR_PAD
        o = [rect(x, y, COL, h, P["f_bg"], r=24)]
        yy = y + FR_PAD - 4
        for i, (name, ok) in enumerate(rows):
            cy = yy + 26
            o.append(icon("connectors", x + FR_PAD + 16, cy, 30, P["f_mute"], sw=2.2))
            o.append(txt(x + FR_PAD + 50, cy + 11, name, "av-demi", 30, P["f_text"]))
            if ok:
                tw = width("Connected", "av-med", 28)
                o.append(tick(x + FR_PAD + inner - tw - 34, cy + 9, 20, P["f_mute"]))
                o.append(txt(x + FR_PAD + inner, cy + 10, "Connected", "av-med", 28, P["f_mute"], anchor="end"))
            else:
                bw = width("Connect", "av-bold", 26) + 40
                o.append(rect(x + FR_PAD + inner - bw, cy - 21, bw, 42, P["card"], r=21))
                o.append(txt(x + FR_PAD + inner - bw / 2, cy + 9, "Connect", "av-bold", 26, P["f_bg"], anchor="middle"))
            if i < len(rows) - 1:
                o.append(rect(x + FR_PAD, yy + rh - 6, inner, 2, P["f_hair"]))
            yy += rh
        return o
    return h, draw


def bundle(label, items):
    """A labelled row of outlined chips on the page: the What-it-is list, shown as parts."""
    ch, gap_ = 60, 14
    rows, cur, cx = [], [], 0
    for it in items:
        cw = width(it, "av-demi", 32) + 52
        if cur and cx + cw > COL:
            rows.append(cur)
            cur, cx = [], 0
        cur.append((it, cw))
        cx += cw + gap_
    rows.append(cur)
    h = 30 + 22 + len(rows) * ch + (len(rows) - 1) * gap_
    def draw(y):
        lw = width(label.upper(), "av-bold", 26) + len(label) * 5
        o = [txt(M, y + 25, label.upper(), "av-bold", 26, P["ink"], ls=5),
             rect(M + lw + 18, y + 14, COL - lw - 18, 3, P["past"])]
        yy = y + 52
        for row in rows:
            x = M
            for it, cw in row:
                o.append(rect(x + 1.5, yy + 1.5, cw - 3, ch - 3, "none", r=(ch - 3) / 2, stroke=P["ink"], sw=3))
                o.append(txt(x + 26, yy + ch / 2 + 32 * 0.36, it, "av-demi", 32, P["ink"]))
                x += cw + gap_
            yy += ch + gap_
        return o
    return h, draw


def tip_card(f, pr, kind=None, text=None):
    if kind is None:
        kind, text = f["tip"]
    b, lh = pr["body"], pr["lh"]
    pad = 34
    lines, st = rich_lines(text, b, COL - 2 * pad, "card", f" [{f['slug']} tip]")
    lab_h = 30 if kind else -18
    h = pad + lab_h + 18 + b * ASC + (len(lines) - 1) * lh + b * DESC + pad
    def draw(y):
        o = [rect(M, y, COL, h, P["card"], r=24)]
        if kind:
            o.append(txt(M + pad, y + pad + 24, kind, "av-bold", 26, P["bg"], ls=5))
        o += rich_draw(M + pad, y + pad + lab_h + 18 + b * ASC, lines, st, lh)
        return o
    return h, draw


def try_it(n, f, pr):
    o, y = head(n, f, 1)
    blocks, clicks = [], []
    def flush_clicks():
        if clicks:
            blocks.append(click_block(list(clicks), pr))
            clicks.clear()
    for item in f["try_"]:
        kind = item[0]
        if kind != "click":
            flush_clicks()
        if kind == "click":
            clicks.append(item[1])
        elif kind == "ask":
            blocks.append(ask_block(item[1], item[2], item[3], pr))
        elif kind == "note":                 # a caption: 24 px under the block above it, one unit with it
            ph, pdraw = blocks.pop()
            nh, ndraw = para_block(item[1], pr["body"], pr["lh"], COL, M, where=f" [{f['slug']} note]")
            def both(y, ph=ph, pdraw=pdraw, ndraw=ndraw):
                return pdraw(y) + ndraw(y + ph + 24)
            blocks.append((ph + 24 + nh, both))
        elif kind == "bundle":
            blocks.append(bundle(item[1], item[2]))
        elif kind == "device":
            blocks.append(DEVICES[item[1]]())
    flush_clicks()
    blocks.append(tip_card(f, pr))
    over = stack(o, y + 52, ROOM_BOT, blocks, 34, 40, f["slug"])
    return o, over


DEVICES = dict(connectors=connectors_panel)


# ---- ONE SCREEN (slide 3): a redrawn desktop window, 8 marked components, a legend, start + close --
def window(x, y, w, h, s):
    """A stylised Claude desktop window in the deck's purple: sessions sidebar, the chat with its
    prompt box, and three panes (browser, diff, terminal). Every component carries its white disc.
    Returns the svg. Sample content is the copy file's neutral set; nothing comes from a real app."""
    o = [f'<defs><clipPath id="win"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22"/></clipPath></defs>',
         rect(x, y, w, h, P["f_bg"], r=22), f'<g clip-path="url(#win)">']
    tb = 52
    sw_, pw_ = 290, 322                      # sidebar, panes; the chat takes the middle
    cx0, px0 = x + sw_, x + w - pw_
    DR = 22                                  # disc radius on the window: 15 px on a phone (r5 critics)
    # title bar: lights, repo + branch, context at the right
    o.append(rect(x, y + tb - 2, w, 2, P["f_hair"]))
    for i in range(3):
        o.append(f'<circle cx="{x + 28 + i * 22}" cy="{y + tb / 2}" r="6.5" fill="{P["f_hair"]}" '
                 f'stroke="{P["f_mute"]}" stroke-width="1.5"/>')
    # the Code tab, lit: the start step's "click Code" has a place on the window (r5 user critic)
    tx, th = x + 100, 32
    tw = [width(t, "av-demi", 19) + 28 for t in ("Chat", "Code")]
    o.append(rect(tx, y + tb / 2 - th / 2, sum(tw), th, "none", r=th / 2, stroke=P["f_mute"], sw=1.5))
    o.append(rect(tx + tw[0], y + tb / 2 - th / 2, tw[1], th, P["card"], r=th / 2))
    o.append(txt(tx + 14, y + tb / 2 + 7, "Chat", "av-demi", 19, P["f_mute"]))
    o.append(txt(tx + tw[0] + 14, y + tb / 2 + 7, "Code", "av-demi", 19, P["f_bg"]))
    rx0 = tx + sum(tw) + 26
    o.append(txt(rx0, y + tb / 2 + 8, s["repo"], "av-bold", 23, P["f_text"]))
    bx = rx0 + width(s["repo"], "av-bold", 23) + 18
    o.append(icon("branch", bx + 9, y + tb / 2, 18, P["f_mute"], sw=2.2))
    o.append(txt(bx + 24, y + tb / 2 + 7, s["branch"], "av-med", 21, P["f_mute"]))
    # context: its disc, its name and a fill bar, no number (the copy rules: no exact token count)
    rx = x + w - 236
    o += disc("context", rx, y + tb / 2, DR - 2)
    o.append(txt(rx + 30, y + tb / 2 + 7, "Context", "av-med", 20, P["f_mute"]))
    o.append(rect(rx + 112, y + tb / 2 - 5, 96, 10, P["f_hair"], r=5))
    o.append(rect(rx + 112, y + tb / 2 - 5, 58, 10, P["f_mute"], r=5))
    # sidebar
    o.append(rect(x, y + tb, sw_, h - tb, P["f_raise"]))
    o.append(rect(cx0 - 2, y + tb, 2, h - tb, P["f_hair"]))
    yy = y + tb + 34
    o += disc("connectors", x + 34, yy, DR)
    o.append(txt(x + 64, yy + 8, "Customize", "av-demi", 22, P["f_text"]))
    yy += 30
    o.append(rect(x + 18, yy, sw_ - 36, 2, P["f_hair"]))
    yy += 38
    for i, name in enumerate(s["sessions"]):
        if i == 0:
            o.append(rect(x + 12, yy - 26, sw_ - 24, 40, P["f_hair"], r=10))
            o += disc("sessions", x + 34, yy - 6, DR - 2)
        o.append(txt(x + 64, yy + 2, name, "av-med", 20, P["f_text"] if i == 0 else P["f_mute"]))
        yy += 36
    # chat: the ask, what it did, a background task, the prompt box with the model
    cw = px0 - cx0
    lines = wrap(s["prompt"], "av-med", 20, cw - 70)
    bh = 20 + len(lines) * 26 + 6
    by = y + tb + 18
    o.append(rect(cx0 + 34, by, cw - 52, bh, P["f_raise"], r=14))
    for i, ln in enumerate(lines):
        o.append(txt(cx0 + 52, by + 32 + i * 26, ln, "av-med", 20, P["f_text"]))
    yy = by + bh + 34
    o.append(tick(cx0 + 22, yy - 1, 16, P["f_mute"], sw=3))
    o.append(runs(cx0 + 46, yy, [("Edited ", "av-med", 19, P["f_mute"]), ("src/signup.ts", "menlo", 18, P["f_text"])]))
    yy += 46
    o += disc("background", cx0 + 30, yy - 7, DR - 2)
    o.append(txt(cx0 + 58, yy, "Subagent running", "av-med", 20, P["f_text"]))
    o.append(f'<circle cx="{px0 - 26}" cy="{yy - 7}" r="5" fill="{P["f_mute"]}"/>')
    pbh = 58
    pby = y + h - 16 - pbh
    o.append(rect(cx0 + 14, pby, cw - 28, pbh, P["f_raise"], r=16, stroke=P["f_hair"], sw=2))
    my = pby + pbh / 2
    o += disc("model", cx0 + 44, my, DR - 2)
    o.append(txt(cx0 + 70, my + 7, s["model"], "av-demi", 20, P["f_text"]))
    o.append(icon("chev", cx0 + 70 + width(s["model"], "av-demi", 20) + 12, my, 16, P["f_mute"], sw=2.6))
    o.append(f'<circle cx="{px0 - 40}" cy="{my}" r="16" fill="{P["card"]}"/>')
    o.append(icon("send", px0 - 40, my, 18, P["f_bg"], sw=3))
    # panes: browser, diff, terminal, stacked, each with a header
    o.append(rect(px0, y + tb, 2, h - tb, P["f_hair"]))
    ph = (h - tb) / 3
    hh = 46
    heads = [("browser", "localhost:3000", "av-med"), ("diff", "src/signup.ts", "menlo"), ("terminal", "npm test", "menlo")]
    for k, (kind, label, font) in enumerate(heads):
        py = y + tb + k * ph
        if k:
            o.append(rect(px0, py, pw_, 2, P["f_hair"]))
        o += disc(kind, px0 + 30, py + hh / 2 + 2, DR - 2)
        o.append(txt(px0 + 60, py + hh / 2 + 9, label, font, 19 if font == "menlo" else 20, P["f_text"]))
        body = py + hh + 2
        bx0, bw = px0 + 22, pw_ - 44
        if kind == "browser":               # the dev server's page: a signup form, drawn as blocks
            bh_ = ph - hh - 12
            o.append(rect(bx0, body, bw, bh_, P["card"], r=8))
            fx, fy = bx0 + 18, body + bh_ / 2
            o.append(rect(fx, fy - 13, 110, 8, P["soft"], r=4))
            o.append(rect(fx, fy + 1, bw - 150, 12, P["soft"], r=4))
            o.append(rect(bx0 + bw - 96, fy - 13, 78, 26, P["bg"], r=7))
        elif kind == "diff":                # one line out, one in
            rows = [("-", P["f_hair"], 150), ("+", "#5B2BB5", 210)]
            for i, (sg, fill, ln) in enumerate(rows):
                ry = body + 3 + i * 18
                o.append(rect(bx0, ry, bw, 15, fill, r=3))
                o.append(txt(bx0 + 6, ry + 13, sg, "menlo-b", 16, P["f_text"]))
                o.append(rect(bx0 + 26, ry + 5, ln, 5, P["f_mute"], r=2.5))
        else:                               # the terminal: the test run, passing
            o.append(rect(px0 + 10, body - 2, pw_ - 20, ph - hh - 8, "#1E0947", r=8))
            ty = body + (ph - hh) / 2 + 2
            o.append(tick(bx0 + 1, ty, 16, P["f_text"], sw=3))
            o.append(txt(bx0 + 26, ty, "tests passed", "menlo-b", 19, P["f_text"]))
    o.append("</g>")
    return o


def legend_rows(parts, size, maxw):
    """-> [(kind, label, caption lines)]: label bold, caption runs on after it; a long one wraps under
    the label's start, never under the disc."""
    out = []
    for kind, label, cap in parts:
        lead = width(label + "  ", "av-bold", size)
        words, lines, cur, avail = cap.split(), [], "", maxw - lead
        for wd in words:
            t = (cur + " " + wd).strip()
            if cur and width(t, "av-med", size) > avail:
                lines.append(cur)
                cur, avail = wd, maxw
            else:
                cur = t
        lines.append(cur)
        out.append((kind, label, lines))
    return out


HEAD_SIZE = 56                   # slide 3's headline, in the name's slot: one line, the slide's message


def one_screen(n, f, pr):
    """Slide 3. The headline takes the running head's slot: the name was the hero of slide 2, the tag
    pill and the paired progress bar still say FEATURE 01, and the room buys the window its height."""
    s = f["screen"]
    o, _ = head(n, f, 1, show_name=False)
    last = keyed_line(o, 144 + 30 + int(HEAD_SIZE * 0.78) + 8, s["headline"], "claude-code one-screen",
                      size=HEAD_SIZE, lh=HEAD_SIZE + 14)
    top, bottom = last + HEAD_SIZE * DESC + 34, ROOM_BOT + 12
    start = click_block([s["start"]], pr)
    close = para_block(s["close"], pr["body"], pr["lh"], COL - 30, M + 30, where=" [one-screen close]", bar=True)
    for LS in (30, 29, 28, 27):
        hang, pitch, cont = 54, LS + 13, LS + 8
        rows = legend_rows(s["parts"], LS, COL - hang)
        leg_h = len(rows) * pitch + sum(len(r[2]) - 1 for r in rows) * cont - (pitch - LS) + 4
        wh = bottom - top - (start[0] + leg_h + close[0]) - 4 * 22
        if wh >= 310:
            break
    if os.environ.get("DECK_DEBUG"):
        print(f"  one-screen: legend {LS}px, window {wh:.0f}px", file=sys.stderr)
    if wh < 290:
        return o, 290 - wh
    wh = min(wh, 360)
    def draw_window(yy):
        return window(M, yy, COL, wh, s)
    def draw_legend(yy):
        out, ly = [], yy + LS * ASC
        for kind, label, lines in rows:
            out += disc(kind, M + 20, ly - LS * 0.36, 20)
            out.append(runs(M + hang, ly, [(label + "  ", "av-bold", LS, P["ink"]), (lines[0], "av-med", LS, P["soft"])]))
            for ln in lines[1:]:
                ly += cont
                out.append(txt(M + hang, ly, ln, "av-med", LS, P["soft"]))
            ly += pitch
        return out
    blocks = [start, (wh, draw_window), (leg_h, draw_legend), close]
    over = stack(o, top, bottom, blocks, 22, 12, "one-screen")
    return o, over


def build(pr):
    slides, worst = [], 0
    for i, f in enumerate(FEATURES):
        for step, fn in enumerate((learn, one_screen if f.get("screen") else try_it)):
            o, over = fn(2 + 2 * i + step, f, pr)
            worst = max(worst, over)
            if over:
                print(f"  body {pr['body']}: {f['slug']} {'learn' if step == 0 else 'try'} over by "
                      f"{over:.0f}px", file=sys.stderr)
            kind = "learn" if step == 0 else ("one-screen" if f.get("screen") else "try")
            slides.append((f"{2 + 2 * i + step:02d}-{f['slug']}-{kind}",
                           page(o, " ".join(f["name"]).title())))
    return slides, worst


def render(svg_text, stem):
    os.makedirs(SVG_OUT, exist_ok=True)
    s = os.path.join(SVG_OUT, stem + ".svg")
    p = os.path.join(OUT, stem + ".png")
    with open(s, "w") as fh:
        fh.write(svg_text)
    subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), s, "-o", p], check=True)
    print(p)
    return p


def main():
    chosen = None
    for pr in PRESETS:
        slides, over = build(pr)
        print(f"preset body {pr['body']}: {'fits' if not over else f'over by {over:.0f}px'}", file=sys.stderr)
        if not over:
            chosen = (pr, slides)
            break
    try:
        with open(_CACHE_PATH, "w") as fh:
            json.dump(_DISK, fh)
    except OSError:
        pass
    if not chosen:
        sys.exit("no preset fits every slide at the 32 px floor: cut copy or split a slide")
    pr, slides = chosen
    print(f"preset: body {pr['body']} px, line height {pr['lh']}", file=sys.stderr)
    pngs = [render(cover(), "01-cover")]
    for stem, svg in slides:
        pngs.append(render(svg, stem))
    pdf = os.path.join(OUT, "claude-is-not-a-chat-box.pdf")
    subprocess.run(["magick", *pngs, "-units", "PixelsPerInch", "-density", "144", "-quality", "92",
                    "-compress", "jpeg", pdf], check=True)
    print(pdf)


if __name__ == "__main__":
    main()

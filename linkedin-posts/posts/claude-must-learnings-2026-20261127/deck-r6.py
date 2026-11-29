#!/usr/bin/env python3
"""
Round 6: the round-5 carousel, glanceable. Copy: 02-carousel-copy-r6.md, word for word.

Altaf on round 5 (2026-11-28): far too much text, no one spends minutes on a slide; the examples work
because they can be glanced at. What changes from r5:

    LEARN     every LEARN slide carries at most 50 words of prose, so it gets its own, larger type
              preset (body and the one line): one size for all six, the largest that fits all six.
    04        the uses become 7 icon tiles (icon + label, no sentence): the tiles carry the slide.
    05        the CSV-to-dashboard ask, and a redrawn artifact window with neutral sample data. The
              cron device leaves.
    06        the "formerly routines" what line is gone; a Preview chip sits in the tag row.
    07        the /schedule ask and click path stay; the gotcha card becomes a one-morning timeline.

TRY IT slides keep r5's preset (body 33). Part 2 (Altaf, 2026-11-28, copy r6 sections 08-14):

    palette   the TeachMeBro look (teachmebro-theme.md): white content slides, a light purple tint on
              the cover and the close, near-black type, the logo purple as accents only. Space
              Grotesk / Inter / JetBrains Mono.
    08-13     payoff visuals: 08 a power-up meter, 10 a loadout kit, 12 a hand-off lane; 09 an ask and a
              four-step chain, 11 the plugin, its ask and what Claude now does, 13 two lanes (you keep
              building, a subagent takes the interruption). Each TRY IT ends on a slim before / after.
    14        the close: kicker, the cover's bubble, Save / Share / Follow rows, the logo on a white tile.

    DECK_OUT=/some/dir python3 deck-r6.py                     # 14 PNGs + claude-is-not-a-chat-box.pdf
    DECK_THEME=classic DECK_OUT=/some/dir python3 deck-r6.py  # the round-3 #7C3AED palette (Instagram)

DECK_OUT is required, and a non-empty folder under exports/ is refused, so a published export is
never overwritten.

Text is measured with ImageMagick against the real font; a line that overflows its box stops the build.
"""
import functools
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# The output folder is always given: exports/ holds a published post's files, so a plain run must
# never write there.
OUT = os.environ.get("DECK_OUT")
if not OUT:
    sys.exit("DECK_OUT=<dir> is required (a new, empty folder). exports/ holds published files.")
if os.path.realpath(OUT).startswith(os.path.join(os.path.realpath(HERE), "exports") + os.sep) \
        and os.path.isdir(OUT) and os.listdir(OUT):
    sys.exit(f"DECK_OUT={OUT} is a non-empty exports folder: pick a new one.")
SVG_OUT = os.path.join(OUT, "svg")
W, H = 1080, 1350
M = 80                       # page margin
COL = W - 2 * M
NAME, HANDLE = "Altaf Shaikh", "@teachmebro"

# ---- palette: the TeachMeBro look (teachmebro-theme.md) ------------------------------------------
# Light, two surfaces: content slides (LEARN, TRY IT) on white, the cover and the close on a light
# purple tint #F1EDFD. Near-black type #1B1630, greys #5C5675. The logo purple #2900B5 is an accent
# only: the bubble, key words on a pale tint, numbers, rules, progress. Teal #0B6B63 for index
# numbers, green #1D7A3D for a result. Cards one step off the surface with a 2px edge; no grid.
TEACHMEBRO = dict(
    bg="#FFFFFF", grid=None, ink="#1B1630", soft="#5C5675",
    accent="#2900B5", on_accent="#FFFFFF", key="#2900B5", key_bg="#E9E4FF",
    now="#1B1630", past="#2900B5", track="#E1DBF2", rule="#E1DBF2", bullet="#2900B5",
    pill_bg="#E9E4FF", pill_text="#2900B5", bonus_bg="#FFFFFF", bonus_text="#0B6B63",
    band="#F1EDFD", band_text="#1B1630", band_num="#0B6B63", band_inset=False,
    f_bg="#FFFFFF", f_stroke="#E2DBF5", f_hair="#E2DBF5", f_raise="#F3F0FB",
    f_text="#1B1630", f_mute="#5C5675", f_dot="#5C5675", f_accent="#2900B5", f_on_accent="#FFFFFF",
    card="#F6F3FE", card_ink="#1B1630", card_mute="#5C5675", card_head="#2900B5", card_chip="#E9E4FF",
    card_line="#E2DBF5", line_hi="#2900B5", logo_tile="#FFFFFF", bar="#2900B5", bar_hi="#1D7A3D",
    ok="#1D7A3D", term="#FFFFFF", diff_add="#E3F3E6", charge="#CDEBD3",
    card_fill="#E9E4FF", card_rule="#D6CEEE", card_hi="#E3F3E6", btn="#2900B5", on_btn="#FFFFFF", split_line="#E2DBF5", split_off="#5C5675", use_num="#2900B5",
    chip_bg="#FFFFFF", chip_line="#DAD2F0", chip_sw=2, handoff_arrow="#2900B5", lane_tick="#1D7A3D",
    charge_edge="#1D7A3D", close_kicker="#2900B5", bare_row_icons=True, save_mark="#2900B5",
    save_outline=True)
# The tint surface for the cover and the close: the same roles, re-stepped for #F1EDFD.
TEACHMEBRO_TINT = dict(
    bg="#F1EDFD", card="#FFFFFF", card_line="#DAD2F0", f_bg="#FFFFFF", f_stroke="#DAD2F0",
    f_hair="#DAD2F0", track="#D6CEEE", rule="#D6CEEE", key_bg="#DED6FF", pill_bg="#DED6FF",
    card_chip="#DED6FF", band="#FFFFFF", band_inset=True)
# Faces: Space Grotesk 700 display and numbers, Inter 400 / 600 prose and labels, JetBrains Mono 500
# code and handles. Keys keep the template's names so the layout code reads the same in both themes.
TEACHMEBRO_FONTS = {
    "fut": ("Space-Grotesk-Bold", "Space Grotesk", 700, "normal"),
    "av-bold": ("Inter-SemiBold", "Inter", 600, "normal"),
    "av-demi": ("Inter-SemiBold", "Inter", 600, "normal"),
    "av-med": ("Inter-Regular", "Inter", 400, "normal"),
    "menlo": ("JetBrains-Mono-Medium", "JetBrains Mono", 500, "normal"),
    "menlo-b": ("JetBrains-Mono-Medium", "JetBrains Mono", 500, "normal"),
}

# ---- palette: classic, the round-3 #7C3AED purple (Instagram pack, 2026-11-28) -------------------
# Every role is the round-3 TEACHMEBRO dict (deck-r3.py / deck-r5.py, teachmebro-theme.md's first
# table) except the two round 6 added: the terminal pane, the deep pulled one step darker (#1E0846),
# and the diff's added line, the round-3 progress-unread #6527D6, because a brighter step than the
# frame hairline #4A2390 is what reads as "added" (the logo theme does the same with #3A1FB8). 08's
# charge cells take the round-3 progress-read #A27CF3, not the pale #C4B5FD: pale cells in the white
# tube read as an empty battery (round 4, and again in the Instagram critique).
CLASSIC = dict(
    bg="#7C3AED", grid="#8445EF", ink="#FFFFFF", soft="#EDE7FF",
    accent="#FFFFFF", on_accent="#7C3AED", key="#7C3AED", key_bg="#FFFFFF",
    now="#FFFFFF", past="#A27CF3", track="#6527D6", rule="#FFFFFF", bullet="#FFFFFF",
    pill_bg="#FFFFFF", pill_text="#7C3AED", bonus_bg="#2E1065", bonus_text="#FFFFFF",
    band="#2E1065", band_text="#FFFFFF", band_num="#C4B5FD",
    f_bg="#2E1065", f_stroke="#2E1065", f_hair="#4A2390", f_raise="#3D1A7A",
    f_text="#FFFFFF", f_mute="#C4B5FD", f_dot="#C4B5FD", f_accent="#C4B5FD", f_on_accent="#2E1065",
    card="#FFFFFF", card_ink="#2E1065", card_mute="#6D5BA8", bar="#C4B5FD", bar_hi="#7C3AED",
    ok="#FFFFFF", term="#1E0846", diff_add="#6527D6", charge="#A27CF3",
    card_head="#7C3AED", card_chip="#EDE7FF", card_line=None, line_hi="#FFFFFF", logo_tile="#FFFFFF",
    band_inset=False, card_fill="#EDE7FF", card_rule="#EDE7FF", card_hi="#EDE7FF",
    btn="#FFFFFF", on_btn="#2E1065", split_line="#FFFFFF", split_off="#FFFFFF", use_num="#EDE7FF",
    chip_bg="none", chip_line="#FFFFFF", chip_sw=3, handoff_arrow="#FFFFFF", lane_tick="#FFFFFF",
    charge_edge=None, close_kicker="#FFFFFF", bare_row_icons=False, save_mark="#FFFFFF",
    save_outline=False)

# DECK_THEME=logo (default: the LinkedIn deck) | classic (Instagram, the round-3 purple). Layout and
# copy are shared.
THEMES = dict(logo=TEACHMEBRO, classic=CLASSIC)
THEME = os.environ.get("DECK_THEME", "logo")
if THEME not in THEMES:
    sys.exit(f"DECK_THEME={THEME!r}: pick one of {', '.join(THEMES)}")
P = dict(THEMES[THEME])
BASE = dict(P)


def tint_surface(fn):
    """The surface rule: the cover, every section opener (each item's LEARN slide) and the close sit
    on the tint; every slide inside a section (TRY IT, a result) on the base. The feed alternates on
    its own, so no three slides in a row share a surface."""
    def wrapped(*a, **k):
        if THEME == "logo":
            P.update(TEACHMEBRO_TINT)
        try:
            return fn(*a, **k)
        finally:
            P.clear()
            P.update(BASE)
    return wrapped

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
         what="An agent in your repo: it reads, edits, runs and checks.",
         why="Editor, terminal and browser in one window.",
         uses=[("Learn a new repo.", "Ask how a request flows."),
               ("Fix a failing test.", "It runs, edits, reruns."),
               ("Plan first.", "Shift+Tab: a plan, no edits."),
               ("Ship it.", "Ask it to commit, then “create a pr”.")],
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
         line="Ask for [a thing], not an answer.",
         what="Claude builds it in a window beside the chat.",
         why="Something you can use, keep and share.",
         # the uses are tiles: icon + label, no sentence (copy r6). The last one spans the row.
         tiles=("What you can make",
                [("diagram", "Diagram"), ("dashboard", "Dashboard"), ("regex", "Regex tester"),
                 ("jsondiff", "JSON diff"), ("clock", "Cron previewer"), ("browser", "Page mock"),
                 ("spark", "App that calls Claude")]),
         try_=[("ask", ASK, "Here’s a CSV of 90 days of CI builds: date, branch, minutes, status. Make it a "
                            "dashboard: build time trend, pass rate, slowest branches, filter by branch.",
                "dashboard")],
         tip=("GOTCHA", "Artifacts start private. Share one that calls Claude and the usage counts against "
                        "each viewer’s own plan, not yours.")),
    dict(slug="scheduled-tasks", tag="FEATURE 03", name=["SCHEDULED TASKS"], status="PREVIEW",
         line="A prompt plus a trigger. It [runs in the cloud.]",
         what=None,
         why="Recurring work runs with the laptop closed.",
         chips=("Three triggers", ["Schedule", "API", "GitHub"]),
         uses=[("Review PRs on a clock.", "Every day at 9."),
               ("Triage new issues.", "On each new issue."),
               ("Draft release notes.", "On each release."),
               ("Run it from your pipeline.", "One HTTP POST.")],
         try_=[("ask", ASK + " Code", "/schedule daily PR review at 9am", "schedule"),
               ("click", "**Or click:** claude.ai/code/routines > New\u00a0task.")],
         # the gotcha card gives way to one morning, drawn (copy r6): the outcome, no stat
         morning=[("08:00", "closed", "You are not at your desk."),
                  ("09:00", "closed", "The PR review runs in the cloud."),
                  ("09:30", "open", "**Standup:** the review is already waiting.")],
         tip=None),
    # 08-13 (copy r6, sections 08-13): payoff visuals. LEARN keeps the one line, what and why; the uses
    # become a device (power-up meter, loadout, hand-off lane). TRY IT is one ask and what it sets off.
    dict(slug="connectors", tag="FEATURE 04", name=["CONNECTORS"],
         line="Every connector is another Infinity Stone. [Claude knows your whole stack.]",
         what="Connectors are MCP servers: Claude reads and acts in your tools.",
         why="No re-explaining context. It keeps your tools in step.",
         # the power-up meter: chips stack one by one, a generic bar rises to "full stack". Tool names
         # are plain wordmarks in the body face; every icon is a neutral glyph, never a brand mark
         power=dict(cap="FULL STACK",
                    chips=[("branch", "GitHub", "PRs and commits"),
                           ("ticket", "Jira", "creates, updates, moves tickets"),
                           ("alert", "Sentry", "reads the error"),
                           ("chat", "Slack", "reads the thread"),
                           ("doc", "Google Drive", "pulls the spec"),
                           ("mail", "Gmail", "finds the email"),
                           ("video", "Descript", "edits the video")]),
         flow=dict(ask=(ASK + " Code", "Fix the login-timeout ticket."),
                   chain=("What Claude runs",
                          [("ticket", "Reads the ticket", "Jira"),
                           ("code", "Changes the code", "Claude Code"),
                           ("pr", "Opens the PR", "GitHub"),
                           ("ticket", "Moves the ticket to In Review", "Jira")]),
                   before="paste the ticket, open the PR, update Jira by hand.", after="one ask.",
                   foot="Connect them once under Customize > Connectors. Set write tools to Needs approval.")),
    dict(slug="plugins", tag="FEATURE 05", name=["PLUGINS"],
         line="A connector gives Claude a tool. [A plugin gives it a skill set.]",
         what=None,
         why="Packed by someone who already solved it. One install, and your team runs the same setup.",
         # the loadout: one kit snaps five abilities on at once (08 stacks them one by one)
         loadout=[("slash", "Commands", "one word, whole workflow"),
                  ("book", "Skills", "know-how on demand"),
                  ("agents", "Subagents", "specialists on call"),
                  ("repeat", "Hooks", "runs every time"),
                  ("connectors", "MCP servers", "tools come wired")],
         flow=dict(plugin=("The plugin", "pr-review-toolkit",
                           "from the official marketplace. A kit of review agents, one install."),
                   ask=(ASK + " Code", "Review my changes before I open the PR."),
                   does=("What Claude now does",
                         ["Checks the tests cover the change", "Hunts silent failures",
                          "Checks the comments still match the code", "Suggests simpler code",
                          "Hands you one list of issues to fix"]),
                   before="your own checklist, prompted every time, rebuilt by each teammate.",
                   after="installed once, shared with the team.",
                   foot="Only install plugins you trust.")),
    dict(slug="background-subagents", tag="BONUS", name=["BACKGROUND", "SUBAGENTS"],
         line="Something breaks mid-feature. [Hand it off, keep building.]",
         what="A background subagent takes the side task in its own context.",
         why="You keep your train of thought. It reports back when done.",
         # each interruption drawn handed off: an arrow into the background lane
         handoff=["Token expired", "CI went red", "Flaky test", "Review comment", "Dependency alert",
                  "Doc lookup", "On-call log check"],
         flow=dict(main="Building the checkout feature...",
                   pop="CI went red: auth token expired.",
                   ask=(ASK + " Code", "Use a subagent to handle this in the background.\nI\u2019m staying on the feature."),
                   lane=["reads the CI log", "finds the expired token", "renews it", "reruns the tests"],
                   done="Reports back: done.",
                   before="stop, fix, lose the thread.", after="keep building.")),
]
N = 1 + 2 * len(FEATURES) + 1          # cover, six pairs, the close (copy r6: 14 slides)

# ---- fonts: key -> (ImageMagick name for measuring, svg family, weight, stretch) ------------------
CLASSIC_FONTS = {
    "fut": ("Futura-Condensed-ExtraBold", "Futura", 800, "condensed"),
    "av-bold": ("Avenir-Next-Bold", "Avenir Next", 700, "normal"),
    "av-demi": ("Avenir-Next-Demi-Bold", "Avenir Next", 600, "normal"),
    "av-med": ("Avenir-Next-Medium", "Avenir Next", 500, "normal"),
    "menlo": ("Menlo-Regular", "Menlo", 400, "normal"),
    "menlo-b": ("Menlo-Bold", "Menlo", 700, "normal"),
}
FONTS = TEACHMEBRO_FONTS if THEME == "logo" else CLASSIC_FONTS
# The type scale (px on the 1080 canvas; /3 for a 360 phone feed). NAME 112 puts SCHEDULED TASKS on
# one line (853 px), so only the bonus name takes two, and every name block starts in the same place.
NAME_SIZE = 112
TRY_NAME = 78               # BACKGROUND SUBAGENTS on one line: 877 px
if THEME == "logo":         # Space Grotesk runs wider than Futura Condensed: the same names, one line
    NAME_SIZE, TRY_NAME = 96, 68
LINE_SIZE, LINE_LH = 42, 58
MONO, MONO_LH = 30, 46       # the try-it terminal: 10 px on a 360 feed, the brief's mono floor
# TRY IT keeps round 5's preset (body 33), so the TRY slides render as they did and 05 / 07 fit to it.
TRY_PRESETS = [dict(body=32, lh=42)] if THEME == "logo" else [dict(body=33, lh=44)]   # Inter sets wider
# LEARN carries at most 50 words of prose now (copy r6), so it gets its own scale, roomiest first: the
# deck takes the first that fits all six LEARN slides. The one line stays a step above the body.
LEARN_PRESETS = [dict(body=b, lh=round(b * 1.3), line=round(b * 1.2), line_lh=round(b * 1.2 * 1.3))
                 for b in (41, 40, 39, 38, 37, 36)]
# Part 2 pins LEARN at 41, the size part 1 chose: 08's new device frees room, and a larger preset would
# re-flow 02-07, which the brief keeps as they were (only the palette re-colours them).
FOOT_Y = 1228
ROOM_BOT = FOOT_Y - 52

_CACHE_PATH = os.path.join(os.environ.get("TMPDIR", "/tmp"), f"deck-r6-measure-{THEME}.json")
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
    if not stroke and P["card_line"] and fill in (P["card"], P["f_bg"]):
        stroke, sw = P["card_line"], 2          # a card or frame one step off the surface keeps its 1px edge
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{sw}"'
    return f'<rect {a}/>'


def tick(x, y, s, color, sw=None):
    sw = sw or max(3, s * 0.16)
    return (f'<path d="M{x:.1f} {y - s*0.45:.1f} L{x + s*0.36:.1f} {y - s*0.08:.1f} '
            f'L{x + s:.1f} {y - s*0.85:.1f}" fill="none" stroke="{color}" stroke-width="{sw:.1f}" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def bookmark(x, y, h, color, outline=False):
    w = h * 0.72
    paint = (f'fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round"' if outline
             else f'fill="{color}"')
    return f'<path d="M{x} {y} H{x + w} V{y + h} L{x + w/2} {y + h*0.72} L{x} {y + h} Z" {paint}/>'


def arrow_circle(cx, cy, r, color):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{color}" stroke-width="4"/>'
            f'<path d="M{cx - r*0.42} {cy} H{cx + r*0.4} M{cx + r*0.08} {cy - r*0.32} L{cx + r*0.42} {cy} '
            f'L{cx + r*0.08} {cy + r*0.32}" fill="none" stroke="{color}" stroke-width="4" '
            f'stroke-linecap="round" stroke-linejoin="round"/>')


def page(body, title):
    bg = [f'<rect width="{W}" height="{H}" fill="{P["bg"]}"/>']
    if P["grid"]:          # grid=None draws no background shape
        bg = ['<defs><pattern id="g" width="54" height="54" patternUnits="userSpaceOnUse">'
              f'<path d="M54 0 H0 V54" fill="none" stroke="{P["grid"]}" stroke-width="1.5"/>'
              '</pattern></defs>'] + bg + [f'<rect width="{W}" height="{H}" fill="url(#g)"/>']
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
                    code=("menlo-b", round(size * 0.86), P["card_head"]), chip=P["card_chip"])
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
    groups = [[1]] + [[2 + 2 * i, 3 + 2 * i] for i in range(len(FEATURES))] + [[N]]
    g_in, g_out = 6, 18
    seg = (COL - g_out * (len(groups) - 1) - g_in * sum(len(g) - 1 for g in groups)) / N
    x = M
    for gi, g in enumerate(groups):
        for k, s in enumerate(g):
            fill = P["now"] if s == n else (P["past"] if s < n else P["track"])
            o.append(rect(x, 44, seg, 8, fill, r=4))
            x += seg + (g_in if k < len(g) - 1 else g_out)
    o.append(rect(M, FOOT_Y, COL, 3, P["rule"]))
    if n < N:          # the close carries the name in its signature block, so the footer drops it
        o.append(runs(M, 1290, [(NAME, "av-bold", 32, P["ink"]), ("  " + HANDLE, "av-med", 32, P["soft"])]))
    if n < N:
        o.append(arrow_circle(W - M - 30, 1278, 30, P["ink"]))
        o.append(txt(W - M - 84, 1294, f"{n} / {N}", "fut", 44, P["ink"], anchor="end", ls=1))
    else:
        o.append(bookmark(W - M - 30, 1252, 44, P["save_mark"], outline=P["save_outline"]))
        o.append(txt(W - M - 50, 1290, "SAVE IT", "av-bold", 28, P["ink"], anchor="end", ls=4))
        o.append(txt(W - M - 50 - width("SAVE IT", "av-bold", 28) - 44, 1294, f"{n} / {N}", "fut", 44,
                     P["ink"], anchor="end", ls=1))
    return o


def pill(x, y, label, fill, color, size=26, h=52, ls=5):
    w = width(label, "av-bold", size) + len(label) * ls + 2 * 26
    return [rect(x, y, w, h, fill, r=h / 2),
            txt(x + 26, y + h / 2 + size * 0.36, label, "av-bold", size, color, ls=ls)], w


# ---- cover: round 3, unchanged except the page count ----------------------------------------------
@tint_surface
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
    ins = 34 if P["band_inset"] else 0        # on the tint surface the band is an inset white card
    o.append(rect(M, band_top, COL, band_h, P["band"], r=20) if ins else rect(0, band_top, W, band_h, P["band"]))
    split = 400
    o.append(rect(M + ins + split - 26, band_top + top_pad + 4, 2, rows * rh - 22, P["f_hair"]))
    colx = [M + ins, M + ins + split]
    avail = [split - 66 - 36, COL - split - 66 - 2 * ins]
    for i, it in enumerate(COVER_ITEMS):
        c, r = i // 3, i % 3
        yy = band_top + top_pad + r * rh + 40
        num = f"0{i + 1}" if i < 5 else "+1"
        o.append(txt(colx[c], yy, num, "fut", 42, P["band_num"]))
        isz = 33 if ins else 36
        if width(it, "av-demi", isz) > avail[c]:
            sys.exit(f"overflow: cover item '{it}'")
        o.append(txt(colx[c] + 66, yy, it, "av-demi", isz, P["band_text"]))
    return page(o, "Claude is not a chat box.")


# ---- the shared head of a feature slide: tag, step marker, name -----------------------------------
def head(n, f, step, show_name=True):
    o = chrome(n)
    is_bonus = f["tag"] == "BONUS"
    p_, tw_ = pill(M, 92, f["tag"], P["bonus_bg"] if is_bonus else P["pill_bg"],
                   P["bonus_text"] if is_bonus else P["pill_text"])
    o += p_
    if f.get("status") and step == 0:
        # the feature's status as an outlined chip beside the tag: SCHEDULED TASKS fills 853 of 920 px at
        # 112, so the name's own line has no room (copy r6: a small Preview chip, no prose)
        st_ = f["status"]
        sw_ = width(st_, "av-bold", 22) + len(st_) * 4 + 40
        o.append(rect(M + tw_ + 14 + 1.5, 92 + 5.5, sw_ - 3, 41 - 3 + 3, "none", r=21, stroke=P["ink"], sw=3))
        o.append(txt(M + tw_ + 14 + 20, 92 + 26 + 22 * 0.36, st_, "av-bold", 22, P["ink"], ls=4))
    # step marker, right of the tag row: one pill in two halves, LEARN | TRY IT, this slide's half
    # filled - the tag pill's grammar, so the pairing reads at phone size (r3: the squares were cryptic)
    hs, ls_, hh = 24, 4, 52
    halves = ["LEARN", "TRY IT"]
    ws_ = [width(t, "av-bold", hs) + len(t) * ls_ + 44 for t in halves]
    x0 = W - M - sum(ws_)
    o.append(rect(x0 + 1.5, 93.5, sum(ws_) - 3, hh - 3, "none", r=(hh - 3) / 2, stroke=P["split_line"], sw=3))
    xx = x0
    for k, t in enumerate(halves):
        if k == step:
            o.append(rect(xx, 92, ws_[k], hh, P["pill_bg"], r=hh / 2))
        o.append(txt(xx + 22, 92 + hh / 2 + hs * 0.36, t, "av-bold", hs,
                     P["pill_text"] if k == step else P["split_off"], ls=ls_))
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
    # a line that wraps breaks before the key words when both halves fit, so the marker is one piece
    if len(lines) == 2 and "[" in line:
        k0 = len(line[:line.index("[")].split())
        words = plain.split()
        ends = [i + 1 for i, w_ in enumerate(words[:k0]) if w_.endswith(".")]
        k0 = ends[-1] if ends else k0             # and at the sentence end before them, when there is one
        n1 = len(lines[0].split())
        if k0 and n1 != k0:
            a, b_ = " ".join(words[:k0]), " ".join(words[k0:])
            if width(a, "av-demi", size) <= COL and width(b_, "av-demi", size) <= COL:
                lines = [a, b_]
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
            o.insert(0, rect(M, y + 2, 6, h - 4, P["bullet"], r=3))
        return o
    return h, draw


def use_block(lead, detail, size, lh, maxw, x, where):
    """A use on one line when it fits; otherwise the bold lead on its own line and the detail under it,
    so a wrap never strands one word of the detail after the lead (r6 draft-1: "One / HTTP POST.")."""
    lines, st = rich_lines(f"**{lead}** {detail}", size, maxw, "page", where)
    if len(lines) > 1:
        a, _ = rich_lines(f"**{lead}**", size, maxw, "page", where)
        c, _ = rich_lines(detail, size, maxw, "page", where)
        lines = a + c
    h = size * ASC + (len(lines) - 1) * lh + size * DESC
    def draw(y):
        return rich_draw(x, y + size * ASC, lines, st, lh)
    return h, draw


# ---- LEARN: one line, what it is, why you care, what you can do -----------------------------------
def learn_blocks(f, pr):
    b, lh = pr["body"], pr["lh"]
    blocks = []
    if f.get("what"):
        blocks.append(para_block(f["what"], b, lh, COL, M, where=f" [{f['slug']} what]"))
    blocks.append(para_block("**Why you care:** " + f["why"], b, lh, COL - 30, M + 30,
                             where=f" [{f['slug']} why]", bar=True))
    if f.get("chips"):
        label, chips = f["chips"]
        cs = round(b * 0.86)
        ch = round(cs * 1.9)
        def draw_chips(y, label=label, chips=chips):
            o = [txt(M, y + ch / 2 + b * 0.36, label, "av-bold", b, P["ink"])]
            x = M + width(label, "av-bold", b) + 22
            for c in chips:
                cw = width(c, "av-demi", cs) + 48
                o.append(rect(x, y + 2, cw, ch - 4, P["chip_bg"], r=(ch - 4) / 2, stroke=P["ink"], sw=3))
                o.append(txt(x + 24, y + ch / 2 + cs * 0.36, c, "av-demi", cs, P["ink"]))
                x += cw + 14
            if x > M + COL + 1:
                sys.exit(f"overflow: chips at {b}")
            return o
        blocks.append((ch, draw_chips))
    if f.get("tiles"):
        blocks.append(tiles_block(*f["tiles"], pr))
        return blocks
    # what you can do: a label with a rule, then numbered items, numerals in a hanging column
    lab_h = 30
    def draw_label(y):
        lw = width("WHAT YOU CAN DO", "av-bold", 26) + 15 * 5
        return [txt(M, y + 25, "WHAT YOU CAN DO", "av-bold", 26, P["ink"], ls=5),
                rect(M + lw + 18, y + 14, COL - lw - 18, 3, P["past"])]
    items = []
    hang = round(b * 1.9)
    for i, (lead, detail) in enumerate(f["uses"]):
        h, d = use_block(lead, detail, b, lh, COL - hang, M + hang, f" [{f['slug']} use {i+1}]")
        items.append((h, d, i))
    gap_i = round(b * 0.36)
    uses_h = lab_h + 16 + sum(h for h, _, _ in items) + gap_i * (len(items) - 1)
    def draw_uses(y):
        o = draw_label(y)
        yy = y + lab_h + 16
        for h, d, i in items:
            o += d(yy)
            o.append(txt(M, yy + b * ASC + 1, f"{i + 1:02d}", "fut", round(b * 1.12), P["use_num"]))
            yy += h + gap_i
        return o
    blocks.append((uses_h, draw_uses))
    return blocks


def section_label(y, label):
    lw = width(label.upper(), "av-bold", 26) + len(label) * 5
    return [txt(M, y + 25, label.upper(), "av-bold", 26, P["ink"], ls=5),
            rect(M + lw + 18, y + 14, COL - lw - 18, 3, P["past"])]


def tiles_block(label, tiles, pr):
    """Artifacts' uses as tiles (copy r6): a deep tile, the slide-3 white disc with its icon, the label
    under it. Three to a row; the last tile spans its row, icon and label side by side, so the odd
    seventh closes the grid instead of hanging off it."""
    b = pr["body"]
    cols, g = 3, 16
    tw = (COL - g * (cols - 1)) / cols
    ls_ = round(b * 0.8)                       # tile label: 10+ px on a 360 phone, the widest that fits
    while max(width(t, "av-demi", ls_) for _, t in tiles[:-1]) > tw - 28:
        ls_ -= 1
    th = round(ls_ * 5.3)
    dr = round(ls_ * 1.15)
    for _, t in tiles[:-1]:
        if width(t, "av-demi", ls_) > tw - 24:
            sys.exit(f"overflow: tile '{t}' at {ls_}")
    rows = (len(tiles) - 1 + cols - 1) // cols
    wide_h = round(ls_ * 3.3)
    lab_h = 30 + 18
    h = lab_h + rows * (th + g) + wide_h
    def draw(y):
        o = section_label(y, label)
        yy = y + lab_h
        for i, (kind, t) in enumerate(tiles[:-1]):
            r_, c_ = divmod(i, cols)
            x, ty = M + c_ * (tw + g), yy + r_ * (th + g)
            o.append(rect(x, ty, tw, th, P["f_bg"], r=20))
            o += disc(kind, x + tw / 2, ty + 24 + dr, dr)
            o.append(txt(x + tw / 2, ty + th - ls_ * 0.62, t, "av-demi", ls_, P["f_text"], anchor="middle"))
        kind, t = tiles[-1]
        wy = yy + rows * (th + g)
        # the seventh is the step up (the artifact becomes an app), so it is set in reverse: a white
        # tile with the purple disc, not a stretched filler (r6 hostile critic read it as a filled hole)
        o.append(rect(M, wy, COL, wide_h, P["card"], r=20))
        lw = width(t, "av-bold", ls_)
        gx = M + (COL - (2 * dr + 22 + lw)) / 2
        o += disc(kind, gx + dr, wy + wide_h / 2, dr, fill=P["card_head"], color=P["card"])
        o.append(txt(gx + 2 * dr + 22, wy + wide_h / 2 + ls_ * 0.36, t, "av-bold", ls_, P["card_ink"]))
        return o
    return h, draw


def learn(n, f, pr):
    o, y = head(n, f, 0)
    last = keyed_line(o, y + 30 + pr["line"], f["line"], f["slug"], size=pr["line"], lh=pr["line_lh"])
    over = stack(o, last + pr["line"] * DESC + 34, ROOM_BOT, learn_blocks(f, pr), 26, 60, f["slug"])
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
    # round 6: the Artifacts tiles, the dashboard, the morning timeline
    "diagram": '<rect x="2.5" y="3" width="8" height="6" rx="1.5"/><rect x="13.5" y="15" width="8" height="6" rx="1.5"/>'
               '<path d="M6.5 9 V18 H13.5 M10.5 15 L13.5 18 L10.5 21"/>',
    "dashboard": '<path d="M3 20.5 H21 M6.5 17 V12 M12 17 V5.5 M17.5 17 V9"/>',
    "regex": '<circle cx="5.5" cy="18" r="0.9"/><path d="M15 4 V16 M9.8 7 L20.2 13 M9.8 13 L20.2 7"/>',
    "jsondiff": '<path d="M7 3.5 C5 3.5 5 4.5 5 6.5 V9.5 C5 11 4 12 2.5 12 C4 12 5 13 5 14.5 V17.5 C5 19.5 5 20.5 7 20.5"/>'
                '<path d="M17 3.5 C19 3.5 19 4.5 19 6.5 V9.5 C19 11 20 12 21.5 12 C20 12 19 13 19 14.5 V17.5 C19 19.5 19 20.5 17 20.5"/>'
                '<path d="M9.5 9 H14.5 M12 6.5 V11.5 M9.5 15.5 H14.5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7 V12 L15.5 14"/>',
    "spark": '<rect x="2.5" y="4" width="19" height="16" rx="2.5"/>'
             '<path d="M12 7.5 L13.3 10.7 L16.5 12 L13.3 13.3 L12 16.5 L10.7 13.3 L7.5 12 L10.7 10.7 Z"/>',
    "cloud": '<path d="M17.5 19 H8.5 A5.5 5.5 0 1 1 9.6 8.1 A6 6 0 0 1 20.6 11.4 A3.8 3.8 0 0 1 17.5 19 Z"/>',
    "laptop_open": '<rect x="4.5" y="4.5" width="15" height="10.5" rx="1.5"/><path d="M2 18.5 H22"/>',
    "laptop_closed": '<rect x="3.5" y="13.5" width="17" height="3" rx="1"/><path d="M2 18.5 H22"/>',
    "repeat": '<path d="M17 2.5 L20.5 6 L17 9.5"/><path d="M3.5 11.5 V10 A4 4 0 0 1 7.5 6 H20.5"/>'
              '<path d="M7 21.5 L3.5 18 L7 14.5"/><path d="M20.5 12.5 V14 A4 4 0 0 1 16.5 18 H3.5"/>',
    # round 6 part 2: neutral glyphs for 08-14, never a brand mark
    "ticket": '<path d="M3 7 A2 2 0 0 1 5 5 H19 A2 2 0 0 1 21 7 V9.5 A2.5 2.5 0 0 0 21 14.5 V17 A2 2 0 0 1 19 19 H5 '
              'A2 2 0 0 1 3 17 V14.5 A2.5 2.5 0 0 0 3 9.5 Z"/><path d="M14.5 5 V7.5 M14.5 10.8 V13.2 M14.5 16.5 V19"/>',
    "alert": '<path d="M10.3 3.9 L2.4 17.5 A2 2 0 0 0 4.1 20.5 H19.9 A2 2 0 0 0 21.6 17.5 L13.7 3.9 A2 2 0 0 0 10.3 3.9 Z"/>'
             '<path d="M12 9.5 V13.5 M12 17 H12.01"/>',
    "doc": '<path d="M14 2.5 H6.5 A2 2 0 0 0 4.5 4.5 V19.5 A2 2 0 0 0 6.5 21.5 H17.5 A2 2 0 0 0 19.5 19.5 V8 Z"/>'
           '<path d="M14 2.5 V8 H19.5 M8.5 13 H15.5 M8.5 17 H15.5"/>',
    "mail": '<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M3 6.5 L12 13 L21 6.5"/>',
    "video": '<rect x="2.5" y="5.5" width="13.5" height="13" rx="2"/><path d="M16 10.2 L21.5 7.2 V16.8 L16 13.8 Z"/>',
    "code": '<path d="M8 7 L3 12 L8 17 M16 7 L21 12 L16 17 M13.5 4.5 L10.5 19.5"/>',
    "pr": '<circle cx="6" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="18" r="2.5"/>'
          '<path d="M6 8.5 V15.5 M18 15.5 V9 A3 3 0 0 0 15 6 H11 M13.5 3.5 L11 6 L13.5 8.5"/>',
    "slash": '<rect x="3" y="3.5" width="18" height="17" rx="3"/><path d="M14.5 7.5 L9.5 16.5"/>',
    "book": '<path d="M4 19 V5 A2 2 0 0 1 6 3 H20 V17 H6 A2 2 0 0 0 4 19 A2 2 0 0 0 6 21 H20 V17"/><path d="M9 7.5 H15"/>',
    "agents": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20 A6.5 6.5 0 0 1 15.5 20"/>'
              '<path d="M15.5 4.6 A3.5 3.5 0 0 1 15.5 11.4 M18 14.2 A6.5 6.5 0 0 1 21.5 20"/>',
    "package": '<path d="M21 7.5 L12 2.8 L3 7.5 V16.5 L12 21.2 L21 16.5 Z"/><path d="M3 7.5 L12 12.2 L21 7.5 M12 12.2 V21.2 M7.5 5.2 L16.5 9.9"/>',
    "lock": '<rect x="4.5" y="10.5" width="15" height="10.5" rx="2"/><path d="M8 10.5 V7.5 A4 4 0 0 1 16 7.5 V10.5"/>',
    "save": '<path d="M6 3.5 H18 V21 L12 16.5 L6 21 Z"/>',
    "share": '<circle cx="18" cy="5" r="2.6"/><circle cx="6" cy="12" r="2.6"/><circle cx="18" cy="19" r="2.6"/>'
             '<path d="M8.3 10.8 L15.7 6.2 M8.3 13.2 L15.7 17.8"/>',
    "follow": '<circle cx="9" cy="8" r="4"/><path d="M2 21 A7 7 0 0 1 16 21 M19.5 7.5 V14.5 M16 11 H23"/>',
    "arrow": '<path d="M4 12 H20 M14 6 L20 12 L14 18"/>',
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
            icon(kind, cx, cy, r * 1.3, color or P["card_head"], sw=2.7)]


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
            o.append(rect(tx, y + 156, tw, 66, P["card_fill"], r=10))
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


DASH = dict(title="CI builds, last 90 days", branch="Branch: all", range="Last 90 days",
            kpis=[("Builds", "1,284"), ("Pass rate", "92%"), ("Median", "7.4 min")],
            # build minutes by week: a gentle rise, then a drop (sample data, copy r6)
            trend=[6.6, 6.8, 7.0, 7.3, 7.5, 7.9, 8.2, 8.6, 8.9, 9.1, 8.3, 7.5, 7.1],
            slow=[("feature/search", 1.0), ("release/2.4", 0.82), ("main", 0.66), ("fix/cache", 0.52)])


def r_dashboard(h=300):
    """The artifact the ask makes, redrawn in the deck's purple: a white window with a title bar, a
    branch filter and a date chip, three KPI tiles, a line chart and a bar chart. Every value is the
    copy file's sample set, labelled "sample data" in the window; nothing comes from a real dashboard."""
    d = DASH
    def draw(x, y, w):
        o = [rect(x, y, w, h, P["card"], r=18)]
        px, pw = x + 24, w - 48
        # title bar: title, Artifact tag, Share
        tb = 56
        o.append(txt(px, y + 38, d["title"], "av-bold", 26, P["card_ink"]))
        ax = px + width(d["title"], "av-bold", 26) + 14
        aw = width("Artifact", "av-demi", 19) + 26
        o.append(rect(ax, y + 16, aw, 30, "none", r=15, stroke=P["card_mute"], sw=2))
        o.append(txt(ax + aw / 2, y + 37, "Artifact", "av-demi", 19, P["card_mute"], anchor="middle"))
        sw_ = width("Share", "av-bold", 20) + 36
        o.append(rect(px + pw - sw_, y + 14, sw_, 34, P["card_head"], r=17))
        o.append(txt(px + pw - sw_ / 2, y + 38, "Share", "av-bold", 20, P["card"], anchor="middle"))
        o.append(rect(x, y + tb, w, 2, P["card_rule"]))
        # body: KPI tiles stacked on the left; on the right the controls, then the two charts
        by = y + tb + 18
        bh = y + h - 20 - by
        kw, kg = 250, 12
        kh = (bh - 2 * kg) / 3
        for i, (lab, val) in enumerate(d["kpis"]):
            ky = by + i * (kh + kg)
            o.append(rect(px, ky, kw, kh, P["card_fill"], r=12))
            o.append(txt(px + 16, ky + kh / 2 + 7, lab, "av-demi", 19, P["card_mute"]))
            o.append(txt(px + kw - 16, ky + kh / 2 + 11, val, "av-bold", 30, P["card_ink"], anchor="end"))
        rx0 = px + kw + 24
        ch = 36
        dw = width(d["branch"], "av-demi", 20) + 60
        o.append(rect(rx0, by, dw, ch, "none", r=9, stroke=P["card_mute"], sw=2))
        o.append(txt(rx0 + 14, by + 25, d["branch"], "av-demi", 20, P["card_ink"]))
        o.append(icon("chev", rx0 + dw - 22, by + ch / 2, 18, P["card_ink"], sw=2.6))
        rw = width(d["range"], "av-demi", 20) + 32
        o.append(rect(rx0 + dw + 12, by, rw, ch, P["card_fill"], r=ch / 2))
        o.append(txt(rx0 + dw + 12 + rw / 2, by + 25, d["range"], "av-demi", 20, P["card_ink"], anchor="middle"))
        o.append(txt(px + pw, by + 25, "sample data", "av-demi", 20, P["card_mute"], anchor="end"))
        cy0 = by + ch + 18                       # the charts' top
        cw = (px + pw - rx0 - 28) / 2
        # line chart: build minutes by week
        o.append(txt(rx0, cy0 + 16, "Build minutes by week", "av-demi", 19, P["card_mute"]))
        gy0, gy1 = cy0 + 30, by + bh
        o.append(rect(rx0, gy1, cw, 2, P["card_rule"]))
        lo, hi = min(d["trend"]) - 0.6, max(d["trend"]) + 0.3
        pts = [(rx0 + 6 + i * (cw - 12) / (len(d["trend"]) - 1),
                gy1 - 6 - (v - lo) / (hi - lo) * (gy1 - gy0 - 6)) for i, v in enumerate(d["trend"])]
        area = f"M{pts[0][0]:.1f} {gy1:.1f} " + " ".join(f"L{a:.1f} {b_:.1f}" for a, b_ in pts) + f" L{pts[-1][0]:.1f} {gy1:.1f} Z"
        o.append(f'<path d="{area}" fill="{P["card_fill"]}"/>')
        o.append('<path d="M' + " L".join(f"{a:.1f} {b_:.1f}" for a, b_ in pts) +
                 f'" fill="none" stroke="{P["card_head"]}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>')
        o.append(f'<circle cx="{pts[-1][0]:.1f}" cy="{pts[-1][1]:.1f}" r="6" fill="{P["card_head"]}"/>')
        # bar chart: slowest branches, a label column and the bars beside it
        bx0 = rx0 + cw + 28
        o.append(rect(bx0 - 14, cy0, 2, gy1 - cy0, P["card_rule"]))
        o.append(txt(bx0, cy0 + 16, "Slowest branches", "av-demi", 19, P["card_mute"]))
        rows = len(d["slow"])
        rp = (gy1 - gy0 + 6) / rows
        lw = max(width(nm, "menlo-b", 15) for nm, _ in d["slow"]) + 10
        for i, (name, frac) in enumerate(d["slow"]):
            ry = gy0 + i * rp
            o.append(txt(bx0, ry + rp / 2 + 5, name, "menlo-b", 15, P["card_ink"]))
            o.append(rect(bx0 + lw, ry + rp / 2 - 7, (cw - lw) * frac, 14, P["bar_hi"], r=4))
        return o
    return h, draw


RESULTS = dict(cron=r_cron, schedule=r_schedule, dashboard=r_dashboard)


def ask_block(label, message, result, pr, res_h=None):
    """The ask: a chat message in a prompt box, a send arrow, never a $ or a > prompt (copy r5)."""
    b, lh = pr["body"], pr["lh"]
    inner = COL - 2 * FR_PAD
    bp = 26                                    # prompt-box padding
    lines = [ln for part in message.split("\n")             # a \n in the copy is a line the asker typed
             for ln in wrap(part, "av-med", b, inner - 2 * bp, f" [ask '{message[:20]}']")]
    text_h = b * ASC + (len(lines) - 1) * lh + b * DESC
    lab_h, btn = 32, 52
    box_h = bp + text_h + 22 + btn + 16
    res = (RESULTS[result](res_h) if res_h else RESULTS[result]()) if result else None
    sep = 30
    window_res = result == "dashboard"           # a window under the box: no hairline, 20 px under it
    if window_res:
        h = FR_PAD + lab_h + 20 + box_h + 20 + res[0] + FR_PAD - 6
    else:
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
        o.append(f'<circle cx="{sx:.1f}" cy="{cy:.1f}" r="{btn / 2}" fill="{P["btn"]}"/>')
        o.append(icon("send", sx, cy, 30, P["on_btn"], sw=2.8))
        if res and window_res:
            o += res[1](x + FR_PAD, by + box_h + 20, inner)
        elif res:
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
                o.append(rect(x + FR_PAD + inner - bw, cy - 21, bw, 42, P["btn"], r=21))
                o.append(txt(x + FR_PAD + inner - bw / 2, cy + 9, "Connect", "av-bold", 26, P["on_btn"], anchor="middle"))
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
            o.append(txt(M + pad, y + pad + 24, kind, "av-bold", 26, P["card_head"], ls=5))
        o += rich_draw(M + pad, y + pad + lab_h + 18 + b * ASC, lines, st, lh)
        return o
    return h, draw


def morning_card(f, pr):
    """07's close (copy r6): one morning, drawn. A rail with three stops; the 09:00 stop is the cloud
    run, the 09:30 stop the payoff. Laptop state is an icon and its word; an every-day mark at the top.
    The outcome and the time given back, no number."""
    b, lh = pr["body"], pr["lh"]
    pad = 34
    rail_x = M + pad + 24
    tcol = rail_x + 24 + 20                      # the time
    tw_ = width("00:00", "menlo-b", 30)
    lap_w = 48 + 10 + width("closed", "av-demi", 27)
    capx = tcol + tw_ + 26
    capw = M + COL - pad - lap_w - 24 - capx
    rows = []
    for t, state, cap in f["morning"]:
        lines, st = rich_lines(cap, b, capw, "card", f" [{f['slug']} morning]")
        rows.append((t, state, lines, st, max(64, b * ASC + (len(lines) - 1) * lh + b * DESC + 26)))
    lab_h = 30
    h = pad + lab_h + 26 + sum(r[4] for r in rows) + pad - 10
    def draw(y):
        o = [rect(M, y, COL, h, P["card"], r=24)]
        o.append(txt(M + pad, y + pad + 24, "ONE MORNING", "av-bold", 26, P["card_head"], ls=5))
        ew = width("every day", "av-demi", 24)
        o.append(txt(M + COL - pad, y + pad + 23, "every day", "av-demi", 24, P["card_ink"], anchor="end"))
        o.append(icon("repeat", M + COL - pad - ew - 22, y + pad + 15, 28, P["card_head"], sw=2.4))
        yy = y + pad + lab_h + 26
        mids = []
        for i, (t, state, lines, st, rh) in enumerate(rows):
            mid = yy + 6 + b * ASC * 0.62            # the first line's x-height centre
            mids.append(mid)
            if i == len(rows) - 1:                  # the payoff row sits on a lavender band
                o.append(rect(M + pad - 14, yy - 10, COL - 2 * pad + 28, rh - 2, P["card_hi"], r=14))
            o.append(txt(tcol, yy + 6 + b * ASC, t, "menlo-b", 30, P["card_ink"]))
            o += rich_draw(capx, yy + 6 + b * ASC, lines, st, lh)
            lx = M + COL - pad - lap_w
            # laptop state: 27 px (9 on a phone; 22 was unreadable, r6 user critic)
            o.append(icon("laptop_" + state, lx + 24, mid - 2, 48, P["card_mute"], sw=2.4))
            o.append(txt(lx + 58, mid + 9, state, "av-demi", 27, P["card_mute"]))
            yy += rh
        o.insert(1, rect(rail_x - 2, mids[0], 4, mids[-1] - mids[0], P["card_rule"], r=2))
        # stops: hollow at 08:00, the cloud run at 09:00, a tick at 09:30
        o.append(f'<circle cx="{rail_x}" cy="{mids[0]:.1f}" r="11" fill="{P["card"]}" stroke="{P["card_mute"]}" stroke-width="3"/>')
        o.append(f'<circle cx="{rail_x}" cy="{mids[1]:.1f}" r="22" fill="{P["card_head"]}"/>')
        o.append(icon("cloud", rail_x, mids[1], 26, P["card"], sw=2.4))
        o.append(f'<circle cx="{rail_x}" cy="{mids[2]:.1f}" r="22" fill="{P["card_head"]}"/>')
        o.append(tick(rail_x - 9, mids[2] + 7, 18, P["card"], sw=3.4))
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
    if f.get("morning"):
        blocks.append(morning_card(f, pr))
    if f.get("tip"):
        blocks.append(tip_card(f, pr))
    # 05's dashboard takes the room the other blocks leave (clamped), so the window is as large as it can be
    dash = [i for i, it in enumerate(f["try_"]) if it[0] == "ask" and it[3] == "dashboard"]
    if dash:
        it = f["try_"][dash[0]]
        base = ask_block(it[1], it[2], it[3], pr, res_h=1)[0] - 1
        others = sum(bh for bh, _ in blocks) - blocks[dash[0]][0]
        res_h = min(330, ROOM_BOT - (y + 52) - others - base - 34 * (len(blocks) - 1))
        if os.environ.get("DECK_DEBUG"):
            print(f"  {f['slug']}: dashboard {res_h:.0f}px", file=sys.stderr)
        if res_h < 230:
            return o, 230 - res_h
        blocks[dash[0]] = ask_block(it[1], it[2], it[3], pr, res_h=res_h)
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
    o.append(rect(tx + tw[0], y + tb / 2 - th / 2, tw[1], th, P["btn"], r=th / 2))
    o.append(txt(tx + 14, y + tb / 2 + 7, "Chat", "av-demi", 19, P["f_mute"]))
    o.append(txt(tx + tw[0] + 14, y + tb / 2 + 7, "Code", "av-demi", 19, P["on_btn"]))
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
    o.append(f'<circle cx="{px0 - 40}" cy="{my}" r="16" fill="{P["btn"]}"/>')
    o.append(icon("send", px0 - 40, my, 18, P["on_btn"], sw=3))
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
            o.append(rect(fx, fy - 13, 110, 8, P["card_fill"], r=4))
            o.append(rect(fx, fy + 1, bw - 150, 12, P["card_fill"], r=4))
            o.append(rect(bx0 + bw - 96, fy - 13, 78, 26, P["card_head"], r=7))
        elif kind == "diff":                # one line out, one in
            rows = [("-", P["f_hair"], 150), ("+", P["diff_add"], 210)]
            for i, (sg, fill, ln) in enumerate(rows):
                ry = body + 3 + i * 18
                o.append(rect(bx0, ry, bw, 15, fill, r=3))
                o.append(txt(bx0 + 6, ry + 13, sg, "menlo-b", 16, P["f_text"]))
                o.append(rect(bx0 + 26, ry + 5, ln, 5, P["f_mute"], r=2.5))
        else:                               # the terminal: the test run, passing
            o.append(rect(px0 + 10, body - 2, pw_ - 20, ph - hh - 8, P["term"], r=8))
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


# ==== round 6 part 2: 08-13 as payoff visuals, 14 the close ========================================
# LEARN keeps the system above the device (tag, name, one line, what, why at the LEARN preset); the
# device takes the room left, so its rows grow to fill it. TRY IT is the ask and what it sets off,
# then one slim before / after and a small footnote.

def line_size(f, pr):
    """The one line at the LEARN size; a half wider than the column steps it down 1 px (08's first
    sentence is 958 px at 49), so the line still breaks at its sentence end and the marker stays whole."""
    a, b_ = f["line"].split("[", 1)
    a, b_ = a.strip(), b_.replace("]", "").strip()
    size = pr["line"]
    while size > 40 and max(width(a, "av-demi", size), width(b_, "av-demi", size)) > COL:
        size -= 1
    return size


def learn_top(n, f, pr):
    o, y = head(n, f, 0)
    ls = line_size(f, pr)
    last = keyed_line(o, y + 30 + ls, f["line"], f["slug"], size=ls, lh=round(ls * 1.3))
    blocks = []
    if f.get("what"):
        blocks.append(para_block(f["what"], pr["body"], pr["lh"], COL, M, where=f" [{f['slug']} what]"))
    blocks.append(para_block("**Why you care:** " + f["why"], pr["body"], pr["lh"], COL - 30, M + 30,
                             where=f" [{f['slug']} why]", bar=True))
    return o, last + ls * DESC + 34, blocks


def device_room(top, blocks, gap):
    return ROOM_BOT - top - sum(h for h, _ in blocks) - gap * len(blocks)


def power_block(spec, room):
    """08: the power-up meter. A deep panel; the connector chips stack from the bottom up, the first
    one added at the base; beside them one power bar, a charged cell for every chip, so the bar is
    full exactly when the stack is; the cap is FULL STACK (r6b critics read r1's wedge as a chart). Slots, a meter, a level-up: no
    gauntlet, no stones, no brand mark."""
    chips = spec["chips"]
    pad, cap_h, mw = 22, 44, 76
    pitch = max(52, min(78, (room - 2 * pad - cap_h - 22) / len(chips)))
    h = 2 * pad + cap_h + 22 + pitch * len(chips)
    ws, ps = 31, 30                                  # wordmark, payoff: 10.3 / 10 px on a 360 feed
    word_w = max(width(w_, "av-bold", ws) for _, w_, _ in chips)
    def draw(y):
        o = [rect(M, y, COL, h, P["f_bg"], r=24)]
        tx = M + COL - pad - mw                       # the meter's left edge
        cx0, cx1 = M + pad, tx - 18                   # the chip column
        # the cap: FULL STACK on a white pill, an up arrow before it, right-aligned over the meter
        cw = width(spec["cap"], "av-bold", 24) + len(spec["cap"]) * 4 + 44
        o.append(rect(M + COL - pad - cw, y + pad, cw, cap_h, P["card"], r=cap_h / 2))
        o.append(txt(M + COL - pad - cw + 22, y + pad + cap_h / 2 + 24 * 0.36, spec["cap"], "av-bold", 24,
                     P["card_head"], ls=4))
        top = y + pad + cap_h + 22
        k = len(chips)
        for i, (kind, word, pay) in enumerate(chips):     # i = 0 is the base of the stack
            ry = top + (k - 1 - i) * pitch
            ch = pitch - 10
            cy = ry + ch / 2
            # a slot, outlined on the deep: the violet payoff keeps 4.63 there (4.02 on the raised fill)
            o.append(rect(cx0 + 1, ry + 1, cx1 - cx0 - 2, ch - 2, P["f_bg"], r=14, stroke=P["f_hair"], sw=2))
            dr = min(22, ch * 0.4)
            o += disc(kind, cx0 + 14 + dr, cy, dr)
            wx0 = cx0 + 14 + 2 * dr + 18
            o.append(txt(wx0, cy + ws * 0.36, word, "av-bold", ws, P["f_text"]))
            px_ = wx0 + word_w + 22
            if px_ + width(pay, "av-med", ps) > cx1 - 14:
                sys.exit(f"overflow: power chip '{word}'")
            o.append(txt(px_, cy + ps * 0.36, pay, "av-med", ps, P["soft"]))
            # where this chip's charge ends: a notch across the bar (r6b round 3: separate white cells
            # read as empty checkboxes, so the bar is one solid fill and the chips only mark it)
            o.append(rect(tx + 9, ry + 3, mw - 18, ch - 6, P["charge"], r=7, stroke=P["charge_edge"], sw=2))
        # the bar: a white tube round the cells, a terminal nub on top; the cells are the charge, in the
        # logo's violet (round 4: white cells in a white tube read as empty, a 0% battery)
        o.insert(1, rect(tx + 1.5, top - 6 + 1.5, mw - 3, k * pitch - 10 + 12 - 3, "none", r=14,
                         stroke=P["line_hi"], sw=3))
        o.insert(1, rect(tx + mw / 2 - 16, top - 16, 32, 10, P["line_hi"], r=3))
        return o
    return h, draw


def loadout_block(items, room):
    """10: the loadout. One kit, a white case with a handle, holds five slots on one spine: the
    plugin's mark at the top of the spine, every slot snapped onto it at once (08 stacks one by one)."""
    pad, handle = 28, 34
    pitch = max(76, min(104, (room - handle - 2 * pad - 76) / len(items)))
    h = handle + 2 * pad + 76 + pitch * len(items) - 12
    ns, ps = 33, 30                                  # ability 11 px, payoff 10 px on a 360 feed
    if THEME == "logo":                              # Inter sets wider than Avenir
        ns, ps = 32, 29
    name_w = max(width(nm, "av-bold", ns) for _, nm, _ in items)
    def draw(y):
        cy0 = y + handle
        hw = 230
        o = [f'<path d="M{W / 2 - hw / 2:.1f} {cy0 + 6:.1f} V{y + 12:.1f} A12 12 0 0 1 {W / 2 - hw / 2 + 12:.1f} {y:.1f} '
             f'H{W / 2 + hw / 2 - 12:.1f} A12 12 0 0 1 {W / 2 + hw / 2:.1f} {y + 12:.1f} V{cy0 + 6:.1f}" fill="none" '
             f'stroke="{P["line_hi"]}" stroke-width="14" stroke-linecap="round"/>',
             rect(M, cy0, COL, h - handle, P["card"], r=28)]
        sx = M + pad + 34                            # the spine
        top = cy0 + pad
        o.append(f'<circle cx="{sx}" cy="{top + 34:.1f}" r="34" fill="{P["card_head"]}"/>')
        o.append(icon("package", sx, top + 34, 38, P["card"], sw=2.4))
        ry0 = top + 76 + 10
        mids = [ry0 + i * pitch + (pitch - 12) / 2 for i in range(len(items))]
        o.append(rect(sx - 5, top + 60, 10, mids[-1] - top - 60, P["card_head"], r=5))
        x0 = sx + 54
        for i, (kind, nm, pay) in enumerate(items):
            ry, sh = ry0 + i * pitch, pitch - 12
            cy = ry + sh / 2
            o.append(rect(sx, cy - 5, x0 - sx, 10, P["card_head"]))
            o.append(rect(x0, ry, M + COL - pad - x0, sh, P["f_bg"], r=16))
            dr = min(26, sh * 0.36)
            o += disc(kind, x0 + 18 + dr, cy, dr)
            nx = x0 + 18 + 2 * dr + 20
            o.append(txt(nx, cy + ns * 0.36, nm, "av-bold", ns, P["f_text"]))
            px_ = nx + name_w + 24
            if px_ + width(pay, "av-med", ps) > M + COL - pad - 70:
                sys.exit(f"overflow: loadout '{nm}'")
            o.append(txt(px_, cy + ps * 0.36, pay, "av-med", ps, P["soft"]))
            # snapped in: a tick, not a lock (r6b user critic read the lock as a paywall)
            o.append(tick(M + COL - pad - 52, cy + 8, 26, P["f_text"], sw=4))
        return o
    return h, draw


def handoff_block(chips, room):
    """12: every interruption leaves you. A column of outlined chips, each with its arrow into the
    background lane on the right, where a subagent picks it up and its row runs to a tick: handed off,
    worked, reported. The lane's name sits on a tab over its top-right corner, in the gap above the
    block, so all seven rows get the height (r6b critics: the two-sided r1 read as a random split)."""
    cs = 29
    pitch = max(50, min(66, (room - 12) / len(chips)))
    ch = min(48, pitch - 11)
    h = pitch * len(chips) + 12 - (pitch - ch)
    cw = max(width(c, "av-demi", cs) for c in chips) + 48
    lane_x = M + cw + 120
    def draw(y):
        tw = width("BACKGROUND", "av-bold", 23) + 10 * 3 + 44
        o = [rect(M + COL - tw, y - 30, tw, 54, P["f_bg"], r=14),
             rect(lane_x, y, M + COL - lane_x, h, P["f_bg"], r=24),
             txt(M + COL - tw / 2, y - 3, "BACKGROUND", "av-bold", 23, P["f_text"], anchor="middle", ls=3)]
        for i, c in enumerate(chips):
            cy = y + 6 + i * pitch + ch / 2
            o.append(rect(M + 1.5, cy - ch / 2 + 1.5, cw - 3, ch - 3, P["chip_bg"], r=(ch - 3) / 2, stroke=P["chip_line"], sw=P["chip_sw"]))
            o.append(txt(M + 24, cy + cs * 0.36, c, "av-demi", cs, P["ink"]))
            ax0, ax1 = M + cw + 14, lane_x + 34
            o.append(f'<path d="M{ax0:.1f} {cy:.1f} H{ax1:.1f} M{ax1 - 12:.1f} {cy - 11:.1f} L{ax1:.1f} {cy:.1f} '
                     f'L{ax1 - 12:.1f} {cy + 11:.1f}" fill="none" stroke="{P["handoff_arrow"]}" stroke-width="3.5" '
                     f'stroke-linecap="round" stroke-linejoin="round"/>')
            dx = lane_x + 64
            # the subagent runs its row to the end: a solid violet run, then the white tick (done)
            o.append(rect(dx, cy - 3, M + COL - 70 - dx, 6, P["f_mute"], r=3))
            o += disc("agents", dx, cy, min(21, ch * 0.5))
            o.append(tick(M + COL - 54, cy + 9, 26, P["lane_tick"], sw=4.5))
        return o
    return h, draw


def learn_device(n, f, pr):
    o, top, blocks = learn_top(n, f, pr)
    room = device_room(top, blocks, 26)
    if f.get("power"):
        blocks.append(power_block(f["power"], room))
    elif f.get("loadout"):
        blocks.append(loadout_block(f["loadout"], room))
    else:
        blocks.append(handoff_block(f["handoff"], room))
    over = stack(o, top, ROOM_BOT, blocks, 26, 40, f["slug"])
    return o, over


# ---- TRY IT, part 2: the chain, the plugin, the two lanes; a slim before / after; a footnote -------
def chain_block(label, steps):
    """09: what Claude runs, one rail, four numbered stops, each tagged with the tool it touches."""
    b, pitch, lab_h = 33, 72, 48
    h = lab_h + pitch * len(steps) - 16
    tag_s = 28
    def draw(y):
        o = section_label(y, label)
        top = y + lab_h
        mids = [top + i * pitch + 28 for i in range(len(steps))]
        o.append(rect(M + 26, mids[0], 4, mids[-1] - mids[0], P["past"], r=2))
        for i, (kind, text, tool) in enumerate(steps):
            cy = mids[i]
            o.append(f'<circle cx="{M + 28}" cy="{cy:.1f}" r="26" fill="{P["card"]}"/>')
            o.append(txt(M + 28, cy + 12, str(i + 1), "fut", 34, P["card_head"], anchor="middle"))
            o.append(txt(M + 76, cy + b * 0.36, text, "av-demi", b, P["ink"]))
            tw = width(tool, "av-demi", tag_s) + 84
            tx = M + COL - tw
            if M + 76 + width(text, "av-demi", b) + 20 > tx:
                sys.exit(f"overflow: chain step '{text}'")
            o.append(rect(tx, cy - 23, tw, 46, P["f_bg"], r=23))
            o.append(icon(kind, tx + 32, cy, 26, P["f_mute"], sw=2.4))
            o.append(txt(tx + 56, cy + tag_s * 0.36, tool, "av-demi", tag_s, P["f_text"]))
        return o
    return h, draw


def before_after(before, after, size=28):
    """One slim strip: BEFORE in the quiet tint, AFTER in white and bold; a rule over it."""
    ls_ = 4
    lab_w = max(width(t, "av-bold", 24) + len(t) * ls_ for t in ("BEFORE", "AFTER")) + 26
    lb = wrap(before, "av-med", size, COL - lab_w, " [before]")
    la = wrap(after, "av-bold", size, COL - lab_w, " [after]")
    lh = round(size * 1.3)
    h = 22 + size * ASC + (len(lb) + len(la) - 1) * lh + 10 + size * DESC
    def draw(y):
        o = [rect(M, y, COL, 3, P["past"])]
        yy = y + 22 + size * ASC
        o.append(txt(M, yy - 1, "BEFORE", "av-bold", 24, P["soft"], ls=ls_))
        for ln in lb:
            o.append(txt(M + lab_w, yy, ln, "av-med", size, P["soft"]))
            yy += lh
        yy += 10
        o.append(txt(M, yy - 1, "AFTER", "av-bold", 24, P["ink"], ls=ls_))
        for ln in la:
            o.append(txt(M + lab_w, yy, ln, "av-bold", size, P["ink"]))
            yy += lh
        return o
    return h, draw


def foot_block(text, size=27):
    lines, st = rich_lines(text, size, COL, where=" [footnote]")
    st = dict(st, body=(st["body"][0], size, P["soft"]), lead=(st["lead"][0], size, P["soft"]))
    lh = round(size * 1.3)
    h = size * ASC + (len(lines) - 1) * lh + size * DESC
    def draw(y):
        return rich_draw(M, y + size * ASC, lines, st, lh)
    return h, draw


def plugin_block(label, name, sub):
    """11: the plugin, named: its package mark, the name in mono, where it comes from."""
    dr = 40
    ss = 29
    lines = [ln for part in sub.replace(". ", ".\n").split("\n")      # one sentence a line
             for ln in wrap(part, "av-med", ss, COL - 2 * dr - 26, " [plugin sub]")]
    h = 98 + (len(lines) - 1) * 36 + ss * DESC + 4      # r6b: r1 under-counted, the sub ran under the ask
    def draw(y):
        o = [f'<circle cx="{M + dr}" cy="{y + dr + 8:.1f}" r="{dr}" fill="{P["card"]}"/>',
             icon("package", M + dr, y + dr + 8, 46, P["card_head"], sw=2.4)]
        x = M + 2 * dr + 26
        o.append(txt(x, y + 17, label.upper(), "av-bold", 22, P["soft"], ls=4))
        o.append(txt(x, y + 58, name, "menlo-b", 38, P["ink"]))
        yy = y + 58 + 40
        for ln in lines:
            o.append(txt(x, yy, ln, "av-med", ss, P["soft"]))
            yy += 36
        return o
    return h, draw


def does_card(label, items, size=29):
    """11: what Claude now does, one tick per agent in the kit, on a white card."""
    pad, pitch = 26, round(size * 1.34)
    h = pad + 30 + 14 + pitch * len(items) - (pitch - size) + 6 + pad - 8
    def draw(y):
        o = [rect(M, y, COL, h, P["card"], r=24)]
        o.append(txt(M + pad, y + pad + 22, label.upper(), "av-bold", 24, P["card_head"], ls=5))
        yy = y + pad + 30 + 14 + size * ASC
        for it in items:
            if width(it, "av-demi", size) > COL - 2 * pad - 50:
                sys.exit(f"overflow: does '{it}'")
            o.append(tick(M + pad + 2, yy - size * 0.2, 24, P["card_head"], sw=4))
            o.append(txt(M + pad + 50, yy, it, "av-demi", size, P["card_ink"]))
            yy += pitch
        return o
    return h, draw


def main_lane_block(text, pop):
    """13, the top: your lane runs the whole width and keeps going (commit dots on it, an arrow off the
    edge); the interruption pops up out of it as a white card."""
    b = 33
    lane_h, gap, pop_h = 128, 22, 84
    h = lane_h + gap + pop_h
    def draw(y):
        o = [rect(M, y, COL, lane_h, P["f_bg"], r=24)]
        p_, pw = pill(M + 26, y + 22, "YOU", P["pill_bg"], P["pill_text"], size=22, h=40, ls=4)
        o += p_
        o.append(txt(M + 26 + pw + 18, y + 22 + 20 + b * 0.36, text, "av-demi", b, P["f_text"]))
        ly = y + lane_h - 32
        o.append(f'<path d="M{M + 30} {ly} H{M + COL - 18} M{M + COL - 34} {ly - 13} L{M + COL - 18} {ly} '
                 f'L{M + COL - 34} {ly + 13}" fill="none" stroke="{P["line_hi"]}" stroke-width="4" '
                 f'stroke-linecap="round" stroke-linejoin="round"/>')
        # your lane: one solid line off the edge (round 4: a dashed rest read as paused); a stop where CI breaks
        o[-1] = (f'<path d="M{M + 30} {ly} H{M + 60 + 3 * 96}" stroke="{P["line_hi"]}" stroke-width="5" stroke-linecap="round"/>'
                 f'<path d="M{M + 60 + 3 * 96 + 22} {ly} H{M + COL - 24}" stroke="{P["line_hi"]}" stroke-width="4" '
                 f'stroke-linecap="round"/>'
                 f'<path d="M{M + COL - 34} {ly - 13} L{M + COL - 18} {ly} L{M + COL - 34} {ly + 13}" fill="none" '
                 f'stroke="{P["line_hi"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')
        o.append(f'<circle cx="{M + 60 + 3 * 96}" cy="{ly}" r="11" fill="{P["line_hi"]}"/>')
        # the pop-up, hanging off the lane at its fourth commit
        py = y + lane_h + gap
        px0 = M + 60 + 3 * 96 - 40
        pw_ = width(pop, "av-bold", 30) + 120
        px0 = min(px0, M + COL - pw_)
        o.append(f'<path d="M{px0 + 28} {py + 2} L{px0 + 40} {y + lane_h + 4} L{px0 + 64} {py + 2} Z" fill="{P["card"]}"/>')
        o.append(rect(px0, py, pw_, pop_h, P["card"], r=20))
        o.append(f'<circle cx="{px0 + 46}" cy="{py + pop_h / 2:.1f}" r="24" fill="{P["card_head"]}"/>')
        o.append(icon("alert", px0 + 46, py + pop_h / 2 - 1, 28, P["card"], sw=2.6))
        o.append(txt(px0 + 86, py + pop_h / 2 + 30 * 0.36, pop, "av-bold", 30, P["card_ink"]))
        return o
    return h, draw


def bg_lane_block(steps, done):
    """13, the hand-off lands: the background lane, its steps as chips joined by chevrons, ending on
    the white Reports back: done."""
    cs, ch, g = 28, 50, 12
    pad, lab_h = 26, 44
    cw_ = lambda t: width(t, "av-demi", cs) + 40
    chev = 34
    items = [(t, cw_(t)) for t in steps]
    dw = width(done, "av-bold", cs) + 90
    rows, cur, x = [], [], 0
    inner = COL - 2 * pad
    for t, w_ in items + [(done, dw)]:
        need = w_ + (chev if cur else 0)
        if cur and x + need + (0 if t == done else chev) > inner:      # room left for a wrap chevron
            rows.append(cur)
            cur, x = [], 0
            need = w_
        cur.append((t, w_))
        x += need
    rows.append(cur)
    h = pad + lab_h + len(rows) * (ch + g) - g + pad
    def draw(y):
        o = [rect(M, y, COL, h, P["f_bg"], r=24)]
        p_, pw = pill(M + pad, y + pad - 4, "BACKGROUND", "none", P["f_mute"], size=23, h=40, ls=4)
        o.append(rect(M + pad + 1.5, y + pad - 2.5, pw - 3, 37, "none", r=18.5, stroke=P["f_mute"], sw=2.5))
        o += p_[1:]
        yy = y + pad + lab_h
        for r_, row in enumerate(rows):
            x = M + pad
            for j, (t, w_) in enumerate(row):
                if j:
                    o.append(f'<path d="M{x + 10:.1f} {yy + ch / 2 - 9:.1f} L{x + 20:.1f} {yy + ch / 2:.1f} '
                             f'L{x + 10:.1f} {yy + ch / 2 + 9:.1f}" fill="none" stroke="{P["f_mute"]}" '
                             f'stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
                    x += chev
                if t == done:
                    o.append(rect(x, yy, w_, ch, P["card"], r=ch / 2))
                    o.append(tick(x + 22, yy + ch / 2 + 8, 22, P["card_head"], sw=4))
                    o.append(txt(x + 58, yy + ch / 2 + cs * 0.36, t, "av-bold", cs, P["card_ink"]))
                else:
                    o.append(rect(x, yy, w_, ch, P["f_raise"], r=ch / 2, stroke=P["f_hair"], sw=2))
                    o.append(txt(x + 20, yy + ch / 2 + cs * 0.36, t, "av-demi", cs, P["f_text"]))
                x += w_
            if r_ < len(rows) - 1:               # a row that wraps ends on a chevron: the chain reads on
                o.append(f'<path d="M{x + 10:.1f} {yy + ch / 2 - 9:.1f} L{x + 20:.1f} {yy + ch / 2:.1f} '
                         f'L{x + 10:.1f} {yy + ch / 2 + 9:.1f}" fill="none" stroke="{P["f_mute"]}" '
                         f'stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')
            yy += ch + g
        return o
    return h, draw


def try_flow(n, f, pr):
    o, y = head(n, f, 1)
    fl = f["flow"]
    blocks = []
    if fl.get("main"):
        blocks.append(main_lane_block(fl["main"], fl["pop"]))
    if fl.get("plugin"):
        blocks.append(plugin_block(*fl["plugin"]))
    blocks.append(ask_block(fl["ask"][0], fl["ask"][1], None, pr))
    if fl.get("chain"):
        blocks.append(chain_block(*fl["chain"]))
    if fl.get("does"):
        blocks.append(does_card(*fl["does"]))
    if fl.get("lane"):
        blocks.append(bg_lane_block(fl["lane"], fl["done"]))
    blocks.append(before_after(fl["before"], fl["after"]))
    if fl.get("foot"):
        blocks.append(foot_block(fl["foot"]))
    over = stack(o, y + 44, ROOM_BOT + 10, blocks, 15, 34, f["slug"] + " try")
    return o, over


# ---- 14: the close, in the cover's poster system -------------------------------------------------
CLOSE = dict(kicker="THAT’S THE LIST", head=("SAVE IT.", "SHARE IT."), bubble=("FOLLOW", "FOR MORE."),
             rows=[("save", "**Save** for the next time you open Claude."),
                   ("share", "**Share** with a dev on your team."),
                   ("follow", "**Follow** @teachmebro for more like this.")])
MARK = os.path.join(HERE, "..", "..", "..", "brand", "teachmebro", "teachmebro-mark.png")


@functools.lru_cache(maxsize=None)
def mark_uri(height):
    import base64
    png = subprocess.run(["magick", MARK, "-resize", f"x{height}", "png:-"], capture_output=True, check=True).stdout
    return "data:image/png;base64," + base64.b64encode(png).decode()


@tint_surface
def close():
    """The end card. Kicker, then the headline set like the cover's title, the last words in the
    cover's white speech bubble (the deck opens and closes on it); three rows, an icon each; the logo
    on a white tile with clear space, the name beside it. SAVE IT sits in the footer."""
    c = CLOSE
    o = chrome(N)
    kw = width(c["kicker"], "av-bold", 28) + len(c["kicker"]) * 6
    o.append(txt(M, 125, c["kicker"], "av-bold", 28, P["close_kicker"], ls=6))
    o.append(rect(M + kw + 18, 114, COL - kw - 18, 3, P["past"]))
    size = 136
    while max(width(t, "fut", size) for t in c["head"]) > COL:
        size -= 2
    y1 = 172 + int(size * 0.8)
    o.append(txt(M - 4, y1, c["head"][0], "fut", size, P["ink"]))
    o.append(txt(M - 4, y1 + int(size * 0.92), c["head"][1], "fut", size, P["ink"]))
    bs, pad = round(size * 0.8), 34
    by = y1 + int(size * 0.92) + 40
    bw = max(width(t, "fut", bs) for t in c["bubble"]) + 2 * pad
    bh = int(bs * 0.92) * 2 + int(bs * 0.3)
    o.append(f'<path d="M{M + 40} {by + bh - 2} L{M + 32} {by + bh + 50} L{M + 108} {by + bh - 2}" '
             f'fill="{P["accent"]}"/>')
    o.append(rect(M, by, bw, bh, P["accent"], r=30))
    for i, t in enumerate(c["bubble"]):
        o.append(txt(M + pad, by + int(bs * 0.15) + int(bs * 0.8) + i * int(bs * 0.92), t, "fut", bs, P["on_accent"]))
    # the rows
    rs, dr = 34, 30
    yy = by + bh + 96
    for kind, text in c["rows"]:
        lines, st = rich_lines(text, rs, COL - 2 * dr - 24, where=" [close row]")
        if P["bare_row_icons"]:               # the icon alone, no disc behind it
            o.append(icon(kind, M + dr, yy - rs * 0.36, 40, P["accent"], sw=1.8))   # 3px at 40
        else:
            o += disc(kind, M + dr, yy - rs * 0.36, dr)
        o += rich_draw(M + 2 * dr + 24, yy, lines, st, round(rs * 1.3))
        yy += 72 + (len(lines) - 1) * round(rs * 1.3)
    # the logo: a white tile, the mark with clear space on every side, the name beside it
    ts = 168
    ty = yy - 2
    if ty + ts > FOOT_Y - 34:
        sys.exit(f"overflow: close logo ends at {ty + ts}")
    o.append(rect(M, ty, ts, ts, P["logo_tile"], r=36))
    mh = round(ts * 0.74)
    mw = round(mh * 720 / 917)
    o.append(f'<image x="{M + (ts - mw) / 2:.1f}" y="{ty + (ts - mh) / 2:.1f}" width="{mw}" height="{mh}" '
             f'href="{mark_uri(mh * 2)}"/>')
    o.append(txt(M + ts + 34, ty + ts / 2 - 8, NAME, "av-bold", 48, P["ink"]))
    o.append(txt(M + ts + 34, ty + ts / 2 + 46, HANDLE, "av-med", 38, P["soft"]))
    return page(o, "Save it. Share it. Follow for more.")


def build(lp, tp):
    slides, worst = [], 0
    for i, f in enumerate(FEATURES):
        lfn = learn_device if (f.get("power") or f.get("loadout") or f.get("handoff")) else learn
        tfn = one_screen if f.get("screen") else (try_flow if f.get("flow") else try_it)
        for step, fn in enumerate((lfn, tfn)):
            pr = lp if step == 0 else tp
            opener = step == 0                    # a section opener takes the tint (tint_surface)
            o, over = (tint_surface(fn) if opener else fn)(2 + 2 * i + step, f, pr)
            worst = max(worst, over)
            if over:
                print(f"  body {pr['body']}: {f['slug']} {'learn' if step == 0 else 'try'} over by "
                      f"{over:.0f}px", file=sys.stderr)
            kind = "learn" if step == 0 else ("one-screen" if f.get("screen") else "try")
            slides.append((f"{2 + 2 * i + step:02d}-{f['slug']}-{kind}",
                           (tint_surface(page) if opener else page)(o, " ".join(f["name"]).title())))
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
    tp = TRY_PRESETS[0]
    for pr in LEARN_PRESETS:
        slides, over = build(pr, tp)
        print(f"LEARN body {pr['body']}: {'fits' if not over else f'over by {over:.0f}px'}", file=sys.stderr)
        if not over:
            chosen = (pr, slides)
            break
    try:
        with open(_CACHE_PATH, "w") as fh:
            json.dump(_DISK, fh)
    except OSError:
        pass
    if not chosen:
        sys.exit("no LEARN preset fits every slide, or a TRY slide is over at 33: cut copy or split a slide")
    pr, slides = chosen
    print(f"preset: LEARN body {pr['body']}/{pr['lh']}, line {pr['line']}/{pr['line_lh']}; "
          f"TRY body {tp['body']}/{tp['lh']}", file=sys.stderr)
    pngs = [render(cover(), "01-cover")]
    for stem, svg in slides:
        pngs.append(render(svg, stem))
    pngs.append(render(close(), f"{N:02d}-close"))
    pdf = os.path.join(OUT, "claude-is-not-a-chat-box.pdf")
    subprocess.run(["magick", *pngs, "-units", "PixelsPerInch", "-density", "144", "-quality", "92",
                    "-compress", "jpeg", pdf], check=True)
    print(pdf)


if __name__ == "__main__":
    main()

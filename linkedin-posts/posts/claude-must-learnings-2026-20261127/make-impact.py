#!/usr/bin/env python3
"""make-impact.py - builds the two cheat-sheet looks for claude-must-learnings-2026.

    python3 make-impact.py                  # impact-1.svg, impact-2.svg + exports/*.png here
    python3 make-impact.py --out DIR        # write somewhere else (a dry run)
    python3 make-impact.py --with-bonus-2   # include the proposed Skills row

Look 1 "checklist you tick": a white sheet of empty checkboxes, the bonus hanging off on an elbow.
Look 2 "printed contents page": ink green, serif, brass numerals hanging in the margin.

The copy lives in ITEMS / BONUS below. Adding Bonus 2 for good is one line: uncomment it.
Every text line is measured with ImageMagick against its box; a line that would overflow, or a
list that would not fit the frame, stops the build instead of shipping a clipped image.
Needs: python3, ImageMagick (magick), rsvg-convert, the macOS system fonts named below.
"""
import argparse, functools, os, subprocess, sys
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))

TITLE = "The must-learnings of 2026"
KICKER = "Claude is more than a chat box"
ITEMS = [  # (number, name, what it does)
    ("1", "Claude Code", "Terminal, files and browser in one session"),
    ("2", "Artifacts", "Docs, diagrams and tools you keep and share"),
    ("3", "Scheduled tasks", "Runs on a schedule, an API call or a GitHub event"),
    ("4", "Connectors", "Claude inside the tools you already use"),
    ("5", "Plugins", "Your whole setup in one install"),
]
BONUS = [  # (label, name, what it does)
    ("Bonus", "Background subagents", "Long tasks run aside and report back"),
    # ("Bonus 2", "Skills", "Write it once, Claude uses it when the task fits"),
]
BONUS_2 = ("Bonus 2", "Skills", "Write it once, Claude uses it when the task fits")
SAVE = "Save this"
NAME, HANDLE = "Altaf Shaikh", "@teachmebro"
W, H = 1080, 1350

# ImageMagick font names (for measuring) -> the family/weight/style the SVG asks pango for
FONTS = {
    "sans": ("Avenir-Next-Regular", "Avenir Next", 400, "normal"),
    "sans-medium": ("Avenir-Next-Medium", "Avenir Next", 500, "normal"),
    "sans-demi": ("Avenir-Next-Demi-Bold", "Avenir Next", 600, "normal"),
    "mono": ("Menlo-Regular", "Menlo", 400, "normal"),
    "serif-black": ("Charter-Black", "Charter", 900, "normal"),
    "serif-bold": ("Charter-Bold", "Charter", 700, "normal"),
    "serif": ("Charter-Roman", "Charter", 400, "normal"),
    "serif-italic": ("Charter-Italic", "Charter", 400, "italic"),
}


@functools.lru_cache(maxsize=None)
def width(text, font, size):
    """Rendered advance width in px, measured by ImageMagick with the real font."""
    arg = ("\\" + text) if text[:1] == "@" else text
    out = subprocess.run(["magick", "-font", FONTS[font][0], "-pointsize", str(size),
                          "label:" + arg, "-format", "%w", "info:"],
                         capture_output=True, text=True, check=True).stdout
    return int(out.strip()) * 1.03  # 3% headroom: pango and freetype round differently


def wrap(text, font, size, maxw):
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
            sys.exit(f"overflow: '{ln}' is wider than {maxw}px at {size}px {font}")
    return lines


def t(x, y, s, font, size, fill, anchor="start", opacity=None, extra=""):
    _, fam, wt, style = FONTS[font]
    op = f' fill-opacity="{opacity}"' if opacity is not None else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{size}" '
            f'font-weight="{wt}" font-style="{style}" fill="{fill}"{op} '
            f'text-anchor="{anchor}"{extra}>{escape(s)}</text>')


def svg(title, body, bg):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
            f'height="{H}" role="img">\n<title>{escape(title)}</title>\n'
            f'<rect width="{W}" height="{H}" fill="{bg}"/>\n' + "\n".join(body) + "\n</svg>\n")


# ---------------------------------------------------------------- look 1: checklist you tick
def look_checklist(items, bonus):
    DESK, SHEET, INK, MUTED, LINE, ACC = "#ECEAE4", "#FFFFFF", "#18181A", "#45423C", "#E4E0D6", "#1F6B45"
    sx, sy, sw, sh = 40, 40, W - 80, H - 80
    x0, x1 = sx + 72, sx + sw - 72
    box, gap_box = 46, 30
    body = [f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="28" fill="{SHEET}" '
            f'stroke="#D8D4CA" stroke-width="2"/>']

    # Presets from roomy to tight: (title, name, description, least gap between rows).
    # The first one the list fits is used; descriptions never drop below 32 px (11 px on a phone).
    for title_sz, name_sz, desc_sz, min_pitch in [(94, 46, 36, 40), (90, 46, 36, 34), (86, 44, 34, 34),
                                                  (82, 44, 34, 30), (78, 42, 33, 28), (74, 42, 32, 24)]:
        out = []
        y = sy + 100
        out.append(t(x0, y, KICKER, "sans-medium", 36, MUTED))
        y += 30
        for ln in ["The must-learnings", "of 2026"]:  # break by sense, not by width
            if width(ln, "sans-demi", title_sz) > x1 - x0:
                sys.exit(f"overflow: title line '{ln}' at {title_sz}px")
            y += title_sz * 1.06
            out.append(t(x0, y, ln, "sans-demi", title_sz, INK, extra=' letter-spacing="-1"'))
        y += 42
        list_top = y
        rows = []  # (kind, label, name, desc_lines, height)
        for kind, indent, group in (("item", 0, items), ("bonus", 52, bonus)):
            for lab, name, desc in group:
                tx = x0 + indent + box + gap_box
                tag = width(lab, "sans-demi", 30) + 24 if kind == "bonus" else 0
                if width(name, "sans-demi", name_sz) + tag > x1 - tx:
                    sys.exit(f"overflow: '{name}' and its tag at {name_sz}px")
                dl = wrap(desc, "sans", desc_sz, x1 - tx)
                rows.append((kind, lab, name, dl, name_sz * 1.05 + len(dl) * desc_sz * 1.32))
        footer_top = sy + sh - 120
        free = footer_top - list_top - sum(r[4] for r in rows)
        pitch = free / (len(rows) + 0.4)
        if pitch >= min_pitch and all(len(r[3]) == 1 for r in rows):  # a one-word orphan line reads as a defect
            break
    else:
        sys.exit("look 1: the list does not fit the sheet at the tightest preset")

    body += out
    y = list_top + pitch * 0.1          # the other 0.3 of a gap goes before the bonus: air for the branch
    last_box_bottom = None
    for i, (kind, lab, name, dl, hgt) in enumerate(rows):
        indent = 52 if kind == "bonus" else 0
        bx, tx = x0 + indent, x0 + indent + box + gap_box
        top = y
        name_base = top + name_sz * 0.86
        box_y = name_base - name_sz * 0.70 - (box - name_sz * 0.70) / 2
        if kind == "bonus" and last_box_bottom is not None:
            cx = x0 + box / 2
            cy = box_y + box / 2
            body.append(f'<path d="M{cx:.1f} {list_end:.1f} V{cy - 12:.1f} '
                        f'Q{cx:.1f} {cy:.1f} {cx + 12:.1f} {cy:.1f} H{bx - 12:.1f}" fill="none" '
                        f'stroke="{ACC}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>')
        body.append(f'<rect x="{bx + 1.5}" y="{box_y:.1f}" width="{box - 3}" height="{box - 3}" rx="10" '
                    f'fill="none" stroke="{INK}" stroke-width="3"/>')
        if kind == "item":
            last_box_bottom = box_y + box
        body.append(t(tx, name_base, name, "sans-demi", name_sz, INK))
        if kind == "bonus":   # the tag sits on the name line, right edge: no extra row
            body.append(t(x1, name_base, lab, "sans-demi", 30, ACC, anchor="end"))
        dy = name_base + desc_sz * 1.32
        for ln in dl:
            body.append(t(tx, dy, ln, "sans", desc_sz, MUTED))
            dy += desc_sz * 1.32
        y = y + hgt + pitch
        nxt = rows[i + 1][0] if i + 1 < len(rows) else None
        if nxt == "item":
            ly = y - pitch / 2
            body.append(f'<line x1="{x0 + box + gap_box}" y1="{ly:.1f}" x2="{x1}" y2="{ly:.1f}" '
                        f'stroke="{LINE}" stroke-width="2"/>')
        elif nxt == "bonus" and kind == "item":   # the main list ends here; the bonus branches off it
            list_end = y - pitch * 0.5
            y += pitch * 0.3
            body.append(f'<line x1="{x0}" y1="{list_end:.1f}" x2="{x1}" y2="{list_end:.1f}" '
                        f'stroke="#CFCABF" stroke-width="2"/>')

    fy = sy + sh - 120
    body.append(f'<line x1="{x0}" y1="{fy}" x2="{x1}" y2="{fy}" stroke="{LINE}" stroke-width="2"/>')
    base = fy + 70
    body.append(t(x0, base, SAVE, "sans-demi", 34, INK))
    hw = width(HANDLE, "sans-demi", 32)
    body.append(t(x1, base, HANDLE, "sans-demi", 32, ACC, anchor="end"))
    body.append(t(x1 - hw - 14, base, NAME + "  ·", "sans", 32, INK, anchor="end"))
    return svg(f"{TITLE}: checklist", body, DESK)


# ---------------------------------------------------------------- look 2: printed contents page
def look_contents(items, bonus):
    BG, PAPER, BRASS = "#13211B", "#EFE8D8", "#D6A64A"
    m, col, x1 = 80, 214, W - 80          # margin, text column, right edge
    title_lines = ["The must-learnings", "of 2026"]  # one word never split
    rows = [(n, name, desc) for n, name, desc in items] + list(bonus)

    # Presets from roomy to tight; inside each, the largest title that fits the width and leaves the
    # list its least gap. Descriptions never drop below 32 px (11 px on a phone).
    fits = ((n, d, p, ts) for n, d, p in [(46, 34, 34), (44, 33, 28), (42, 32, 24)]
            for ts in range(124, 83, -2))
    for name_sz, desc_sz, min_pitch, title_sz in fits:
        y = 96 + 58                                 # kicker baseline under the top rule
        ty = y + 26
        tlines = []
        for ln in title_lines:
            ty += title_sz * 0.98
            if width(ln, "serif-black", title_sz) > x1 - m + 8:
                break
            tlines.append((ln, ty))
        if len(tlines) < len(title_lines):
            continue
        list_top = ty + 56
        footer_rule = H - 118
        heights = []
        for n, name, desc in rows:
            if width(name, "serif-bold", name_sz) > x1 - col:
                sys.exit(f"overflow: '{name}' at {name_sz}px")
            dl = wrap(desc, "serif-italic", desc_sz, x1 - col)
            heights.append((dl, name_sz * 0.95 + len(dl) * desc_sz * 1.3))
        free = footer_rule - list_top - sum(h for _, h in heights)
        pitch = free / len(rows)
        if pitch >= min_pitch:
            break
    else:
        sys.exit("look 2: the list does not fit the page")

    body = [f'<line x1="{m}" y1="96" x2="{x1}" y2="96" stroke="{PAPER}" stroke-width="2"/>',
            t(m, y, KICKER, "serif-italic", 34, PAPER, opacity=0.78)]
    for ln, ty in tlines:
        body.append(t(m - 4, ty, ln, "serif-black", title_sz, PAPER, extra=' letter-spacing="-2"'))
    y = list_top + pitch * 0.35
    for i, ((n, name, desc), (dl, hgt)) in enumerate(zip(rows, heights)):
        base = y + name_sz * 0.80
        if n.isdigit():
            body.append(t(col - 34, base + 4, n, "serif-bold", 64, BRASS, anchor="end"))
        else:
            body.append(t(col - 34, base - 2, n, "serif-italic", 30, BRASS, anchor="end"))
        body.append(t(col, base, name, "serif-bold", name_sz, PAPER))
        dy = base + desc_sz * 1.3
        for ln in dl:
            body.append(t(col, dy, ln, "serif-italic", desc_sz, PAPER, opacity=0.86))
            dy += desc_sz * 1.3
        y += hgt + pitch
        if i < len(rows) - 1:
            ly = y - pitch * 0.62
            body.append(f'<line x1="{col}" y1="{ly:.1f}" x2="{x1}" y2="{ly:.1f}" stroke="{PAPER}" '
                        f'stroke-opacity="0.30" stroke-width="2"/>')

    body.append(f'<line x1="{m}" y1="{footer_rule}" x2="{x1}" y2="{footer_rule}" stroke="{PAPER}" stroke-width="2"/>')
    base = footer_rule + 66
    body.append(t(m, base, SAVE, "serif-bold", 36, PAPER))
    hw = width(HANDLE, "serif-bold", 32)
    body.append(t(x1, base, HANDLE, "serif-bold", 32, BRASS, anchor="end"))
    body.append(t(x1 - hw - 14, base, NAME + "  ·", "serif", 32, PAPER, anchor="end", opacity=0.85))
    return svg(f"{TITLE}: contents page", body, BG)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=HERE)
    ap.add_argument("--with-bonus-2", action="store_true")
    a = ap.parse_args()
    bonus = BONUS + ([BONUS_2] if a.with_bonus_2 and BONUS_2 not in BONUS else [])
    os.makedirs(os.path.join(a.out, "exports"), exist_ok=True)
    for i, fn in ((1, look_checklist), (2, look_contents)):
        s = os.path.join(a.out, f"impact-{i}.svg")
        p = os.path.join(a.out, "exports", f"impact-{i}.png")
        with open(s, "w") as f:
            f.write(fn(ITEMS, bonus))
        subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), s, "-o", p], check=True)
        print(f"impact-{i}: {s} -> {p} ({os.path.getsize(p) // 1024} KB)")


if __name__ == "__main__":
    main()

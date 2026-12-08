#!/usr/bin/env python3
"""Build the butterfly figure (SVG) from butterfly.json, on the Atlas v16.3 system.

Usage: python3 build.py butterfly.json out_dir

Writes into out_dir:
  fig1-butterfly-v5.svg       static figure: title, subtitle, map, legend, sources, credit
  fig1-butterfly-v5-map.svg   map only (what the Atlas page inlines; the page supplies H1, dek, legend)
  fig1-butterfly-v5-alt.txt   alt text, generated from the JSON

Design rules baked in (DESIGN-TOKENS-v16.3):
  - canvas is 640 wide, so 13px text is 13px when the figure renders at 640 (Nieman column) and larger above that
  - type scale only: 28 / 16 / 13 / 12; Inter 400/600/700; Source Code Pro 500 caps, 0.08em
  - Cool scale for strokes and labels; Dark Olive green; Tier 3 dark orange; no Acid at rest
Labels are placed by a small collision resolver (anchor flip, then a two-line wrap). Copy is never edited.
"""
import json, os, sys, datetime
from html import escape
from pathlib import Path
from fontTools.ttLib import TTFont

# ---- palette (by role) ----
INK = "#000000"
COOL3, COOL4, COOL5, COOL6 = "#c6c6cd", "#909097", "#5e5e64", "#303036"
OLIVE, ORANGE = "#5d7400", "#b35100"
GRID, STUB = COOL3, COOL4
STROKE = {"black": INK, "green": OLIVE, "green-dashed": OLIVE, "orange": ORANGE}
LABEL = {"black": INK, "green": OLIVE, "green-dashed": OLIVE, "orange": ORANGE}
MUTED_LABEL = {"black": COOL6, "green": OLIVE, "green-dashed": OLIVE, "orange": ORANGE}

W = 640
M = 24                      # outer margin for blocks of text
X0, X1 = 140, 604           # x of axis start / end
ROW = 86                    # row spacing
SMALL, BODY, H2, MONO_SZ = 13, 16, 28, 13
TAG = 12                    # mono tag size (root and stub labels)
LS = 0.08                   # mono letter-spacing, em

FONT_DIR = Path(os.environ.get("BUTTERFLY_FONTS",
                Path(__file__).resolve().parents[3] / "butterfly-tools/node_modules/@fontsource"))
_fonts = {}
def _font(family, weight):
    k = (family, weight)
    if k not in _fonts:
        f = (FONT_DIR / "inter/files" / f"inter-latin-{weight}-normal.woff2") if family == "sans" else \
            (FONT_DIR / "source-code-pro/files/source-code-pro-latin-500-normal.woff2")
        t = TTFont(str(f))
        _fonts[k] = (t.getBestCmap(), t["hmtx"], t["head"].unitsPerEm)
    return _fonts[k]

def tw(s, size, weight=400, mono=False):
    """Width of s in px, from the real font metrics (no kerning; mono adds letter-spacing)."""
    cmap, hmtx, upm = _font("mono" if mono else "sans", 500 if mono else weight)
    adv = sum(hmtx[cmap.get(ord(c), cmap[ord("?")])][0] for c in s) * size / upm
    return adv + (len(s) * LS * size if mono else 0)

def wrap(s, size, weight, width):
    words, lines, cur = s.split(" "), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if cur and tw(t, size, weight) > width:
            lines.append(cur); cur = w_
        else:
            cur = t
    lines.append(cur)
    return lines

def split2(s, size, weight):
    """Best two-line split of s (balanced); None if it has no space."""
    ws = s.split(" ")
    best = None
    for i in range(1, len(ws)):
        a, b = " ".join(ws[:i]), " ".join(ws[i:])
        m = max(tw(a, size, weight), tw(b, size, weight))
        if best is None or m < best[0]:
            best = (m, [a, b])
    return best[1] if best else None

KEY_KINDS = ["journalism", "someone", "anyone", "platform", "dashed"]
KEY_ROW = 24

def key_items(d):
    """The legend as five entries, words exactly as in copy.md: legend1 split at its ' · ' separators, then legend2."""
    items = [p.strip() for p in d["meta"]["legend"][0].split(" · ")] + [l.strip() for l in d["meta"]["legend"][1:]]
    assert len(items) == len(KEY_KINDS), items
    return list(zip(KEY_KINDS, items))

# line samples, drawn like the lines on the map: (stroke, width, dasharray)
KEY_STYLE = {"journalism": (COOL4, 2, "2 3"), "someone": (INK, 3, ""), "anyone": (OLIVE, 3, ""),
             "platform": (ORANGE, 3, "6 4"), "dashed": (COOL6, 3, "6 4")}

def key_line(kind, x1, x2, y):
    c, w, da = KEY_STYLE[kind]
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{da}"' if da else "") + '/>'

def layout_key(d, maxw):
    """Flow the key's five entries into rows: [(x, row, kind, text)], rows. Sample 24px, 8px gap, 20px between entries."""
    out, x, row = [], 0, 0
    for kind, t in key_items(d):
        wd = 24 + 8 + tw(t, SMALL, 400)
        if x and x + wd > maxw:
            x, row = 0, row + 1
        out.append((x, row, kind, t)); x += wd + 20
    return out, row + 1


def build(d, variant="static", fonts="literal"):
    m = d["meta"]
    SANS = "Inter, Helvetica, Arial, sans-serif"
    MONO = "'Source Code Pro', Menlo, monospace" if fonts == "literal" else "var(--font-mono)"
    FAM = f'font-family="{MONO}" ' if fonts == "literal" else 'class="m" '   # css mode: the page styles text.m with var(--font-mono)
    FAS = f'font-family="{SANS}" ' if fonts == "literal" else ''             # and every other text with var(--font-primary)
    static = variant == "static"
    a0, a1 = m["axis"]["start"], m["axis"]["end"] + 0.5
    X = lambda yr: X0 + (yr - a0) * (X1 - X0) / (a1 - a0)

    def text(x, y, s, size=SMALL, weight=400, fill=INK, anchor="start", mono=False, extra=""):
        if mono:
            return (f'<text x="{x:.1f}" y="{y:.1f}" {FAM}font-size="{size}" font-weight="500" '
                    f'letter-spacing="{LS}em" fill="{fill}" text-anchor="{anchor}"{extra}>{escape(s.upper())}</text>')
        return (f'<text x="{x:.1f}" y="{y:.1f}" {FAS}font-size="{size}" '
                f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{extra}>{escape(s)}</text>')

    o = []
    y = 0
    if static:
        o.append(text(M, 44, m["title"], H2, 700, INK))
        sub = wrap(m["subtitle"], BODY, 400, W - 2 * M)
        if len(sub) == 2:
            sub = split2(m["subtitle"], BODY, 400)   # balance two lines, no orphan
        for i, ln in enumerate(sub):
            o.append(text(M, 78 + i * 26, ln, BODY, 400, COOL5))
        ky = 78 + (len(sub) - 1) * 26 + 34
        kl, krows = layout_key(d, W - 2 * M)
        for kx, kr, kind, t in kl:
            cy = ky + kr * KEY_ROW
            o.append(key_line(kind, M + kx, M + kx + 24, cy))
            o.append(text(M + kx + 32, cy + 4.5, t, SMALL, 400, COOL6))
        axis_y = ky + (krows - 1) * KEY_ROW + 44
    else:
        axis_y = 22
    first_row = axis_y + 64
    n = len(d["branches"])
    ROWY = {b["id"]: first_row + i * ROW for i, b in enumerate(d["branches"])}
    ROOT_Y = (ROWY[d["branches"][1]["id"]] + ROWY[d["branches"][2]["id"]]) / 2
    last_y = ROWY[d["branches"][-1]["id"]]
    GRID_TOP, GRID_BOT = axis_y + 8, last_y + 32

    for t in m["axis"]["ticks"]:
        o.append(f'<line x1="{X(t):.1f}" y1="{GRID_TOP}" x2="{X(t):.1f}" y2="{GRID_BOT}" stroke="{GRID}"/>')
        o.append(text(X(t), axis_y, str(t), MONO_SZ, 500, COOL5, "middle", mono=True))

    # ---- label placement ----
    boxes, warns = [], []
    # dots and the question mark are obstacles too
    for b in d["branches"]:
        for nd in b["nodes"]:
            boxes.append((X(nd["year"]) - 8, X(nd["year"]) + 8, ROWY[b["id"]] - 8, ROWY[b["id"]] + 8))

    def hit(bx):
        return any(bx[0] < q[1] and bx[1] > q[0] and bx[2] < q[3] and bx[3] > q[2] for q in boxes)

    def place(nx, ny, s, pos, anchor, weight, size=SMALL, gap=0):
        """Return [(x, baseline, anchor, line), ...] for the first candidate that fits."""
        cands = []
        flip = "end" if anchor == "start" else "start"
        two = split2(s, size, weight)
        for lines in ([s], two) if two else ([s],):
            for an in (anchor, flip):
                cands.append((lines, an, pos))
        # last resort: other side of the line
        opp = "below" if pos == "above" else "above"
        for lines in ([s], two) if two else ([s],):
            for an in (anchor, flip):
                cands.append((lines, an, opp))
        best = None
        for lines, an, ps in cands:
            L = len(lines)
            if ps == "above":
                bases = [ny - 12 - gap - (L - 1 - i) * 17 for i in range(L)]
            else:
                bases = [ny + 22 + gap + i * 17 for i in range(L)]
            wmax = max(tw(l, size, weight) for l in lines)
            x0 = nx if an == "start" else nx - wmax
            x1 = x0 + wmax
            bx = (x0, x1, min(bases) - 11, max(bases) + 4)
            inb = x0 >= 12 and x1 <= W - 12
            if inb and not hit(bx):
                boxes.append(bx)
                return [(nx, bs, an, ln) for bs, ln in zip(bases, lines)]
            if best is None and inb:
                best = (bx, [(nx, bs, an, ln) for bs, ln in zip(bases, lines)])
        warns.append(f"no clean slot for label: {s!r}")
        if best:
            boxes.append(best[0]); return best[1]
        bs = ny - 12 if pos == "above" else ny + 22
        return [(nx, bs, anchor, s)]

    # ---- stub (journalism, grey) ----
    st = d["stub"]
    sx = [34, 78]
    o.append(f'<g class="branch" data-story="{st["id"]}" tabindex="0" role="button" aria-label="{escape(st["story"]["h"])}: open its story">')
    o.append(f'<rect class="hit" x="18" y="{ROOT_Y-26}" width="{X0-18}" height="78" fill="transparent"/>')
    o.append(f'<line x1="24" y1="{ROOT_Y}" x2="100" y2="{ROOT_Y}" stroke="{STUB}" stroke-width="2" stroke-dasharray="2 3"/>')
    o.append(f'<line x1="116" y1="{ROOT_Y}" x2="{X0}" y2="{ROOT_Y}" stroke="{STUB}" stroke-width="2"/>')
    for bx in (103, 109):
        o.append(f'<line x1="{bx-3}" y1="{ROOT_Y+7}" x2="{bx+3}" y2="{ROOT_Y-7}" stroke="{STUB}" stroke-width="1.4"/>')
    for i, nd in enumerate(st["nodes"]):
        o.append(f'<circle cx="{sx[i]}" cy="{ROOT_Y}" r="4.5" fill="{STUB}"/>')
    o.append(text(24, ROOT_Y + 24, st["nodes"][0]["short"], TAG, 500, COOL5, mono=True))
    o.append(text(24, ROOT_Y + 42, st["nodes"][1]["short"], TAG, 500, COOL5, mono=True))
    o.append('</g>')

    # ---- branches ----
    for b in d["branches"]:
        sty = b["style"]; c = STROKE[sty]; y = ROWY[b["id"]]
        dashed = sty in ("green-dashed", "orange")
        dash = ' stroke-dasharray="6 4"' if dashed else ""
        sxp = X(b["nodes"][0]["year"])
        o.append(f'<g class="branch" data-story="{b["id"]}" tabindex="0" role="button" aria-label="{escape(b["story"]["h"])}: open its story">')
        if "from" in b:
            fx, fy = X(b["from"]["year"]), ROWY[b["from"]["branch"]]
            o.append(f'<path d="M{fx:.1f} {fy} C{fx+34:.1f} {fy} {sxp-34:.1f} {y} {sxp:.1f} {y}" fill="none" stroke="{c}" stroke-width="1.4"{dash}/>')
        elif sty == "orange":
            o.append(f'<path d="M{X0} {ROOT_Y} C{X0+70} {ROOT_Y} {X0+40} {y} {X0+220} {y} L{sxp:.1f} {y}" fill="none" stroke="{c}" stroke-width="1.4"{dash}/>')
        else:
            o.append(f'<path d="M{X0} {ROOT_Y} C{X0+90} {ROOT_Y} {sxp-90:.1f} {y} {sxp:.1f} {y}" fill="none" stroke="{c}" stroke-width="1.4"/>')
        end = X(2027.25) if sty == "orange" else (X(2026.6) if dashed else X(2026))
        o.append(f'<line x1="{sxp:.1f}" y1="{y}" x2="{end:.1f}" y2="{y}" stroke="{c}" stroke-width="3"{dash}/>')
        hx0 = X0 if sty == "orange" else sxp
        o.append(f'<rect class="hit" x="{hx0-6:.1f}" y="{y-34}" width="{end-hx0+12:.1f}" height="68" fill="transparent"/>')
        for nd in b["nodes"]:
            o.append(f'<circle cx="{X(nd["year"]):.1f}" cy="{y}" r="5.5" fill="{c}"/>')
        if b.get("question_mark"):
            qx = end + 8
            o.append(text(qx, y + 7, "?", 20, 700, c))
            boxes.append((qx - 2, qx + 14, y - 14, y + 10))
        for nd in b["nodes"]:
            if not nd.get("label"):
                continue
            bold = nd.get("bold")
            fill = (MUTED_LABEL[sty] if nd.get("muted") else LABEL[sty])
            for (lx, ly, an, ln) in place(X(nd["year"]), y, nd["label"], nd["pos"], nd.get("anchor", "start"), 600 if bold else 400):
                o.append(text(lx, ly, ln, SMALL, 600 if bold else 400, fill, an))
        if b.get("end_note"):
            for (lx, ly, an, ln) in place(end, y, b["end_note"]["text"], b["end_note"]["pos"], "end", 600, gap=20):
                o.append(text(lx, ly, ln, SMALL, 600, c, an))
        if "zoom" in b:
            z = b["zoom"]
            bx0, bx1 = X(2026.85), X(2027.3)
            o.append(f'<rect x="{bx0:.1f}" y="{y-7}" width="{bx1-bx0:.1f}" height="14" fill="none" stroke="{c}" stroke-width="1.2"/>')
            zx0, zx1, zy0 = 150, W - 24, GRID_BOT + 28
            zy1 = zy0 + 100
            o.append(f'<line x1="{bx0:.1f}" y1="{y+7}" x2="{zx0}" y2="{zy0}" stroke="{c}" stroke-width="0.8" stroke-opacity="0.6"/>')
            o.append(f'<line x1="{bx1:.1f}" y1="{y+7}" x2="{zx1}" y2="{zy0}" stroke="{c}" stroke-width="0.8" stroke-opacity="0.6"/>')
            o.append(f'<rect x="{zx0}" y="{zy0}" width="{zx1-zx0}" height="{zy1-zy0}" rx="6" fill="#ffffff" stroke="{c}" stroke-width="1"/>')
            o.append(text(zx0 + 14, zy0 + 24, z["header"], MONO_SZ, 500, c, mono=True))
            tl0, tl1, ty = zx0 + 14, zx1 - 14, zy0 + 62
            nt = len(z["ticks"])
            o.append(f'<line x1="{tl0}" y1="{ty}" x2="{tl1}" y2="{ty}" stroke="{c}" stroke-width="3"/>')
            for i, t in enumerate(z["ticks"]):
                tx = tl0 + (i / (nt - 1)) * (tl1 - tl0)
                anc = "start" if i == 0 else ("end" if i == nt - 1 else "middle")
                o.append(f'<line x1="{tx:.1f}" y1="{ty-6}" x2="{tx:.1f}" y2="{ty+6}" stroke="{c}" stroke-width="2.5"/>')
                o.append(text(tx, ty - 12, t["l1"], SMALL, 700, c, anc))
                o.append(text(tx, ty + 24, t["l2"], SMALL, 400, INK, anc))
            panel_bottom = zy1
        o.append('</g>')

    # ---- root ----
    o.append(f'<circle cx="{X0}" cy="{ROOT_Y}" r="8" fill="{INK}"/>')
    rl = m.get("root", {}).get("lines", [])
    for i, ln in enumerate(rl):
        o.append(text(X0 - 14, ROOT_Y - 12 - (len(rl) - 1 - i) * 18, ln, TAG, 500, COOL5, "end", mono=True))

    H = panel_bottom + 24
    if static:
        o.append(f'<line x1="{M}" y1="{H}" x2="{W-M}" y2="{H}" stroke="{GRID}"/>')
        ly = H + 28
        seen, names = set(), []
        for s_ in [d["stub"]] + d["branches"]:
            for nm, _u in s_["story"].get("l", []):
                if nm not in seen:
                    seen.add(nm); names.append(nm)
        src = wrap("Sources: " + "; ".join(names) + ".", SMALL, 400, W - 2 * M) + wrap(m["credit"], SMALL, 400, W - 2 * M)
        for i, ln in enumerate(src):
            o.append(text(M, ly + i * 19, ln, SMALL, 400, COOL5))
        H = ly + len(src) * 19 + 14
    o.insert(0, f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
    alt = alt_text(d)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'role="img" aria-labelledby="t d"><title id="t">{escape(m["title"])}</title>'
           f'<desc id="d">{escape(alt)}</desc>' + "".join(o) + "</svg>")
    return svg, alt, H, warns

def alt_text(d):
    m, st = d["meta"], d["stub"]
    style_word = {"black": "", "green": ", in green", "green-dashed": ", in dashed green", "orange": ", in orange"}
    out = [f'{m["title"]}. {m["subtitle"]}']
    out.extend(l if l.rstrip()[-1] in ".!?" else l + "." for l in m["legend"])   # the key comes first on the page, so it comes first here
    root = " then ".join(m.get("root", {}).get("lines", [])) or "the root"
    out.append("A branching timeline rooted at " + root + ", with a short grey line running further back to "
               + ", ".join(n["label"] for n in st["nodes"]) + ".")
    for b in d["branches"]:
        pts = [n["label"] for n in b["nodes"] if n.get("label")]
        line = f'{b["story"]["h"]}{style_word.get(b["style"], "")}: ' + "; ".join(pts)
        if b.get("end_note"):
            line += ", ending in " + b["end_note"]["text"]
        if b.get("question_mark"):
            line += " and a question mark"
        out.append(line + ".")
        if "zoom" in b:
            z = b["zoom"]
            out.append("A zoomed panel, " + z["header"].split("·")[-1].strip().lower()
                       + ": " + "; ".join(f'{t["l1"]}, {t["l2"]}' for t in z["ticks"]) + ".")
    return " ".join(out)

PW = 328                    # phone canvas: a 360 viewport leaves a 328 container, so 13px text is >=13px from 360 up

def build_phone(d, variant="static", fonts="literal"):
    """Vertical layout for phones: time runs down; each branch is its own vertical line off a left spine."""
    m = d["meta"]
    SANS = "Inter, Helvetica, Arial, sans-serif"
    MONO = "'Source Code Pro', Menlo, monospace" if fonts == "literal" else "var(--font-mono)"
    FAM = f'font-family="{MONO}" ' if fonts == "literal" else 'class="m" '   # css mode: the page styles text.m with var(--font-mono)
    FAS = f'font-family="{SANS}" ' if fonts == "literal" else ''             # and every other text with var(--font-primary)
    static = variant == "static"
    def text(x, y, s, size=SMALL, weight=400, fill=INK, anchor="start", mono=False):
        if mono:
            return (f'<text x="{x:.1f}" y="{y:.1f}" {FAM}font-size="{size}" font-weight="500" '
                    f'letter-spacing="{LS}em" fill="{fill}" text-anchor="{anchor}">{escape(s.upper())}</text>')
        return (f'<text x="{x:.1f}" y="{y:.1f}" {FAS}font-size="{size}" '
                f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>')
    o = []; y = 0
    if static:
        for i, ln in enumerate(wrap(m["title"], H2, 700, PW - 32)):
            o.append(text(16, 40 + i * 34, ln, H2, 700, INK)); y = 40 + i * 34
        sub = wrap(m["subtitle"], BODY, 400, PW - 32)
        for i, ln in enumerate(sub):
            o.append(text(16, y + 34 + i * 24, ln, BODY, 400, COOL5)); last = y + 34 + i * 24
        ky = last + 30
        kl, krows = layout_key(d, PW - 32)
        for kx, kr, kind, t in kl:
            cy = ky + kr * KEY_ROW
            o.append(key_line(kind, 16 + kx, 16 + kx + 24, cy))
            o.append(text(16 + kx + 32, cy + 4.5, t, SMALL, 400, COOL6))
        y = ky + (krows - 1) * KEY_ROW + 40
    else:
        y = 16
    SP = 24                                  # spine x
    st = d["stub"]
    top = y
    # stub (grey): dots on the spine, with axis break, then the root
    sid = st["id"]
    g0 = len(o)
    o.append(f'<line x1="{SP}" y1="{y}" x2="{SP}" y2="{y+34}" stroke="{STUB}" stroke-width="2" stroke-dasharray="2 3"/>')
    o.append(f'<line x1="{SP}" y1="{y+60}" x2="{SP}" y2="{y+92}" stroke="{STUB}" stroke-width="2"/>')
    for by in (y + 43, y + 49):
        o.append(f'<line x1="{SP-7}" y1="{by+3}" x2="{SP+7}" y2="{by-3}" stroke="{STUB}" stroke-width="1.4"/>')
    for i, yy in enumerate((y + 10, y + 34)):
        o.append(f'<circle cx="{SP}" cy="{yy}" r="4.5" fill="{STUB}"/>')
        o.append(text(SP + 16, yy + 4, st["nodes"][i]["short"], TAG, 500, COOL5, mono=True))
    hit_stub = (0, y - 6, PW, 64)
    o.insert(g0, f'<g class="branch" data-story="{sid}" tabindex="0" role="button" aria-label="{escape(st["story"]["h"])}: open its story"><rect class="hit" x="0" y="{y-6}" width="{PW}" height="64" fill="transparent"/>')
    o.append('</g>')
    root_y = y + 92
    rl = m.get("root", {}).get("lines", [])
    o.append(f'<circle cx="{SP}" cy="{root_y}" r="8" fill="{INK}"/>')
    for i, ln in enumerate(rl):
        o.append(text(SP + 18, root_y - 2 + i * 18 - (len(rl) - 1) * 9 + 4, ln, TAG, 500, COOL5, mono=True))
    y = root_y + 8 + (len(rl) - 1) * 9
    spine_from = root_y
    BX, LX = 64, 82                          # branch line x, label x
    LW = PW - LX - 16
    ends = []
    for b in d["branches"]:
        sty = b["style"]; c = STROKE[sty]
        dashed = sty in ("green-dashed", "orange")
        dash = ' stroke-dasharray="6 4"' if dashed else ""
        y += 22
        by0 = y                                # where this branch leaves the spine
        # rows
        rows = []
        cy = y + 28
        for nd in b["nodes"]:
            if not nd.get("label"):
                rows.append((cy - 8, nd, [])); cy += 6; continue
            bold = nd.get("bold")
            lines = wrap(nd["label"], SMALL, 600 if bold else 400, LW)
            rows.append((cy, nd, lines)); cy += max(34, len(lines) * 17 + 16)
        line_end = cy - 6 + (14 if b.get("question_mark") else 0)
        g = [f'<g class="branch" data-story="{b["id"]}" tabindex="0" role="button" aria-label="{escape(b["story"]["h"])}: open its story">',
             f'<rect class="hit" x="0" y="{by0-10}" width="{PW}" height="{line_end-by0+20}" fill="transparent"/>']
        g.append(f'<path d="M{SP} {by0-12} C{SP} {by0+8} {BX} {by0-6} {BX} {rows[0][0]}" fill="none" stroke="{c}" stroke-width="1.4"{dash}/>')
        g.append(f'<line x1="{BX}" y1="{rows[0][0]}" x2="{BX}" y2="{line_end}" stroke="{c}" stroke-width="3"{dash}/>')
        for cy_, nd, lines in rows:
            g.append(f'<circle cx="{BX}" cy="{cy_}" r="5.5" fill="{c}"/>')
            bold = nd.get("bold")
            fill = MUTED_LABEL[sty] if nd.get("muted") else LABEL[sty]
            for i, ln in enumerate(lines):
                g.append(text(LX, cy_ + 4 + i * 17, ln, SMALL, 600 if bold else 400, fill))
        if b.get("question_mark"):
            g.append(text(BX, line_end + 18, "?", 20, 700, c, "middle"))
            line_end += 22
        if "zoom" in b:
            z = b["zoom"]; zy = line_end + 18
            zx0, zx1 = 16, PW - 16
            nt = len(z["ticks"])
            zh = 46 + nt * 44 + 8 + 18 * (1 if tw(z['header'].upper(), TAG, 500, mono=True) > zx1 - zx0 - 28 else 0)
            g.append(f'<line x1="{BX}" y1="{line_end-14}" x2="{BX}" y2="{zy}" stroke="{c}" stroke-width="0.8" stroke-opacity="0.6"/>')
            g.append(f'<rect x="{zx0}" y="{zy}" width="{zx1-zx0}" height="{zh}" rx="6" fill="#ffffff" stroke="{c}" stroke-width="1"/>')
            hl = [z["header"]]
            if tw(z["header"].upper(), TAG, 500, mono=True) > zx1 - zx0 - 28:      # balance onto two lines if it overflows
                hl = split2(z["header"], TAG, 500) or hl
            for k, hln in enumerate(hl):
                g.append(text(zx0 + 14, zy + 26 + k * 18, hln, TAG, 500, c, mono=True))
            ty0 = zy + 56 + (len(hl) - 1) * 18
            g.append(f'<line x1="{zx0+20}" y1="{ty0}" x2="{zx0+20}" y2="{ty0+(nt-1)*44}" stroke="{c}" stroke-width="3"/>')
            for i, t in enumerate(z["ticks"]):
                ty = ty0 + i * 44
                g.append(f'<line x1="{zx0+13}" y1="{ty}" x2="{zx0+27}" y2="{ty}" stroke="{c}" stroke-width="2.5"/>')
                g.append(text(zx0 + 42, ty - 2, t["l1"], SMALL, 700, c))
                g.append(text(zx0 + 42, ty + 15, t["l2"], SMALL, 400, INK))
            line_end = zy + zh
        g.append('</g>')
        o.extend(g)
        y = line_end
        ends.append(by0)
    # spine from root down to last branch start
    o.insert(1 if not static else len(o) and 0, "")
    o.append(f'<line x1="{SP}" y1="{root_y+8}" x2="{SP}" y2="{ends[-1]-12}" stroke="{INK}" stroke-width="1.4"/>')
    H = y + 24
    if static:
        o.append(f'<line x1="16" y1="{H}" x2="{PW-16}" y2="{H}" stroke="{GRID}"/>')
        ly = H + 28
        seen, names = set(), []
        for s_ in [d["stub"]] + d["branches"]:
            for nm, _u in s_["story"].get("l", []):
                if nm not in seen:
                    seen.add(nm); names.append(nm)
        src = wrap("Sources: " + "; ".join(names) + ".", SMALL, 400, PW - 32) + wrap(m["credit"], SMALL, 400, PW - 32)
        for ln in src:
            o.append(text(16, ly, ln, SMALL, 400, COOL5)); ly += 19
        H = ly + 6
    o.insert(0, f'<rect width="{PW}" height="{H}" fill="#ffffff"/>')
    alt = alt_text(d)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PW} {H}" width="{PW}" height="{H}" '
           f'role="img" aria-labelledby="t d"><title id="t">{escape(m["title"])}</title>'
           f'<desc id="d">{escape(alt)}</desc>' + "".join(o) + "</svg>")
    return svg, alt, H


def main(src, outdir):
    d = json.load(open(src))
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    svg, alt, H, warns = build(d, "static")
    (out / "fig1-butterfly-v5.svg").write_text(svg)
    (out / "fig1-butterfly-v5-alt.txt").write_text(alt + "\n")
    msvg, _, MH, w2 = build(d, "map")
    (out / "fig1-butterfly-v5-map.svg").write_text(msvg)
    psvg, _, PH = build_phone(d, "static")
    (out / "fig1-butterfly-v5-phone.svg").write_text(psvg)
    pm, _, PMH = build_phone(d, "map")
    (out / "fig1-butterfly-v5-phone-map.svg").write_text(pm)
    print(f"phone static {PW}x{PH:.0f}, map {PW}x{PMH:.0f}")
    print(f"wrote static {W}x{H:.0f}, map {W}x{MH:.0f}")
    for w_ in sorted(set(warns + w2)):
        print("WARN", w_)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

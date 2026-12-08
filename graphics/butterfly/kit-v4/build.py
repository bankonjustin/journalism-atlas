#!/usr/bin/env python3
"""Build the butterfly figure (static SVG) from butterfly.json.

Usage: python3 build.py butterfly.json out.svg
One data file drives the SVG, the alt text and (next step) the interactive page.
"""
import json, sys, datetime
from html import escape

INK, MUTED, GRID = "#16181a", "#5f645e", "#dfe3dc"
GREEN, ORANGE, STUB = "#3d7000", "#d9541a", "#9aa196"
SANS = "'DM Sans', Helvetica, Arial, sans-serif"
MONO = "'Space Mono', 'DejaVu Sans Mono', Menlo, monospace"

W = 760
X0, X1 = 128, 704          # x of axis start / end years
ROOT_Y = 252
GRID_TOP, GRID_BOT = 104, 464

def text(x, y, s, size=12, weight=400, fill=INK, anchor="start", family=SANS, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{extra}>{escape(s)}</text>')

def main(src, out):
    d = json.load(open(src))
    m = d["meta"]
    a0, a1 = m["axis"]["start"], m["axis"]["end"] + 0.5
    X = lambda yr: X0 + (yr - a0) * (X1 - X0) / (a1 - a0)
    color = {"black": INK, "green": GREEN, "green-dashed": GREEN, "orange": ORANGE}
    o = []
    o.append(text(24, 36, m["title"], 22, 700))
    o.append(text(24, 60, m["subtitle"], 13.5, 400, MUTED))

    # decade grid + axis labels
    for t in m["axis"]["ticks"]:
        o.append(f'<line x1="{X(t):.1f}" y1="{GRID_TOP}" x2="{X(t):.1f}" y2="{GRID_BOT}" stroke="{GRID}"/>')
        o.append(text(X(t), 476, str(t), 11, 400, MUTED, "middle", MONO))

    # 1846 stub, with an axis break before ARPANET
    st = d["stub"]
    sx = [34, 76]
    o.append(f'<g class="branch" data-story="{st["id"]}" tabindex="0" role="button" aria-label="{escape(st["story"]["h"])}: open its story">')
    o.append(f'<rect class="hit" x="20" y="{ROOT_Y-20}" width="118" height="62" fill="transparent"/>')
    o.append(f'<line x1="24" y1="{ROOT_Y}" x2="98" y2="{ROOT_Y}" stroke="{STUB}" stroke-width="2" stroke-dasharray="2 3"/>')
    o.append(f'<line x1="112" y1="{ROOT_Y}" x2="{X0}" y2="{ROOT_Y}" stroke="{STUB}" stroke-width="2"/>')
    for bx in (100, 106):
        o.append(f'<line x1="{bx-3}" y1="{ROOT_Y+7}" x2="{bx+3}" y2="{ROOT_Y-7}" stroke="{STUB}" stroke-width="1.4"/>')
    for i, n in enumerate(st["nodes"]):
        o.append(f'<circle cx="{sx[i]}" cy="{ROOT_Y}" r="4.5" fill="{STUB}"/>')
    o.append(text(24, ROOT_Y + 20, st["nodes"][0]["short"], 10, 400, MUTED, family=MONO))
    o.append(text(24, ROOT_Y + 34, st["nodes"][1]["short"], 10, 400, MUTED, family=MONO))
    o.append('</g>')

    ys = {b["id"]: b["y"] for b in d["branches"]}
    for b in d["branches"]:
        c = color[b["style"]]; y = b["y"]
        dashed = b["style"] in ("green-dashed", "orange")   # dash = still being written
        dash = ' stroke-dasharray="6 4"' if dashed else ""
        first = b["nodes"][0]["year"]
        sxp = X(first)
        o.append(f'<g class="branch" data-story="{b["id"]}" tabindex="0" role="button" aria-label="{escape(b["story"]["h"])}: open its story">')
        if "from" in b:
            fx, fy = X(b["from"]["year"]), ys[b["from"]["branch"]]
            o.append(f'<path d="M{fx:.1f} {fy} C{fx+34:.1f} {fy} {sxp-34:.1f} {y} {sxp:.1f} {y}" fill="none" stroke="{c}" stroke-width="1.4"{dash}/>')
        elif b["style"] == "orange":
            o.append(f'<path d="M{X0} {ROOT_Y} C{X0+70} {ROOT_Y} {X0+40} {y} {X0+220} {y} L{sxp:.1f} {y}" fill="none" stroke="{c}" stroke-width="1.4"{dash}/>')
        else:
            o.append(f'<path d="M{X0} {ROOT_Y} C{X0+90} {ROOT_Y} {sxp-90:.1f} {y} {sxp:.1f} {y}" fill="none" stroke="{c}" stroke-width="1.4"/>')
        if b["style"] == "orange":
            end = X(2027.25)
        elif dashed:
            end = X(2026.6)
        else:
            end = X(2026)
        o.append(f'<line x1="{sxp:.1f}" y1="{y}" x2="{end:.1f}" y2="{y}" stroke="{c}" stroke-width="3"{dash}/>')
        hit_x0 = X0 if b["style"] == "orange" else sxp
        o.append(f'<rect class="hit" x="{hit_x0-6:.1f}" y="{y-26}" width="{end-hit_x0+12:.1f}" height="52" fill="transparent"/>')
        for n in b["nodes"]:
            nx = X(n["year"])
            o.append(f'<circle cx="{nx:.1f}" cy="{y}" r="5.5" fill="{c}"/>')
            if not n.get("label"):
                continue
            ly = y - 11 if n["pos"] == "above" else y + 21
            anchor = n.get("anchor", "start")
            fill = c if (n.get("bold") and c != INK) else (MUTED if n.get("muted") else (c if c != INK else INK))
            if n.get("bold"):
                fill = c
            o.append(text(nx, ly, n["label"], 12, 700 if n.get("bold") else 400, fill, anchor))
        if b.get("question_mark"):
            o.append(text(end + 6, y + 6, "?", 18, 700, c))
        if b.get("end_note"):
            o.append(text(end, y - 11, b["end_note"]["text"], 12, 700, c, "end"))
        if "zoom" in b:
            z = b["zoom"]
            bx0, bx1 = X(2026.85), X(2027.3)
            o.append(f'<rect x="{bx0:.1f}" y="{y-7}" width="{bx1-bx0:.1f}" height="14" fill="none" stroke="{c}" stroke-width="1.2"/>')
            zx0, zx1, zy0, zy1 = 360, 736, 494, 572
            o.append(f'<line x1="{bx0:.1f}" y1="{y+7}" x2="{zx0}" y2="{zy0}" stroke="{c}" stroke-width="0.8" stroke-opacity="0.6"/>')
            o.append(f'<line x1="{bx1:.1f}" y1="{y+7}" x2="{zx1}" y2="{zy0}" stroke="{c}" stroke-width="0.8" stroke-opacity="0.6"/>')
            o.append(f'<rect x="{zx0}" y="{zy0}" width="{zx1-zx0}" height="{zy1-zy0}" fill="#fbefe8" stroke="{c}" stroke-width="1"/>')
            o.append(text(zx0 + 12, zy0 + 17, z["header"], 9.5, 700, c, family=MONO, extra=' letter-spacing="0.8"'))
            tl0, tl1, ty = zx0 + 12, zx1 - 12, zy0 + 46
            dates = [datetime.date.fromisoformat(t["date"]) for t in z["ticks"]]
            n_t = len(z["ticks"])
            o.append(f'<line x1="{tl0}" y1="{ty}" x2="{tl1}" y2="{ty}" stroke="{c}" stroke-width="3"/>')
            for i, (t, dt) in enumerate(zip(z["ticks"], dates)):
                tx = tl0 + (i / (n_t - 1)) * (tl1 - tl0)
                anc = "start" if i == 0 else ("end" if i == len(dates) - 1 else "middle")
                o.append(f'<line x1="{tx:.1f}" y1="{ty-6}" x2="{tx:.1f}" y2="{ty+6}" stroke="{c}" stroke-width="2.5"/>')
                o.append(text(tx, ty - 11, t["l1"], 11.5, 700, c, anc))
                o.append(text(tx, ty + 21, t["l2"], 10.5, 400, INK, anc))
        o.append('</g>')

    # root
    o.append(f'<circle cx="{X0}" cy="{ROOT_Y}" r="8" fill="{INK}"/>')
    rl = m.get("root", {}).get("lines", [])
    for i, ln in enumerate(rl):
        o.append(text(X0 - 10, ROOT_Y - 14 - (len(rl) - 1 - i) * 14, ln, 11, 400, MUTED, "end", MONO))

    # footer
    o.append(f'<line x1="24" y1="580" x2="736" y2="580" stroke="{GRID}"/>')
    for i, lg in enumerate(m["legend"]):
        o.append(text(24, 598 + i * 15, lg, 11, 400, MUTED))
    src_y = 598 + len(m["legend"]) * 15 + 4
    seen, names = set(), []
    for st in [d["stub"]] + d["branches"]:
        for nm, _u in st["story"].get("l", []):
            if nm not in seen:
                seen.add(nm); names.append(nm)
    src_line = "Sources: " + "; ".join(names) + ".  " + m["credit"]
    words, lines, cur = src_line.split(" "), [], ""
    for w_ in words:
        if len(cur) + len(w_) + 1 > 118:
            lines.append(cur); cur = w_
        else:
            cur = (cur + " " + w_).strip()
    lines.append(cur)
    for i, ln in enumerate(lines):
        o.append(text(24, src_y + i * 13, ln, 9.5, 400, MUTED, family=MONO))
    H = src_y + len(lines) * 13 + 6
    o.insert(0, f'<rect width="{W}" height="{H}" fill="#ffffff"/>')

    alt = alt_text(d)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'role="img" aria-labelledby="t d"><title id="t">{escape(m["title"])}</title>'
           f'<desc id="d">{escape(alt)}</desc>' + "".join(o) + "</svg>")
    open(out, "w").write(svg)
    open(out.rsplit(".", 1)[0] + "-alt.txt", "w").write(alt + "\n")
    print(f"wrote {out} ({W}x{H}), {len(lines)} source lines")

def alt_text(d):
    m, st = d["meta"], d["stub"]
    style_word = {"black": "", "green": ", in green", "green-dashed": ", in dashed green",
                  "orange": ", in orange"}
    out = [f'{m["title"]}. {m["subtitle"]}']
    root = " then ".join(m.get("root", {}).get("lines", [])) or "the root"
    out.append("A branching timeline rooted at " + root
               + ", with a short grey line running further back to "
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
            out.append("A zoomed panel, " + z["header"].split("\u00b7")[-1].strip().lower()
                       + ": " + "; ".join(f'{t["l1"]}, {t["l2"]}' for t in z["ticks"]) + ".")
    out.extend(m["legend"])
    return " ".join(out)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

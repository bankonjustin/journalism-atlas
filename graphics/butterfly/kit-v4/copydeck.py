#!/usr/bin/env python3
"""Round-trip every editable string in butterfly.json to a flat text file.

  python3 copydeck.py export butterfly.json copy.md
  python3 copydeck.py apply  butterfly.json copy.md

Format: a line starting with @ is a field name. Everything after it, up to the
next @ line, is that field's text. Edit only the text. Leave the @ lines alone.
"""
import json, sys

def fields(d):
    """Yield (key, getter, setter) for every editable string."""
    m = d["meta"]
    yield "title", lambda: m["title"], lambda v: m.__setitem__("title", v)
    yield "subtitle", lambda: m["subtitle"], lambda v: m.__setitem__("subtitle", v)
    yield "credit", lambda: m["credit"], lambda v: m.__setitem__("credit", v)
    for i in range(len(m["root"]["lines"])):
        yield (f"root.line{i+1}", (lambda i=i: m["root"]["lines"][i]),
               (lambda v, i=i: m["root"]["lines"].__setitem__(i, v)))
    for i in range(len(m["legend"])):
        yield (f"legend{i+1}", (lambda i=i: m["legend"][i]),
               (lambda v, i=i: m["legend"].__setitem__(i, v)))
    for sec in [d["stub"]] + d["branches"]:
        sid = sec["id"]
        for i, n in enumerate(sec["nodes"]):
            for f in ("short", "label"):
                if n.get(f):
                    yield (f"{sid}.node{i+1}.{f}", (lambda n=n, f=f: n[f]),
                           (lambda v, n=n, f=f: n.__setitem__(f, v)))
        if sec.get("end_note"):
            e = sec["end_note"]
            yield f"{sid}.end_note", (lambda e=e: e["text"]), (lambda v, e=e: e.__setitem__("text", v))
        if sec.get("zoom"):
            z = sec["zoom"]
            yield f"{sid}.zoom.header", (lambda z=z: z["header"]), (lambda v, z=z: z.__setitem__("header", v))
            for i, t in enumerate(z["ticks"]):
                for f in ("l1", "l2"):
                    yield (f"{sid}.zoom.tick{i+1}.{f}", (lambda t=t, f=f: t[f]),
                           (lambda v, t=t, f=f: t.__setitem__(f, v)))
        s = sec["story"]
        yield f"{sid}.story.heading", (lambda s=s: s["h"]), (lambda v, s=s: s.__setitem__("h", v))
        yield f"{sid}.story.body", (lambda s=s: s["b"]), (lambda v, s=s: s.__setitem__("b", v))

NOTES = {
    "title": "big headline, top left",
    "subtitle": "one line under the title",
    "root.line1": "monospace, right of the grey stub. keep it short",
    "legend1": "the three lines under the rule at the bottom",
    "copy.end_note": "sits right of the dashed green line. long text collides with the Markdown label",
    "wire.story.body": "shows in the side panel of the interactive version, not on the static image",
}

def export(src, out):
    d = json.load(open(src))
    L = ["# Butterfly copy deck",
         "# Edit the text under each @field. Do not change the @field lines.",
         "# Then: python3 copydeck.py apply butterfly.json copy.md", ""]
    last = None
    for k, get, _set in fields(d):
        sec = k.split(".")[0] if "." in k else "meta"
        if sec != last:
            L += [f"{'='*60}", f"# {sec}", ""]
            last = sec
        if k in NOTES:
            L.append(f"#   ({NOTES[k]})")
        L += [f"@{k}", get(), ""]
    open(out, "w").write("\n".join(L) + "\n")
    print(f"wrote {out}: {sum(1 for _ in fields(d))} editable fields")

def apply(src, deck):
    d = json.load(open(src))
    vals, key, buf = {}, None, []
    for line in open(deck).read().splitlines():
        if line.startswith("@"):
            if key: vals[key] = "\n".join(buf).strip()
            key, buf = line[1:].strip(), []
        elif key is not None and not line.startswith("#") and not line.startswith("==="):
            buf.append(line)
    if key: vals[key] = "\n".join(buf).strip()
    n = 0
    for k, get, set_ in fields(d):
        if k in vals and vals[k] != get():
            set_(vals[k]); n += 1
    json.dump(d, open(src, "w"), indent=2, ensure_ascii=False)
    print(f"updated {n} field(s) in {src}")

if __name__ == "__main__":
    (export if sys.argv[1] == "export" else apply)(sys.argv[2], sys.argv[3])

#!/usr/bin/env python3
"""copydeck: one copy file per piece, owned by the writer. Words in copy.md, numbers in stats.json, layout in the builder.

  python3 copydeck.py check   [--dir PIECE_DIR]       lint copy.md against stats.json and the last build
  python3 copydeck.py apply   [--dir PIECE_DIR]       rebuild the page from copy.md + stats.json, then check
  python3 copydeck.py apply   --from EXPORT.md        take the copy.md out of an edit-mode export, archive the export
                                                      in edits/, rebuild and check
  python3 copydeck.py extract [--dir PIECE_DIR]       page (built with COPYDECK_ATTRS=1) -> copy-from-page.md, and diff it
                                                      against copy.md (the round-trip proof)

copy.md format (butterfly key format, grouped under page sections):

  ## Section name
  <!-- section: anchor-id -->

  @body.03
  Paragraph text, with [inline links](https://...) and *emphasis* and **bold** kept as Markdown.
  Numbers are never typed: write {{s:stat_key}} and the value comes from stats.json.
  {{x:name}} marks a slot the builder fills (a computed name, a market list). Leave slots alone.

A line starting with @ names a field; the text runs to the next @ line or ## line. One paragraph per key.
A piece keeps its wiring in PIECE_DIR/copydeck.json:
  {"copy": "copy.md", "stats": "stats.json", "build": "python3 build_nil.py", "page": "out/index.plain.html",
   "used": "out/copy-used.txt", "page_check": "python3 check_nil.py", "allow": "copydeck-allow.txt"}
Builders import this file (Copy class) to read copy.md; they write the keys they used to "used".
"""
import html, json, os, re, shutil, subprocess, sys, time
from collections import OrderedDict

STAT = re.compile(r"\{\{s:([A-Za-z0-9_]+)\}\}")
SLOT = re.compile(r"\{\{x:([A-Za-z0-9_]+)\}\}")
LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\s]+)\)")
KEY = re.compile(r"^@([A-Za-z0-9_.\-]+)\s*$")
EXPORT_MARK = "<!-- copydeck-export -->"


def default_link_attrs(url):
    return ' target="_blank" rel="noopener noreferrer"' if url.startswith(("http://", "https://")) else ""


def parse(text):
    """-> (OrderedDict key -> text, OrderedDict key -> (section title, section id), problems)"""
    keys, where, problems = OrderedDict(), OrderedDict(), []
    sec, sid, cur, buf = "", "", None, []

    def flush():
        if cur is not None:
            paras = [p for p in re.split(r"\n\s*\n", "\n".join(buf).strip()) if p.strip()]
            if len(paras) > 1:
                problems.append("%s: more than one paragraph (one paragraph per key)" % cur)
            keys[cur] = " ".join(" ".join(paras).split()) if paras else ""
            where[cur] = (sec, sid)
    for ln in text.split("\n"):
        s = ln.strip()
        if s == EXPORT_MARK:
            break
        m = re.match(r"^<!--\s*section:\s*(\S+)\s*-->$", s)
        if m:
            sid = m.group(1)
            continue
        if s.startswith("<!--") and s.endswith("-->"):
            continue
        if ln.startswith("## "):
            flush(); cur, buf = None, []
            sec, sid = ln[3:].strip(), ""
            continue
        m = KEY.match(ln)
        if m:
            flush(); cur, buf = m.group(1), []
            if cur in keys:
                problems.append("%s: key appears twice" % cur)
            continue
        if cur is not None:
            buf.append(ln)
    flush()
    return keys, where, problems


class Copy:
    """What a builder uses. raw/text/html/el return strings; every key looked up is recorded in .used."""

    def __init__(self, path, stats=None, link_attrs=None, attrs=False):
        self.path = path
        self.keys, self.where, self.problems = parse(open(path, encoding="utf-8").read())
        self.stats = stats or {}
        self.link_attrs = link_attrs or {}
        self.attrs = attrs   # keep data-copy="key" on elements (preview builds with edit mode only)
        self.used = set()

    def raw(self, key):
        if key not in self.keys:
            sys.exit("copydeck: key @%s is not in %s" % (key, self.path))
        self.used.add(key)
        return self.keys[key]

    def _slots(self, t, slots, esc):
        def f(m):
            n = m.group(1)
            if n not in slots:
                sys.exit("copydeck: slot {{x:%s}} has no value in the builder" % n)
            return esc(str(slots[n]))
        return SLOT.sub(f, t)

    def _stat_plain(self, t):
        def f(m):
            v = self.stats[m.group(1)]
            return "%s%s" % (v["value"], v["unit"])
        return STAT.sub(f, t)

    def text(self, key, **slots):
        """Plain text for attributes (alt, aria-label, meta): Markdown marks dropped, stats resolved to their values, slots filled. Not escaped."""
        t = LINK.sub(lambda m: m.group(1), self.raw(key))
        t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
        t = re.sub(r"(?<!\*)\*(?!\*)(.+?)\*(?!\*)", r"\1", t)
        return self._slots(self._stat_plain(t), slots, lambda s: s)

    def html(self, key, bold="b", **slots):
        """Inline HTML. {{s:..}} tokens are left for the builder's own stats pass; {{x:..}} slots are filled (escaped)."""
        t = self.raw(key)
        links = []

        def lk(m):
            links.append((m.group(1), m.group(2)))
            return "\x00%d\x00" % (len(links) - 1)
        t = LINK.sub(lk, t)
        t = html.escape(t, quote=False)
        t = re.sub(r"\*\*(.+?)\*\*", lambda m: "<%s>%s</%s>" % (bold, m.group(1), bold), t)
        t = re.sub(r"(?<!\*)\*(?!\*)(.+?)\*(?!\*)", r"<em>\1</em>", t)

        def back(m):
            txt, url = links[int(m.group(1))]
            at = self.link_attrs[url] if url in self.link_attrs else default_link_attrs(url)
            return '<a href="%s"%s>%s</a>' % (html.escape(url, quote=True), at, html.escape(txt, quote=False))
        t = re.sub(r"\x00(\d+)\x00", back, t)
        return self._slots(t, slots, lambda s: html.escape(s, quote=False))

    def el(self, key, tag="p", attrs="", bold="b", **slots):
        """A whole block element carrying data-copy="key" (stripped by finalize() unless attrs is on)."""
        return "<%s%s data-copy=\"%s\">%s</%s>" % (tag, attrs, key, self.html(key, bold=bold, **slots), tag)

    def bare(self, key, **slots):
        """Inline text that is not a whole element (a run inside a caption): wrapped in a span only when data-copy is kept."""
        h = self.html(key, **slots)
        return '<span data-copy="%s">%s</span>' % (key, h) if self.attrs else h

    def touch(self, *keys):
        """Mark keys used when the code path that reads them is conditional (a fallback, a skipped exhibit)."""
        for k in keys:
            self.raw(k)

    def finalize(self, page):
        return page if self.attrs else re.sub(r' data-copy="[^"]*"', "", page)

    def write_used(self, path):
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        open(path, "w", encoding="utf-8").write("\n".join(sorted(self.used)) + "\n")


# ------------------------------------------------------------------------------------------ check
DEFAULT_ALLOW = [  # numbers a sentence may carry without a stats key: dates, years, part numbers, station names, ids
    r"(?:Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)\.?\s*\d+(?:\s*(?:to|or|and|–|-)\s*\d+)?",
    r"\b(?:19|20)\d\d\b", r"EN-\d{3}", r"Part [12]", r"\b\d{1,2}(?:st|nd|rd|th)\b",
]


def load_allow(path):
    pats = list(DEFAULT_ALLOW)
    if path and os.path.exists(path):
        for ln in open(path, encoding="utf-8"):
            ln = ln.strip()
            if ln and not ln.startswith("#"):
                pats.append(ln)
    return re.compile("|".join("(?:%s)" % p for p in pats), re.I)


def prose(t):
    t = STAT.sub(" ", t)
    t = SLOT.sub(" ", t)
    t = LINK.sub(lambda m: m.group(1), t)
    return t


def check(cfg, base):
    p = lambda k: os.path.join(base, cfg[k]) if cfg.get(k) else None
    fails, warns = [], []
    keys, where, problems = parse(open(p("copy"), encoding="utf-8").read())
    fails += problems
    stats = json.load(open(p("stats"), encoding="utf-8"))
    allow = load_allow(p("allow"))
    for k, t in keys.items():
        for m in STAT.finditer(t):
            if m.group(1) not in stats:
                fails.append("@%s: placeholder {{s:%s}} is not in stats.json" % (k, m.group(1)))
        for m in re.finditer(r"\{\{(?!s:|x:)[^}]*\}\}|\{\{[sx]:[^A-Za-z0-9_][^}]*\}\}", t):
            fails.append("@%s: malformed placeholder %s" % (k, m.group(0)))
        rest = allow.sub(" ", prose(t))
        for m in re.finditer(r"\d[\d,.]*", rest):
            fails.append("@%s: bare number %r in prose (use a {{s:key}} or add it to the allowlist): ...%s" % (
                k, m.group(0), re.sub(r"\s+", " ", rest[max(0, m.start() - 30):m.end() + 20])))
    shaky = sorted(k for k, v in stats.items() if isinstance(v, dict) and (v.get("unverified") is True or v.get("status") == "candidate"))
    if shaky:  # only the stats this copy actually uses matter for going live
        usedk = {m.group(1) for t in keys.values() for m in STAT.finditer(t)}
        mine = [k for k in shaky if k in usedk]
        warns.append("%d of %d stats are unverified/candidate; %d of them are used in copy.md: %s" % (len(shaky), len(stats), len(mine), ", ".join(mine) or "none"))
    used = p("used")
    if used and os.path.exists(used):
        u = {l.strip() for l in open(used, encoding="utf-8") if l.strip()}
        for k in keys:
            if k not in u:
                fails.append("@%s is in copy.md but the builder never used it" % k)
        for k in sorted(u - set(keys)):
            fails.append("@%s is used by the builder but missing from copy.md" % k)
    else:
        warns.append("no used-keys file (%s): run apply first to check key coverage" % cfg.get("used"))
    return fails, warns, len(keys)


# ------------------------------------------------------------------------------------------ extract
def inline_md(inner):
    """The inner HTML of a data-copy element back to Markdown (links, em, strong/b, stat spans)."""
    t = re.sub(r'<span data-stat="([A-Za-z0-9_]+)">.*?</span>', r"{{s:\1}}", inner, flags=re.S)
    t = re.sub(r'<a [^>]*href="([^"]*)"[^>]*>(.*?)</a>', lambda m: "[%s](%s)" % (m.group(2), html.unescape(m.group(1))), t, flags=re.S)
    t = re.sub(r"<(b|strong)>(.*?)</\1>", r"**\2**", t, flags=re.S)
    t = re.sub(r"<em>(.*?)</em>", r"*\1*", t, flags=re.S)
    return html.unescape(re.sub(r"<[^>]+>", "", t))


def extract(page_html):
    out = OrderedDict()
    for m in re.finditer(r'<(\w+)[^>]*? data-copy="([^"]+)"[^>]*>(.*?)</\1>', page_html, flags=re.S):
        out[m.group(2)] = " ".join(inline_md(m.group(3)).split())
    return out


# ------------------------------------------------------------------------------------------ cli
def load_cfg(d):
    d = os.path.abspath(d)
    cfg = json.load(open(os.path.join(d, "copydeck.json"), encoding="utf-8"))
    return cfg, d


def run(cmd, cwd, env=None):
    return subprocess.run(cmd, shell=True, cwd=cwd, env=dict(os.environ, **(env or {}))).returncode


def report(fails, warns, n):
    for w in warns[:6]:
        print("WARN:", w)
    if len(warns) > 6:
        print("WARN: ... and %d more warnings" % (len(warns) - 6))
    for f in fails:
        print("FAIL:", f)
    print("copydeck check: %d keys, %d failures" % (n, len(fails)))


def main(argv):
    if not argv or argv[0] not in ("check", "apply", "extract"):
        print(__doc__); return 2
    cmd, args = argv[0], argv[1:]
    d = args[args.index("--dir") + 1] if "--dir" in args else "."
    src = args[args.index("--from") + 1] if "--from" in args else None
    cfg, base = load_cfg(d)
    if cmd == "check":
        fails, warns, n = check(cfg, base); report(fails, warns, n)
        if cfg.get("page_check") and not fails:
            return run(cfg["page_check"], base)
        return 1 if fails else 0
    if cmd == "apply":
        copy_path = os.path.join(base, cfg["copy"])
        if src:
            body = open(src, encoding="utf-8").read().split(EXPORT_MARK)[0].rstrip() + "\n"
            keys_new, _, probs = parse(body)
            if probs:
                print("FAIL: export is not a valid copy.md:", *probs, sep="\n  "); return 1
            keys_old, _, _ = parse(open(copy_path, encoding="utf-8").read())
            if set(keys_new) != set(keys_old):
                print("FAIL: key set changed (missing: %s; new: %s)" % (sorted(set(keys_old) - set(keys_new)), sorted(set(keys_new) - set(keys_old)))); return 1
            os.makedirs(os.path.join(base, "edits"), exist_ok=True)
            shutil.copy(copy_path, os.path.join(base, "edits", "copy.before-%s.md" % time.strftime("%Y%m%d-%H%M")))
            open(copy_path, "w", encoding="utf-8").write(body)
            shutil.move(src, os.path.join(base, "edits", os.path.basename(src)))
            print("copy.md replaced from export; export moved to edits/; previous copy.md saved in edits/")
        rc = run(cfg["build"], base)
        if rc:
            print("FAIL: build exited %d" % rc); return rc
        fails, warns, n = check(cfg, base); report(fails, warns, n)
        if fails:
            return 1
        return run(cfg["page_check"], base) if cfg.get("page_check") else 0
    if cmd == "extract":
        pagep = os.path.join(base, cfg["page"])
        got = extract(open(pagep, encoding="utf-8").read())
        want, _, _ = parse(open(os.path.join(base, cfg["copy"]), encoding="utf-8").read())
        os.makedirs(os.path.join(base, "out"), exist_ok=True)
        outp = os.path.join(base, "out", "copy-from-page.md")
        open(outp, "w", encoding="utf-8").write("".join("@%s\n%s\n\n" % (k, v) for k, v in got.items()))

        def same(k):  # a {{x:slot}} in copy.md matches whatever the builder put there
            if "{{x:" not in want[k]:
                return got[k] == want[k]
            pat = "".join(".+?" if SLOT.fullmatch(part) else re.escape(part) for part in re.split(r"(\{\{x:[A-Za-z0-9_]+\}\})", want[k]))
            return re.fullmatch(pat, got[k]) is not None
        bad = [k for k in got if k in want and not same(k)]
        print("extract: %d keys found on the page (data-copy), %d differ from copy.md; wrote %s" % (len(got), len(bad), outp))
        for k in bad[:20]:
            print(" differs @%s\n   page: %s\n   copy: %s" % (k, got[k][:140], want[k][:140]))
        miss = [k for k in want if k not in got]
        print("keys in copy.md with no data-copy element on the page (attribute-only or conditional keys): %d" % len(miss))
        return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

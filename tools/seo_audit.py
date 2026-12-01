#!/usr/bin/env python3
"""
Crawl a built copy of the site and report what search engines and AI crawlers see.

    python3 tools/seo_audit.py [dist/qa]    -> docs/seo-audit-data.json and a printed summary

Reads raw HTML only (no JavaScript), which is how GPTBot, ClaudeBot and
PerplexityBot read pages.
"""
import collections, json, os, re, sys
from html.parser import HTMLParser

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DIST = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else "dist/qa")

INTENT = {
    "/": "Navigational + commercial (brand, 'healthcare staffing agency')",
    "/hire-staff/": "Commercial (compare services, cost factors)",
    "/hire-staff/emergency-cover/": "Transactional, urgent ('emergency care staff today')",
    "/hire-staff/temporary-staffing/": "Commercial ('temporary care staff', block booking)",
    "/hire-staff/nursing-staff/": "Commercial ('agency nurses for care homes')",
    "/sectors/care-homes/": "Commercial ('care home agency staff')",
    "/sectors/supported-living/": "Commercial ('supported living support workers agency')",
    "/sectors/mental-health/": "Commercial ('RMN agency', 'mental health HCA agency')",
    "/request-staff/": "Transactional (form)",
    "/compliance/": "Commercial investigation (trust, registrations)",
    "/candidates/": "Commercial, worker side ('care agency jobs')",
    "/candidates/register/": "Transactional, worker side (registration form)",
    "/candidates/timesheet/": "Navigational (existing workers)",
    "/jobs/": "Commercial, worker side (roles)",
    "/jobs/healthcare-assistant/": "Commercial/informational ('agency HCA jobs', 'HCA duties')",
    "/jobs/support-worker/": "Commercial/informational ('agency support worker jobs')",
    "/jobs/registered-nurse/": "Commercial/informational ('agency nurse jobs')",
    "/about-us/": "Navigational/trust (who is Aviteus)",
    "/contact-us/": "Navigational/local (phone, address)",
    "/resources/": "Informational hub",
    "/resources/checks-before-booking-agency-staff/": "Informational ('checks before using agency staff')",
    "/resources/plan-for-staff-shortages/": "Informational ('care home staff shortage plan')",
    "/resources/agency-registration-documents/": "Informational ('documents needed for care agency')",
    "/privacy-policy/": "Legal", "/cookie-policy/": "Legal", "/accessibility/": "Legal",
    "/thank-you/employer/": "Utility (noindex)", "/thank-you/candidate/": "Utility (noindex)",
    "/thank-you/message/": "Utility (noindex)", "/enquiry-problem/": "Utility (noindex)",
}

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""; self.meta = {}; self.links_rel = {}; self.h = []; self.links = []
        self.ld = []; self.imgs = []; self._in = []; self._buf = ""; self._ld = False
        self.main_text = []; self._main = 0; self._heading = None; self._script = False; self.content_links = []
    def handle_starttag(self, t, a):
        a = dict(a)
        if t == "title": self._in.append("title")
        if t == "meta" and a.get("name"): self.meta[a["name"]] = a.get("content", "")
        if t == "meta" and a.get("property"): self.meta[a["property"]] = a.get("content", "")
        if t == "link" and a.get("rel"): self.links_rel[a["rel"]] = a.get("href", "")
        if t == "script":
            self._script = True
            if a.get("type") == "application/ld+json": self._ld = True; self._buf = ""
        if t == "main": self._main += 1
        if t in ("h1", "h2", "h3", "h4"): self._heading = [t, ""]
        if t == "a" and a.get("href"):
            self.links.append(a["href"])
            if self._main: self.content_links.append(a["href"])
        if t == "img": self.imgs.append(a)
    def handle_endtag(self, t):
        if t == "title" and self._in: self._in.pop()
        if t == "script":
            self._script = False
            if self._ld:
                try: self.ld.append(json.loads(self._buf))
                except Exception as e: self.ld.append({"_error": str(e)})
                self._ld = False
        if t == "main": self._main -= 1
        if self._heading and t == self._heading[0]:
            self.h.append((t, re.sub(r"\s+", " ", self._heading[1]).strip())); self._heading = None
    def handle_data(self, d):
        if self._in: self.title += d
        if self._ld: self._buf += d
        elif self._main and not self._script: self.main_text.append(d)
        if self._heading is not None: self._heading[1] += d

def types(ld):
    out = []
    def walk(x):
        if isinstance(x, dict):
            if "@type" in x: out.append(x["@type"] if isinstance(x["@type"], str) else "/".join(x["@type"]))
            for k, v in x.items():
                if k in ("@graph", "mainEntity", "itemListElement"): walk(v)
        elif isinstance(x, list):
            for i in x: walk(i)
    walk(ld); return sorted(set(out))

def norm(href):
    href = href.split("#")[0].split("?")[0]
    if not href.startswith("/"): return None
    return href

pages = {}
for dirpath, _, files in os.walk(DIST):
    for f in files:
        if f != "index.html": continue
        rel = "/" + os.path.relpath(dirpath, DIST).replace(os.sep, "/") + "/"
        rel = "/" if rel == "/./" else rel
        p = Page(); p.feed(open(os.path.join(dirpath, f), encoding="utf-8").read())
        pages[rel] = p

existing_files = set()
for dirpath, _, files in os.walk(DIST):
    for f in files:
        existing_files.add("/" + os.path.relpath(os.path.join(dirpath, f), DIST).replace(os.sep, "/"))

inbound_all, inbound_content = collections.defaultdict(set), collections.defaultdict(set)
broken = []
for path, p in pages.items():
    for h in set(p.links):
        n = norm(h)
        if n is None: continue
        if n in pages: inbound_all[n].add(path)
        elif n not in existing_files and not n.startswith("/files/") and not n.startswith("/images/") and n != "/favicon.ico":
            broken.append((path, h))
    for h in set(p.content_links):
        n = norm(h)
        if n in pages and n != path: inbound_content[n].add(path)

# click depth from home, following every link
depth = {"/": 0}; q = collections.deque(["/"])
while q:
    cur = q.popleft()
    for h in pages[cur].links:
        n = norm(h)
        if n in pages and n not in depth:
            depth[n] = depth[cur] + 1; q.append(n)

rows = []
titles, descs = collections.defaultdict(list), collections.defaultdict(list)
for path in sorted(pages):
    p = pages[path]
    words = len(re.findall(r"[A-Za-z0-9£'’-]+", " ".join(p.main_text)))
    h1 = [t for lvl, t in p.h if lvl == "h1"]
    levels = [int(l[1]) for l, _ in p.h]
    skips = [f"h{a}->h{b}" for a, b in zip(levels, levels[1:]) if b > a + 1]
    desc = p.meta.get("description", "")
    robots = p.meta.get("robots", "")
    titles[p.title].append(path); descs[desc].append(path)
    rows.append({
        "path": path, "title": p.title, "title_len": len(p.title), "description_len": len(desc),
        "h1": h1, "h1_count": len(h1), "heading_skips": skips, "words": words,
        "schema": types(p.ld), "schema_errors": [x["_error"] for x in p.ld if "_error" in x],
        "links_out_content": len({norm(h) for h in p.content_links if norm(h) in pages}),
        "links_in_content": len(inbound_content[path]), "links_in_any": len(inbound_all[path]),
        "depth": depth.get(path), "canonical": p.links_rel.get("canonical", ""), "robots": robots,
        "imgs_no_alt": sum(1 for i in p.imgs if not i.get("alt")),
        "imgs_no_dims": sum(1 for i in p.imgs if not (i.get("width") and i.get("height"))),
        "has_updated_date": bool(re.search(r"Last updated", " ".join(p.main_text))),
        "intent": INTENT.get(path, "?"),
    })

issues = []
for r in rows:
    idx = not r["intent"].startswith("Utility")  # the QA build is noindex everywhere on purpose
    if r["title_len"] > 60: issues.append(("Title over 60 characters", r["path"], f'{r["title_len"]}: {r["title"]}'))
    if r["description_len"] == 0: issues.append(("Missing meta description", r["path"], ""))
    elif r["description_len"] > 160: issues.append(("Meta description over 160 characters", r["path"], str(r["description_len"])))
    elif r["description_len"] < 70 and idx: issues.append(("Meta description under 70 characters", r["path"], str(r["description_len"])))
    if r["h1_count"] != 1: issues.append(("H1 count is not 1", r["path"], str(r["h1_count"])))
    if r["heading_skips"]: issues.append(("Heading level skipped", r["path"], ", ".join(r["heading_skips"])))
    if idx and r["words"] < 300 and r["intent"].split(" ")[0] not in ("Utility", "Legal", "Transactional", "Navigational"): issues.append(("Thin page (under 300 words of main content)", r["path"], str(r["words"])))
    if idx and r["links_in_content"] == 0 and r["path"] != "/": issues.append(("No in-content links point here (nav/footer only)", r["path"], f'{r["links_in_any"]} links in total'))
    if r["links_in_any"] == 0 and r["path"] != "/": issues.append(("Orphan page", r["path"], ""))
    if r["depth"] is None or r["depth"] > 3: issues.append(("More than 3 clicks from home", r["path"], str(r["depth"])))
    if r["imgs_no_alt"]: issues.append(("Image without alt text", r["path"], str(r["imgs_no_alt"])))
    if r["schema_errors"]: issues.append(("Invalid JSON-LD", r["path"], "; ".join(r["schema_errors"])))
    if idx and not r["has_updated_date"]: issues.append(("No visible 'Last updated' date", r["path"], ""))
for t, ps in titles.items():
    if len(ps) > 1: issues.append(("Duplicate title", ", ".join(ps), t))
for d, ps in descs.items():
    if d and len(ps) > 1: issues.append(("Duplicate meta description", ", ".join(ps), d[:60]))
for src, h in broken: issues.append(("Broken internal link", src, h))

out = {"dist": os.path.relpath(DIST, ROOT), "pages": rows, "issues": issues}
os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, "docs", "seo-audit-data.json"), "w"), indent=2, ensure_ascii=False)
c = collections.Counter(i[0] for i in issues)
print(f"{len(rows)} pages crawled from {out['dist']}")
for k, v in c.most_common(): print(f"  {v:3}  {k}")

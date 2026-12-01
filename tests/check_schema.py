#!/usr/bin/env python3
"""
Validate every page's JSON-LD in a built site.

    python3 tests/check_schema.py [dist/qa]

1. Strict type-check of each @graph against the schema.org vocabulary, using
   schema-dts (Google's TypeScript types for schema.org) and tsc.
2. Google rich-result rules: required fields for Article, FAQPage,
   BreadcrumbList and the Organization, and every @id reference resolves.
"""
import json, os, re, subprocess, sys, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DIST = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else "dist/qa")
TESTS = os.path.dirname(os.path.abspath(__file__))

problems, ts, n = [], ['import type { Graph } from "schema-dts";'], 0
for dirpath, _, files in sorted(os.walk(DIST)):
    if "index.html" not in files:
        continue
    path = "/" + os.path.relpath(dirpath, DIST).replace(os.sep, "/") + "/"
    path = "/" if path == "/./" else path
    for raw in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', open(os.path.join(dirpath, "index.html"), encoding="utf-8").read(), re.S):
        n += 1
        g = json.loads(raw)
        ts.append(f"// {path}\nconst g{n}: Graph = {raw};")
        nodes = g.get("@graph", [])
        ids, refs = {x.get("@id") for x in nodes}, set()
        def walk(x):
            if isinstance(x, dict):
                if set(x) == {"@id"}:
                    refs.add(x["@id"])
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk(nodes)
        for r in sorted(refs - ids):
            problems.append(f"{path}: unresolved @id {r}")
        for x in nodes:
            t = x["@type"]
            if isinstance(t, list):
                problems.append(f"{path}: node with more than one @type")
                continue
            if t == "Article":
                for k in ("headline", "image", "datePublished", "dateModified", "author", "publisher"):
                    if not x.get(k):
                        problems.append(f"{path}: Article missing {k}")
            if t == "FAQPage":
                for q in x.get("mainEntity", []):
                    if not q.get("acceptedAnswer", {}).get("text"):
                        problems.append(f"{path}: FAQ question without an answer")
            if t == "BreadcrumbList":
                for i, it in enumerate(x["itemListElement"]):
                    if it["position"] != i + 1 or not it.get("item", "").startswith("https://"):
                        problems.append(f"{path}: breadcrumb item {i + 1} malformed")
            if t == "EmploymentAgency":
                for k in ("name", "address", "telephone", "url", "logo", "geo", "sameAs"):
                    if k not in x:
                        problems.append(f"{path}: Organization missing {k}")

with tempfile.TemporaryDirectory(dir=TESTS) as tmp:
    f = os.path.join(tmp, "graphs.ts")
    open(f, "w").write("\n".join(ts) + "\nexport {};\n")
    tsc = os.path.join(TESTS, "node_modules", ".bin", "tsc")
    r = subprocess.run([tsc, "--noEmit", "--strict", "--skipLibCheck", "--target", "es2020", "--moduleResolution", "node", f],
                       capture_output=True, text=True, cwd=TESTS)
    if r.returncode:
        problems += ["schema.org type error: " + line for line in r.stdout.splitlines()[:20]]

print(f"{n} JSON-LD graphs checked in {os.path.relpath(DIST, ROOT)}")
print("PASS: schema.org types, Google rules and @id links" if not problems else "\n".join("FAIL " + p for p in problems))
sys.exit(1 if problems else 0)

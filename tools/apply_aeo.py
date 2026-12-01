#!/usr/bin/env python3
"""
Write the direct answers, key takeaways and visible FAQs from content/aeo.py
into src/pages. Safe to run again: every block it writes sits between
<!--aeo:...:start--> and <!--aeo:...:end--> markers and is replaced in place.

    python3 tools/apply_aeo.py
"""
import html, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "content"))
import aeo  # noqa: E402

PAGES = os.path.join(ROOT, "src", "pages")

# Phrases in FAQ answers that become contextual internal links (first match only).
LINKS = [
    ("checklist for care managers", "/resources/checks-before-booking-agency-staff/"),
    ("compliance page", "/compliance/"),
    ("privacy notice", "/privacy-policy/"),
    ("timesheets page", "/candidates/timesheet/"),
    ("block booking", "/hire-staff/temporary-staffing/"),
    ("Block booking", "/hire-staff/temporary-staffing/"),
    ("online request form", "/request-staff/"),
    ("Companies House register", "https://find-and-update.company-information.service.gov.uk/company/13337393"),
    ("NMC register", "https://www.nmc.org.uk/registration/search-the-register/"),
    ("Agency Workers Regulations 2010", "https://www.legislation.gov.uk/uksi/2010/93/contents"),
    ("National Living Wage", "https://www.gov.uk/national-minimum-wage-rates"),
    ("Care Certificate", "https://www.skillsforcare.org.uk/Developing-your-workforce/Care-Certificate/Care-Certificate.aspx"),
]


def esc(s):
    return html.escape(s, quote=False)


def linkify(text, path):
    out = esc(text)
    used = 0
    for phrase, href in LINKS:
        if used >= 2 or href.rstrip("/") == path.rstrip("/"):
            continue
        p = esc(phrase)
        if p in out and "<a " not in out.split(p, 1)[0][-200:]:
            ext = ' rel="noopener"' if href.startswith("http") else ""
            out = out.replace(p, f'<a href="{href}"{ext}>{p}</a>', 1)
            used += 1
    return out


def answer_card(path, inline):
    q, a, takeaways = aeo.ANSWERS[path]
    items = "".join(f"<li>{esc(t)}</li>" for t in takeaways)
    card = (f'<div class="answer-card" id="short-answer">\n'
            f'  <p class="answer-card__label">Short answer</p>\n'
            f'  <h2 class="answer-card__q">{esc(q)}</h2>\n'
            f'  <p class="answer-card__text">{esc(a)}</p>\n'
            f'  <div class="takeaways"><h3 class="takeaways__h">Key takeaways</h3><ul>{items}</ul></div>\n'
            f'</div>')
    if inline:
        return card
    return (f'<section class="section section--answer" aria-label="Short answer">\n'
            f'  <div class="container narrow">\n{card}\n  </div>\n</section>')


def faq_items(path):
    return "\n".join(
        f'        <details><summary>{esc(q)}</summary><div><p>{linkify(a, path)}</p></div></details>'
        for q, a in aeo.FAQS[path])


def wrap(name, inner):
    return f"<!--aeo:{name}:start-->\n{inner}\n<!--aeo:{name}:end-->"


def replace_block(text, name, inner):
    pat = re.compile(rf"<!--aeo:{name}:start-->.*?<!--aeo:{name}:end-->", re.S)
    if pat.search(text):
        return pat.sub(lambda m: wrap(name, inner), text), True
    if f"<!--aeo:{name}-->" in text:
        return text.replace(f"<!--aeo:{name}-->", wrap(name, inner)), True
    return text, False


def element_span(text, start):
    """Given the index of an opening <div or <section, return the end index of its closing tag."""
    tag = re.match(r"<(\w+)", text[start:]).group(1)
    depth, i = 0, start
    for m in re.finditer(rf"<(/?){tag}\b[^>]*>", text[start:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return start + m.end()
    raise ValueError("unbalanced " + tag)


def set_updated(meta_block):
    if re.search(r"^updated:", meta_block, re.M):
        return re.sub(r"^updated:.*$", f"updated: {aeo.UPDATED}", meta_block, flags=re.M)
    return meta_block.rstrip() + f"\nupdated: {aeo.UPDATED}\n"


def apply(file):
    text = open(file, encoding="utf-8").read()
    m = re.match(r"(\s*<!--meta\s*)(.*?)(-->)", text, re.S)
    path = re.search(r"^path:\s*(\S+)", m.group(2), re.M).group(1)
    if path.startswith(("/thank-you/", "/enquiry-problem/", "/404/")):
        return None
    text = m.group(1) + set_updated(m.group(2)) + m.group(3) + text[m.end():]
    changed = ["updated"]
    article = '<article class="section">' in text and 'class="prose"' in text

    if path in aeo.ANSWERS:
        inner = answer_card(path, inline=article)
        text, done = replace_block(text, "answer", inner)
        if not done and article:
            # Existing guides: the "short answer" heading and paragraph become the card.
            sa = re.search(r'\s*<h2>The short answer</h2>\s*<p>.*?</p>', text, re.S)
            if sa:
                text = text[:sa.start()] + "\n" + wrap("answer", inner) + text[sa.end():]
            else:
                intro = re.search(r'<p class="intro">.*?</p>', text, re.S)
                text = text[:intro.end()] + "\n" + wrap("answer", inner) + text[intro.end():]
            done = True
        if not done:
            # Section pages: after the opening band (after the quick routes on the home page).
            ends = [mm.end() for mm in re.finditer(r"</section>", text)]
            at = ends[1] if path == "/" else ends[0]
            text = text[:at] + "\n\n" + wrap("answer", inner) + text[at:]
        changed.append("answer")

    if path in aeo.FAQS:
        items = faq_items(path)
        heading = aeo.FAQ_HEADINGS.get(path, "Common questions")
        section = (f'<section class="faq mt-6" aria-labelledby="faq-title">\n'
                   f'        <h2 id="faq-title">{esc(heading)}</h2>\n{items}\n      </section>')
        text, done = replace_block(text, "faq", section if article else items)
        if not done:
            fm = re.search(r'<(div|section) class="faq\b[^"]*"[^>]*>', text)
            if fm:
                end = element_span(text, fm.start())
                block = text[fm.start():end]
                open_tag = fm.group(0)
                close = f"</{fm.group(1)}>"
                head = re.search(r"<h2[^>]*>.*?</h2>", block, re.S)
                keep = (head.group(0) + "\n") if head else ""
                new = f"{open_tag}\n        {keep}{wrap('faq', items)}\n      {close}"
                text = text[:fm.start()] + new + text[end:]
            else:
                new = (f'<section class="section section--bg">\n  <div class="container narrow">\n'
                       f'    <h2>{esc(heading)}</h2>\n    <div class="faq mt-5">\n{wrap("faq", items)}\n    </div>\n  </div>\n</section>\n')
                strips = [mm.start() for mm in re.finditer(r'<section class="section pt-0">', text)]
                at = strips[-1] if strips else len(text.rstrip())
                text = text[:at] + new + "\n" + text[at:]
        sm = re.search(r"^schema:(.*)$", text, re.M)
        if sm and "faq" not in sm.group(1):
            text = text[:sm.end()] + ",faq" + text[sm.end():]
        elif not sm:
            text = text.replace("\n-->", "\nschema: faq\n-->", 1)
        changed.append("faq")

    if path in aeo.RELATED:
        items = "".join(f'<li><a href="{t}">{esc(a)}</a></li>' for t, a, _ in aeo.RELATED[path])
        if article:
            block = f'<nav class="related" aria-label="Related reading"><h2 class="h4">Related reading</h2><ul>{items}</ul></nav>'
            text, done = replace_block(text, "related", block)
            if not done:
                at = text.index('<div class="sources">')
                text = text[:at] + wrap("related", block) + "\n\n      " + text[at:]
        else:
            block = (f'<section class="section related-band" aria-label="Related reading">\n  <div class="container">\n'
                     f'    <nav class="related"><h2 class="h4">Related reading</h2><ul>{items}</ul></nav>\n  </div>\n</section>')
            text, done = replace_block(text, "related", block)
            if not done:
                strips = [mm.start() for mm in re.finditer(r'<section class="section pt-0">', text)]
                at = strips[-1] if strips else len(text.rstrip())
                text = text[:at] + wrap("related", block) + "\n\n" + text[at:]
        changed.append("related")

    open(file, "w", encoding="utf-8").write(text)
    return path, changed


def main():
    seen = set()
    for dirpath, _, files in os.walk(PAGES):
        for f in sorted(files):
            if f.endswith(".html"):
                r = apply(os.path.join(dirpath, f))
                if r:
                    seen.add(r[0])
                    print(f"  {r[0]:52} {', '.join(r[1])}")
    missing = (set(aeo.ANSWERS) | set(aeo.FAQS) | set(aeo.RELATED)) - seen
    if missing:
        sys.exit(f"no page found for: {sorted(missing)}")


if __name__ == "__main__":
    main()

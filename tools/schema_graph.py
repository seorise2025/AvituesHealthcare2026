"""
One JSON-LD @graph per page, every node linked by @id to a single master
Organization. Built from the filtered page, so it only states what visitors see.

Node ids (site = https://aviteushealthcare.co.uk):
  site/#organisation   EmploymentAgency (a LocalBusiness subtype)
  site/#logo           ImageObject
  site/#website        WebSite
  url#webpage          WebPage / AboutPage / ContactPage / CollectionPage (+ FAQPage)
  url#breadcrumb       BreadcrumbList
  url#service          Service            (service and sector pages)
  url#article          Article            (guides)
  url#howto            HowTo              (step-by-step guides with visible steps)

Not included on purpose:
  - WebSite SearchAction: the site has no search, and Google retired the
    sitelinks search box in November 2024.
  - aggregateRating / Review: no genuine, verifiable reviews on file yet.
  - Person authors: needs client input (names, roles, credentials).
"""
import html
import re

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
GEO = {"@type": "GeoCoordinates", "latitude": 51.586254, "longitude": -0.308263}  # postcodes.io, HA3 8DD


def _text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def organisation(cfg, approved):
    b, site = cfg["business"], cfg["site_url"]
    org = {
        "@type": "EmploymentAgency",
        "@id": site + "/#organisation",
        "name": b["trading_name"],
        "legalName": b["legal_name"],
        "url": site + "/",
        "logo": {"@id": site + "/#logo"},
        "image": {"@id": site + "/#logo"},
        "description": ("Healthcare staffing agency supplying agency nurses, healthcare assistants, senior carers "
                        "and support workers to care homes, supported living and mental health services."),
        "telephone": b["phone_intl"],
        "email": b["email"],
        "foundingDate": b["founded"],
        "address": {"@type": "PostalAddress", "streetAddress": b["trading_address"]["street"],
                    "addressLocality": b["trading_address"]["locality"], "addressRegion": "London",
                    "postalCode": b["trading_address"]["postcode"], "addressCountry": "GB"},
        "geo": GEO,
        "identifier": [
            {"@type": "PropertyValue", "propertyID": "Companies House company number", "value": b["company_number"]},
            {"@type": "PropertyValue", "propertyID": "ICO registration number", "value": b["ico_registration"]},
        ],
        "knowsAbout": ["Agency nursing", "Healthcare assistants", "Support workers", "Care home staffing",
                       "Supported living staffing", "Mental health staffing", "Temporary staffing"],
        "sameAs": b["same_as"],
        "contactPoint": {"@type": "ContactPoint", "contactType": "customer service", "telephone": b["phone_intl"],
                         "email": b["email"], "availableLanguage": "en-GB", "areaServed": "GB"},
    }
    if approved("h24"):
        hours = {"@type": "OpeningHoursSpecification", "dayOfWeek": DAYS, "opens": "00:00", "closes": "23:59"}
        org["openingHoursSpecification"] = hours
        org["contactPoint"]["hoursAvailable"] = hours
    if approved("coverage"):
        org["areaServed"] = {"@type": "Country", "name": "United Kingdom"}
        org["contactPoint"]["areaServed"] = "GB"
    if b.get("vat_number"):
        org["vatID"] = b["vat_number"]
    return org


def logo(cfg):
    site = cfg["site_url"]
    return {"@type": "ImageObject", "@id": site + "/#logo", "url": site + "/images/logo.png",
            "contentUrl": site + "/images/logo.png", "caption": "Aviteus Healthcare logo",
            "width": {"@type": "QuantitativeValue", "value": 454, "unitText": "px"},
            "height": {"@type": "QuantitativeValue", "value": 236, "unitText": "px"}}


def website(cfg):
    site = cfg["site_url"]
    return {"@type": "WebSite", "@id": site + "/#website", "url": site + "/", "name": "Aviteus Healthcare",
            "publisher": {"@id": site + "/#organisation"}, "inLanguage": "en-GB"}


def breadcrumb(meta, site, url):
    crumbs = meta.get("breadcrumb")
    if not crumbs:
        return None
    items = []
    for i, p in enumerate([p.strip() for p in crumbs.split(">")]):
        name, path = p.split("=") if "=" in p else (p, meta["path"])
        items.append({"@type": "ListItem", "position": i + 1, "name": name.strip(), "item": site + path.strip()})
    return {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": items}


def faq_entities(doc):
    items = re.findall(r"<details[^>]*>\s*<summary>(.*?)</summary>\s*<div>(.*?)</div>", doc, re.S)
    return [{"@type": "Question", "name": _text(q), "acceptedAnswer": {"@type": "Answer", "text": _text(a)}}
            for q, a in items]


def howto_steps(doc):
    ol = re.search(r'<ol class="howto">(.*?)</ol>', doc, re.S)
    if not ol:
        return []
    steps = []
    for i, li in enumerate(re.findall(r"<li>(.*?)</li>", ol.group(1), re.S)):
        name = re.search(r"<strong>(.*?)</strong>", li, re.S)
        steps.append({"@type": "HowToStep", "position": i + 1,
                      "name": _text(name.group(1)).rstrip(".") if name else _text(li)[:60],
                      "text": _text(li)})
    return steps


def graph(cfg, meta, doc, kinds, approved):
    site = cfg["site_url"]
    url = site + meta["path"]
    org_id = {"@id": site + "/#organisation"}
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", doc, re.S)
    h1 = _text(h1.group(1)) if h1 else meta["title"]

    page_type = {"about": "AboutPage", "contact": "ContactPage", "collection": "CollectionPage"}.get(
        meta.get("pagetype", ""), "WebPage")
    faqs = faq_entities(doc) if "faq" in kinds else []
    # One type per node. A plain page with visible FAQs is an FAQPage; About,
    # Contact and Collection pages get a separate FAQPage node linked to them.
    faq_inline = bool(faqs) and page_type == "WebPage"
    page = {"@type": "FAQPage" if faq_inline else page_type, "@id": url + "#webpage", "url": url,
            "name": meta["title"], "description": meta["description"], "inLanguage": "en-GB",
            "isPartOf": {"@id": site + "/#website"}, "about": org_id, "publisher": org_id}
    if meta.get("updated"):
        page["dateModified"] = meta["updated"]
    nodes = [organisation(cfg, approved), logo(cfg), website(cfg), page]
    if faq_inline:
        page["mainEntity"] = faqs
    elif faqs:
        nodes.append({"@type": "FAQPage", "@id": url + "#faq", "url": url, "name": "Questions: " + meta["title"],
                      "isPartOf": {"@id": url + "#webpage"}, "inLanguage": "en-GB", "mainEntity": faqs})
    if (bc := breadcrumb(meta, site, url)):
        page["breadcrumb"] = {"@id": bc["@id"]}
        nodes.append(bc)

    if meta.get("service"):
        name, stype = [x.strip() for x in meta["service"].split("|")]
        svc = {"@type": "Service", "@id": url + "#service", "name": name, "serviceType": stype,
               "description": meta["description"], "provider": org_id, "url": url,
               "audience": {"@type": "BusinessAudience", "audienceType": "Care providers"}}
        if approved("coverage"):
            svc["areaServed"] = {"@type": "Country", "name": "United Kingdom"}
        page["about"] = [org_id, {"@id": svc["@id"]}]
        nodes.append(svc)

    if "article" in kinds:
        art = {"@type": "Article", "@id": url + "#article", "headline": h1[:110], "description": meta["description"],
               "author": org_id, "publisher": org_id, "image": {"@id": site + "/#logo"},
               "mainEntityOfPage": {"@id": url + "#webpage"}, "inLanguage": "en-GB",
               "datePublished": meta.get("published", meta.get("updated")),
               "dateModified": meta.get("updated", meta.get("published"))}
        nodes.append(art)

    if "howto" in kinds and (steps := howto_steps(doc)):
        nodes.append({"@type": "HowTo", "@id": url + "#howto", "name": h1, "description": meta["description"],
                      "step": steps, "inLanguage": "en-GB"})

    return {"@context": "https://schema.org", "@graph": nodes}

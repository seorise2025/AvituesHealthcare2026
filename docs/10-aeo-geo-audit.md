# Phase 0: AEO, GEO and SEO audit

Audit date: 1 December 2026. Crawled the built site (`dist/qa`, production rules, current approvals) as raw HTML with no JavaScript. That is how GPTBot, ClaudeBot and PerplexityBot read pages. Re-run any time with `python3 tools/seo_audit.py dist/qa` (data: `docs/seo-audit-data.json`).

## Summary

| Area | Result |
|---|---|
| Pages crawled | 30 (25 indexable, 4 utility pages that are noindex by design, 1 404) |
| Titles | All present, all unique, all 60 characters or fewer |
| Meta descriptions | All present and unique on indexable pages, 112 to 156 characters |
| H1 | Exactly one on every page. No skipped heading levels |
| Broken internal links | 0 |
| Redirect chains | 0 (13 old-URL redirects in `deploy/nginx.conf`, all single hop) |
| Core Web Vitals (lab, Lighthouse 12.2.1, mobile throttling) | LCP 2.0 s, CLS 0, TBT 0 ms on 5 key pages. Performance 99, Accessibility 100 |
| **React app for Lovable** | **Critical: sends an empty `<div id="root"></div>`. No headings, no text, no links without JavaScript.** AI crawlers that do not run JavaScript see nothing |
| Thin pages (under 300 words of main content) | 7: About, Compliance, Contact, Roles, Registered nurse, Mental health, Guides hub |
| Visible "Last updated" date | Missing on 24 of 25 indexable pages (only the privacy notice has one) |
| Direct-answer blocks (40 to 60 words under a question heading) | None |
| Key takeaways / TL;DR blocks | None |
| Weak internal linking | About and Accessibility get no in-content links. Each sector page gets 1. The staff-shortages guide gets 2 links in total |
| Orphans | Only the 3 thank-you pages and the form-problem page (reached after a form, noindex). Expected |
| Click depth | Every indexable page is 1 click from the home page |
| Schema | Organization (`EmploymentAgency`) on 3 pages only. FAQPage and BreadcrumbList elsewhere. No `@graph`, no `@id` linking, no WebSite, Service, Article, AboutPage or ContactPage |
| Favicon | Missing (console 404). Google shows favicons next to every result |
| `llms.txt` | Missing |
| `robots.txt` | Allows everything, but names no AI crawlers explicitly |
| Sitemap `lastmod` | Uses the build date for every page, not the date the page changed |
| Old live site (aviteushealthcare.co.uk) | Every page has the title "Candidates", the menu links return 404 (nginx), and the share language is set to Ukrainian |

## Page inventory

Words = words in `<main>` only. Links in = pages linking from their main content / from anywhere (including header and footer).

| Page | Title (chars) | H1 | Words | Schema | Links out (content) | Links in (content / any) | Intent |
|---|---|---|---|---|---|---|---|
| `/` | Healthcare Staffing Agency for Care Providers | Aviteus (55) | Agency nurses and care staff, wherever you are in the UK | 1164 | EmploymentAgency, FAQPage | 16 | 27 / 30 | Navigational + commercial (brand, 'healthcare staffing agency') |
| `/about-us/` | About Aviteus Healthcare | Staffing Agency in Harrow (52) | About Aviteus Healthcare | 295 | BreadcrumbList, EmploymentAgency | 2 | 0 / 30 | Navigational/trust (who is Aviteus) |
| `/accessibility/` | Accessibility Statement | Aviteus Healthcare (44) | Accessibility statement | 283 | BreadcrumbList | 1 | 0 / 30 | Legal |
| `/candidates/` | Healthcare Agency Work for HCAs & Nurses | Aviteus (50) | Agency work in care, on your terms | 447 | BreadcrumbList, FAQPage | 8 | 3 / 30 | Commercial, worker side ('care agency jobs') |
| `/candidates/register/` | Register With a Healthcare Agency | Aviteus Healthcare (54) | Register with Aviteus | 518 | BreadcrumbList, FAQPage | 4 | 9 / 30 | Transactional, worker side (registration form) |
| `/candidates/timesheet/` | Timesheets for Aviteus Workers | Aviteus Healthcare (51) | Timesheets | 92 | None | 3 | 1 / 30 | Navigational (existing workers) |
| `/compliance/` | Agency Staff Compliance & Vetting | Aviteus Healthcare (54) | Registrations and policies | 187 | BreadcrumbList, FAQPage | 2 | 6 / 30 | Commercial investigation (trust, registrations) |
| `/contact-us/` | Contact Aviteus Healthcare | 020 3488 8172 | Harrow (51) | Contact us | 245 | BreadcrumbList, EmploymentAgency | 4 | 2 / 30 | Navigational/local (phone, address) |
| `/cookie-policy/` | Cookie Notice | Aviteus Healthcare (34) | Cookie notice | 155 | BreadcrumbList | 2 | 1 / 30 | Legal |
| `/enquiry-problem/` | Your form did not send | Aviteus Healthcare (43) | Sorry, your form did not send. | 86 | None | 3 | 0 / 0 | Utility (noindex) |
| `/hire-staff/` | Healthcare Staffing Services | Aviteus Healthcare (49) | Staffing for care providers | 408 | BreadcrumbList, FAQPage | 7 | 7 / 30 | Commercial (compare services, cost factors) |
| `/hire-staff/emergency-cover/` | Urgent & Same-Day Care Staff Cover | Aviteus Healthcare (55) | Short of staff today or tonight | 424 | BreadcrumbList, FAQPage | 5 | 2 / 30 | Transactional, urgent ('emergency care staff today') |
| `/hire-staff/nursing-staff/` | Nursing Agency: RGN, RMN & RNLD Nurses | Aviteus (48) | Agency nurses for care and mental health services | 375 | BreadcrumbList, FAQPage | 4 | 2 / 30 | Commercial ('agency nurses for care homes') |
| `/hire-staff/temporary-staffing/` | Temporary Healthcare Staffing & Block Bookings | Aviteus (56) | Temporary staff, booked before the gap becomes a crisis | 379 | BreadcrumbList, FAQPage | 3 | 3 / 30 | Commercial ('temporary care staff', block booking) |
| `/jobs/` | Healthcare Agency Jobs: HCA, Support & Nurse | Aviteus (54) | The roles we recruit for | 158 | BreadcrumbList | 5 | 5 / 30 | Commercial, worker side (roles) |
| `/jobs/healthcare-assistant/` | Healthcare Assistant Jobs | Agency HCA Work | Aviteus (53) | Agency healthcare assistant work | 351 | BreadcrumbList, FAQPage | 4 | 3 / 30 | Commercial/informational ('agency HCA jobs', 'HCA duties') |
| `/jobs/registered-nurse/` | Agency Nurse Jobs | RGN, RMN & RNLD Shifts | Aviteus (52) | Agency nursing with Aviteus | 243 | BreadcrumbList, FAQPage | 3 | 3 / 30 | Commercial/informational ('agency nurse jobs') |
| `/jobs/support-worker/` | Support Worker Jobs | Agency Work | Aviteus Healthcare (54) | Agency support worker jobs | 316 | BreadcrumbList, FAQPage | 4 | 3 / 30 | Commercial/informational ('agency support worker jobs') |
| `/privacy-policy/` | Privacy Notice | Aviteus Healthcare (35) | Privacy notice | 856 | BreadcrumbList | 2 | 4 / 30 | Legal |
| `/request-staff/` | Request Healthcare Staff | Aviteus Healthcare (45) | Request staff | 369 | BreadcrumbList | 2 | 12 / 30 | Transactional (form) |
| `/resources/` | Guides for Care Managers and Care Workers | Aviteus (51) | Guides | 112 | BreadcrumbList | 4 | 4 / 30 | Informational hub |
| `/resources/agency-registration-documents/` | Documents to Join a Care Agency (2026) | Aviteus (48) | Documents you need to join a care agency. | 615 | BreadcrumbList, FAQPage | 3 | 5 / 5 | Informational ('documents needed for care agency') |
| `/resources/checks-before-booking-agency-staff/` | Checks Before Booking Agency Care Staff | Aviteus (49) | What to check before you book agency staff. | 745 | BreadcrumbList, FAQPage | 4 | 5 / 5 | Informational ('checks before using agency staff') |
| `/resources/plan-for-staff-shortages/` | Planning for Care Staff Shortages | Aviteus Healthcare (54) | How to plan for sudden staff shortages. | 490 | BreadcrumbList, FAQPage | 3 | 2 / 2 | Informational ('care home staff shortage plan') |
| `/sectors/care-homes/` | Care Home Staffing Agency | Nurses & Carers | Aviteus (53) | Agency staff for care and nursing homes | 419 | BreadcrumbList, FAQPage | 4 | 1 / 30 | Commercial ('care home agency staff') |
| `/sectors/mental-health/` | Mental Health Staffing Agency | RMNs & HCAs | Aviteus (53) | Staff for mental health services | 246 | BreadcrumbList, FAQPage | 3 | 1 / 30 | Commercial ('RMN agency', 'mental health HCA agency') |
| `/sectors/supported-living/` | Supported Living Staffing Agency | Aviteus Healthcare (53) | Support workers for supported living services | 341 | BreadcrumbList, FAQPage | 3 | 1 / 30 | Commercial ('supported living support workers agency') |
| `/thank-you/candidate/` | Thanks for registering | Aviteus Healthcare (43) | Thanks. We have your details. | 75 | None | 1 | 0 / 0 | Utility (noindex) |
| `/thank-you/employer/` | Request received | Aviteus Healthcare (37) | We have your request. | 74 | None | 2 | 0 / 0 | Utility (noindex) |
| `/thank-you/message/` | Message sent | Aviteus Healthcare (33) | Message sent. | 32 | None | 1 | 0 / 0 | Utility (noindex) |

## Issues, by priority

| # | Issue | Pages | Fix (phase) |
|---|---|---|---|
| 1 | React app is not server-rendered: AI crawlers see an empty page | All pages of `lovable-app/` | Pre-render every route to static HTML at build time (Task 1) |
| 2 | No direct answers, takeaways or citable passages | All key pages | Question heading and 40 to 60 word answer at the top, key takeaways block (Task 1) |
| 3 | No visible "Last updated" date. Sitemap `lastmod` is the build date | 24 pages | `updated:` field per page, shown under the H1, used in the sitemap (Task 1) |
| 4 | Thin pages | About (295), Compliance (187), Contact (245), Roles (158), Registered nurse (243), Mental health (246), Guides hub (112) | Expand with real, sourced content (Task 1/2) |
| 5 | Schema is fragmented: no `@graph`, no `@id`, Organization on 3 pages | All | One master Organization entity referenced from every page (Task 4) |
| 6 | Weak contextual linking to About, sectors and the staff-shortages guide | 6 pages | Hub and spoke links, related-reading blocks (Task 4) |
| 7 | No `llms.txt`; AI crawlers not named in `robots.txt` | Site | Add both (Task 1) |
| 8 | No favicon | Site | Generate from the logo's heartbeat mark (Task 2) |
| 9 | Logo is a 75 KB PNG with no modern format | Header, footer | WebP version with PNG fallback (Task 2) |
| 10 | No author byline or reviewer on guides | 3 guides | Visible byline now; named author **needs client input** (Task 2) |

Not issues (checked): duplicate titles or descriptions (none), multiple H1s (none), broken links (none), redirect chains (none), CLS (0), mixed content (none), missing alt text (none), `hreflang` (not needed: one language, one country).

## Core Web Vitals

Lab test, Lighthouse 12.2.1, simulated mobile (slow 4G, 4x CPU slowdown), served locally.

| Page | Performance | LCP | CLS | TBT (lab proxy for INP) | FCP |
|---|---|---|---|---|---|
| `/` | 99 | 2.0 s | 0 | 0 ms | 1.4 s |
| `/hire-staff/` | 99 | 2.0 s | 0 | 0 ms | 1.4 s |
| `/request-staff/` | 99 | 2.0 s | 0 | 0 ms | 1.4 s |
| `/resources/checks-before-booking-agency-staff/` | 99 | 2.0 s | 0 | 0 ms | 1.4 s |
| `/jobs/healthcare-assistant/` | 99 | 2.0 s | 0 | 0 ms | 1.4 s |

INP can only be measured with real visitors. TBT of 0 ms means there is no long JavaScript task to delay a response. Field data (CrUX) does not exist yet because the new site is not live. **Needs client input:** Search Console access after launch.

## Content gaps against competitors

| Gap | Who covers it | Why it matters for AI answers | Plan |
|---|---|---|---|
| Comparison: agency vs bank vs permanent staff | Pure (`/guides/locum-work`), Athona | "vs" questions are a top AI Overview format | New guide (Task 1) |
| Cost of agency staff for care homes, and what drives it | Independent finance writers; no agency explains it well | Pricing questions are high intent | New guide with sourced cost drivers. Aviteus's own rates **need client input** |
| RGN vs RMN vs RNLD: which nurse do you need | Partly on our nurses page | Definition and comparison queries | New guide with a comparison table (Task 1) |
| How to become an agency healthcare assistant | Newcross (5-part career guide) | High-volume how-to query on the worker side | New step-by-step guide (Task 1) |
| Healthcare assistant vs support worker | Newcross career guides | "vs" query from workers | Covered in the new HCA guide plus an FAQ |
| Pay rates by role | Pure (rate tables, dated) | Workers ask AI what agencies pay | **Needs client input:** real current pay ranges |
| Region and location pages | Pure (12 regions per specialism) | Local queries | **Needs client input:** where Aviteus has workers and clients. No thin doorway pages until then |
| Reviews page with Google rating | Pure (4.7 from 107 reviews) | Trust signal AI tools quote | **Needs client input:** a Google Business Profile and real reviews |
| Refer-a-friend page with the amount | Pure (£250) | Worker queries | **Needs client input:** scheme amount and rules |
| Named authors and reviewers | Newcross (named staff) | E-E-A-T | **Needs client input:** names, roles, credentials |


## After the changes (re-crawled 1 December 2026)

| Measure | Before | After |
|---|---|---|
| Pages | 30 | 34 (4 new guides) |
| React app content without JavaScript | Empty `<div id="root">` | **Every route pre-rendered**: H1, full text, schema and answer block in the raw HTML (checked by a new test) |
| Direct answer (40 to 60 words) + key takeaways | 0 pages | 25 pages |
| Visible FAQ answers of 40 to 60 words | Mixed lengths, 2 to 5 per page | 99 answers, 5 per key page (4 on new guides) |
| Visible "Last updated" date | 1 page | Every indexable page, and the sitemap `lastmod` uses the same date |
| Thin pages under 300 words | 7 | 0 among content pages (only the cookie notice, the accessibility statement and the noindex timesheet page) |
| Schema | Fragmented, 3 pages with Organization | One `@graph` per page, linked by `@id`, strictly validated (34 of 34 pass) |
| `llms.txt` | Missing | `/llms.txt`, generated from the page list |
| AI crawlers in `robots.txt` | Not named | GPTBot, OAI-SearchBot, ChatGPT-User, PerplexityBot, Perplexity-User, Google-Extended, ClaudeBot, Claude-SearchBot, Claude-User, Bingbot, Applebot and Applebot-Extended allowed by name |
| Favicon | Missing (console error) | ICO, SVG and Apple touch icon. Best Practices 96 to 100 |
| Logo | 75 KB PNG | 30 KB WebP with PNG fallback. Lazy-loaded in the footer |
| Lighthouse (mobile) | Performance 99, LCP 2.0 s, CLS 0 | Performance 99, LCP 2.0 to 2.2 s, CLS 0, Accessibility 100, Best Practices 100 |
| Remaining crawl flags | | 4 noindex post-form pages that are not linked (by design), 1 robots-blocked timesheet page without a date (by design) |


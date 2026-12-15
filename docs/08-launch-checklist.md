# Launch checklist

**Status on 25 November 2026: NOT READY TO PUBLISH.** The build is complete and tested. Three blockers and several approvals are open. The production build refuses to run until the blockers are approved, so it cannot be published by accident.

Run the tests yourself:

```bash
python3 -m unittest discover -s tests -v
```

```bash
python3 tests/run_e2e.py
```

Latest results: **15/15 handler tests passed. 62/62 browser checks passed.** Full output: [`test-results.json`](test-results.json).

## 1. Passed (tested in this session)

| Area | What was tested | Result |
|---|---|---|
| Employer path, desktop | Care homes page → header "Request Staff" → empty submit → bad email/postcode → valid submit → thank-you with reference | Pass |
| Employer path, mobile (iPhone 13) | Same, using the sticky bottom action bar | Pass |
| Delivery to destination | Lead emailed to the bookings inbox (URGENT subject, Reply-To = visitor). CRM webhook received JSON with Bearer token | Pass (test SMTP server and test webhook) |
| Visitor confirmation | Visitor receives a confirmation email with reference, phone and privacy link. No copy of their notes | Pass (test SMTP server) |
| Candidate and contact forms | Each reaches its own inbox, and the candidate gets a confirmation with the no-fee warning | Pass |
| Invalid inputs | Missing fields, bad email, postcode and phone, unknown options, text too long. Shown in the browser and enforced on the server | Pass |
| Submission failures | Network down and HTTP 503: fallback message with phone and email, button usable again | Pass |
| Email or CRM down | Lead kept, status pending/partial, no confirmation until the business has it, retry delivers without duplicates | Pass |
| Storage down | Visitor told it failed (JSON 503 or redirect to `/enquiry-problem/`) | Pass |
| Spam and abuse | Honeypot, too-fast submissions, wrong origin, wrong content type, oversize body, 5-per-IP rate limit, email header injection | Pass |
| No JavaScript | Form posts and redirects to the thank-you or problem page | Pass |
| Keyboard | Skip link, menus open with Enter and close with Escape, focus into the dropdown, mobile menu focus trap and return. Focused form fields scroll clear of the sticky header (WCAG 2.2 focus not obscured) | Pass |
| Accessibility | axe-core WCAG 2.0/2.1/2.2 A and AA on all 30 crawled pages: **0 violations**. One H1 per page. No sideways scroll | Pass |
| Contrast | All text pairs at AA or better (`02-design-system.md`) | Pass |
| Links | 36 internal links and assets: 0 broken (excluding files carried over from the live server, below) | Pass |
| Privacy by default | 0 cookies, 0 browser storage, 0 third-party requests | Pass |
| Consent (if analytics is enabled) | Banner shown; nothing loads before a choice; Reject loads nothing and is remembered; Accept loads GA | Pass |
| Performance | Throttled mobile (4x CPU, 1.6 Mbps): LCP under 0.8 s, CLS 0, 109 to 118 KB per page | Pass |
| Claims gate | Production with only `h24` and `coverage` approved: 33 claims removed, 2 pages skipped, no placeholders, no broken links. All-approved build also valid | Pass |
| Staging kept out of search | Preview and QA builds: every page `noindex,nofollow`, robots.txt `Disallow: /` | Pass |
| Banned words and em dashes | Scan of all copy and docs | Pass |

## 2. Not tested (cannot be tested from here)

| Item | Why | Who / how |
|---|---|---|
| Real email delivery (SMTP provider, SPF, DKIM, DMARC, spam folders) | Tested only with a local test SMTP server | Developer: send real tests, check headers and junk folders |
| Real CRM | No CRM details supplied. Tested only with a test webhook | Developer: point `CRM_WEBHOOK_URL` at the CRM and map the JSON fields |
| Cloudflare Turnstile | Optional. Needs keys and network access | Only if spam becomes a problem |
| nginx config on the real server | No SSH access. The switch was rehearsed on a copy of a server like yours (Ubuntu 24.04, nginx 1.24, old site plus a `register.` subdomain): install, switch-live, smoke test, switch-back and a second switch all worked, and the safety stops (mixed config file, broken config) put the old site back by themselves | Developer: `deploy.sh inspect` first, then `docs/15` |
| The real logo, favicon and `/files/` PDFs | Could not download them in this environment. Pages fall back to a text logo | Copy `/images/`, `/files/` and `favicon.ico` from the live server |
| Real phones and screen readers | Emulated only | Test on one iPhone and one Android phone, and with VoiceOver or NVDA |
| Testing with disabled users | Not done | Recommended |
| Lighthouse score | Not run. Equivalent measurements were taken instead | Optional |
| Google Search Console | No access | Verify the domain, submit `sitemap.xml` |
| Nurseplus competitor review | SSL error on their site | Re-check before launch |

## 3. Blocks publication

| # | Blocker | Owner | How to clear it |
|---|---|---|---|
| B1 | Privacy notice: processors, retention, transfers, log retention, approval date (`privacy-review`) | Director / adviser | Fill the `[TBC]` items in `src/pages/privacy-policy.html`, then approve |
| B2 | VAT status (`vat-status`) | Director | Add the number to `src/config.json` if registered, then approve |
| B3 | Live form delivery tested on the server (`lead-routing`) | Developer | `sudo setup.sh test-forms YOUR-EMAIL` on the server (`docs/15`, step 4), then the director confirms the inboxes |
| B4 | **Nurse agency registration in Scotland (Care Inspectorate) and Northern Ireland (RQIA)** (sections 4.1 and 4.3a of the compliance checklist) | Director | UK-wide coverage is now claimed for care staff. If nurses are supplied in either nation, registration must be confirmed. The site hides any claim to supply nurses there until then |
| B6 | Upload the renewed Cyber Essentials certificate as `/files/cyber-essentials-certificate.pdf` | Director / developer | The new compliance page links to it. `switch-live` and the smoke test both flag it until it is there |
| B5 | Fix the live site's 404s now (`try_files` one-liner, `docs/15-aws-ec2-launch.md` step 0) | Developer | Not a blocker for the new site, but the current site is losing enquiries today |

## 4. Approvals that add content back (optional for launch)

The site can launch without these. Each approval adds the matching content back. Full list: [`04-claims-register.md`](04-claims-register.md).

Highest value first:
1. ~~`h24`~~ **approved** 25 November 2026 (director confirmation). ~~`coverage`~~ **approved** (UK-wide, director confirmation)
2. ~~`frameworks`, `cyber`, `clients`, `t-*`, `pay-weekly`, `uniform`, `training-free`, `referral`, `dbs-help`~~ **approved** 25 November 2026 (director confirmation). Keep the award letters, the renewed Cyber Essentials certificate and the written consents on file.
3. `vetting`: restores the vetting table and check lists (8 places). The single biggest trust gap for care home buyers. See [`16-director-sign-off.md`](16-director-sign-off.md), Part B
4. `nhs-supply`: the NHS and hospitals page. Being on a framework is not the same as supplying the NHS today, so this needs its own confirmation.
5. ~~`perm-process`~~, ~~`sponsor`~~: **not offered** (director, 25 November 2026). Keep off the site.

## 5. Go-live steps (existing AWS EC2 server)

The full, tested procedure is in [`15-aws-ec2-launch.md`](15-aws-ec2-launch.md). Sign-off items are in [`16-director-sign-off.md`](16-director-sign-off.md). No DNS change and no new certificate are needed. In short:

1. Today: the `try_files` fix on the old site (B5)
2. `deploy/ec2/deploy.sh inspect`: read-only report of what the server runs
3. `deploy/ec2/deploy.sh bootstrap`: installs alongside the old site, nothing visible changes
4. Fill in `/etc/aviteus/lead-handler.env`, `setup.sh handler`, then `setup.sh test-forms`: this clears B3
5. Once B1 and B2 are approved: `deploy/ec2/deploy.sh live` uploads the new site (still not visible)
6. Upload the renewed Cyber Essentials certificate (B6)
7. `setup.sh switch-live`, then `deploy/ec2/smoke-test.sh live` (all checks must pass). `setup.sh switch-back` undoes it in seconds
8. Search Console and Bing Webmaster Tools: submit the sitemap, inspect the key pages
9. Watch `journalctl -u aviteus-leads` and the inbox for the first week

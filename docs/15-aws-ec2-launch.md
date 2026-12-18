# Launching on your existing AWS EC2 server

**Status on 15 December 2026: ready to install, not yet live.** The scripts were rehearsed on a copy of a server like yours (Ubuntu 24.04, nginx 1.24, an old site plus other subdomains). Three things stand between this and a live site:

1. **Someone with SSH access to the server runs the steps below.** This work was done without access to your AWS account, on purpose.
2. **Three launch blockers are still open** (`docs/16-director-sign-off.md`). The live build refuses to run until they are approved.
3. **The renewed Cyber Essentials certificate is not on the server.** The new compliance page links to it.

## What we know about your server (checked from outside, 15 December 2026)

| Finding | Meaning |
|---|---|
| `nginx/1.24.0 (Ubuntu)` answers for the main site, `register.` and `app.` | One server runs all three. The scripts below never touch `register.` or `app.` |
| The main site is the old Next.js export | It is a folder of files, so switching is a config change, not a migration |
| Let's Encrypt certificate for `aviteushealthcare.co.uk` and `www`, valid to 3 February 2027 | We reuse it. No DNS change and no new certificate are needed |
| `/about-us` and the other menu links return 404 | Enquiries are being lost today. See step 0 |
| `https://www` redirects to `http://` (not https) | Fixed by the new config |
| No `robots.txt` and no `sitemap.xml` | Fixed by the new build |
| `register.` (candidate login) and `app.` (CRM login) are in Google | See "The subdomains" below |

## What runs where after the switch

```
Visitor ──HTTPS──► your EC2 server (same IP, same certificate)
                    ├─ nginx
                    │    ├─ aviteushealthcare.co.uk   → new static site (/var/www/aviteus/current)
                    │    ├─ register.…, app.…          → unchanged, your existing configs
                    │    └─ staging.…                  → optional, password and noindex
                    └─ lead handler (Python, port 8081, local only)
                         ├─ stores each enquiry in SQLite on the server
                         └─ emails it out on port 587 (Amazon SES or Microsoft 365)
```

**Which version of the site.** EC2 serves the static build (`build.py`). The React app in `lovable-app/` stays as the copy for Lovable later. Do not host both: two copies of the same pages compete in Google.

## The files

| File | Job |
|---|---|
| `deploy/ec2/deploy.sh` | Run on your computer. Builds the site and uploads it. Also `inspect`, first-time set-up and rollback |
| `deploy/ec2/setup.sh` | Runs on the server. `inspect`, `install`, `handler`, `test-forms`, `switch-live`, `switch-back` |
| `deploy/ec2/nginx_inventory.py` | Reads `nginx -T` and lists every site the server runs. Used by `inspect` and `switch-live` |
| `deploy/ec2/test_forms.py` | Sends one labelled test through each form on the server and reports delivery |
| `deploy/ec2/release.sh` | Unpacks a release, checks it, switches over in one step, keeps the last 5 for rollback |
| `deploy/ec2/smoke-test.sh` | About 56 checks on the live site: redirects, status codes, every linked PDF, headers, search signals |
| `deploy/nginx/` | nginx config. Only files named `aviteus-*.conf` are ours |
| `deploy/aviteus-leads*.service`, `.timer` | Keep the form handler running; retry unsent emails and delete expired enquiries every 10 minutes |
| `server/lead-handler.env.example` | Template for the form handler's settings. The real file lives only on the server |

## Safety rules built into the scripts

- `install` changes nothing visitors can see. It adds files next to your existing config.
- `switch-live` turns off only the config files that serve `aviteushealthcare.co.uk` and `www`. It stops if one of those files also serves another site (for example `register.`), or if the file is `nginx.conf` itself.
- Every file it turns off is moved, not deleted, to `/etc/aviteus/nginx-backup/<date-time>/`, with a list of where it came from.
- If `nginx -t` fails, or the new home page does not answer 200, it puts the old site back by itself.
- `switch-back` restores the old site exactly as it was, in seconds.
- Ubuntu's sample site is removed only if it is untouched. A catch-all for unknown hostnames is added only if no other site already claims to be the default.

## Step 0. Fix the current site today (5 minutes)

The live site's menu links return 404 right now. On the server, open the old site's nginx config (`sudo nginx -T | grep -n aviteushealthcare` shows the file). Inside its `location /` block, make the `try_files` line read:

```nginx
try_files $uri $uri.html $uri/ =404;
```

Then:

```bash
sudo nginx -t && sudo systemctl reload nginx
```

This stops enquiries being lost while the rest is prepared.

## Step 1. Look before changing anything

From the repository folder on your computer (macOS, Linux, or Windows with WSL). `SERVER` is the server's IP address or hostname:

```bash
SSH_OPTS="-i ~/.ssh/YOUR-KEY.pem" deploy/ec2/deploy.sh inspect ubuntu@SERVER
```

This copies the scripts to `/opt/aviteus` and prints a read-only report: every site nginx serves, which file serves the main site, the old site's folder, certificates, ports in use and free disk. Send the report to the developer if anything says `MIXED`, `LOCKED` or that port 8081 is in use.

**If it says MIXED:** the old site and another site share one config file. Move the other site's `server { }` blocks into their own file in `sites-available`, enable it, run `sudo nginx -t`, then run `inspect` again.

## Step 2. Install

```bash
SSH_OPTS="-i ~/.ssh/YOUR-KEY.pem" deploy/ec2/deploy.sh bootstrap ubuntu@SERVER
```

Installs packages (nginx, certbot, python3, sqlite3), creates folders, adds the shared nginx snippets, sets 30-day log retention and daily security updates. The old site stays live.

## Step 3. Email for the forms

Every form submission is stored first, then emailed. AWS blocks outgoing port 25, so the handler uses port 587. Choose one:

- **Amazon SES in London.** Verify the domain in SES, add the three DKIM records it gives you, and request production access (new accounts can only send to verified addresses). Create SMTP credentials. Host: `email-smtp.eu-west-2.amazonaws.com`.
- **Microsoft 365 or Google Workspace,** if Aviteus already uses one. Use a licensed mailbox and `smtp.office365.com` or `smtp.gmail.com`.

Whichever you choose, check the domain has **SPF, DKIM and DMARC** records. Without them, enquiry emails land in junk.

On the server:

```bash
sudo nano /etc/aviteus/lead-handler.env
```

Fill in the SMTP details. The inboxes are already set: every form goes to **vikas@aviteushealthcare.co.uk** (director's instruction, 18 December 2026). To add a second inbox later, add it after a comma on the same line. Put any comment on its own line: systemd reads a comment after a value as part of the value.

```bash
sudo /opt/aviteus/deploy/ec2/setup.sh handler
```

`handler` refuses to start while example values are in the file, or if another program holds port 8081.

## Step 4. Test the forms on the real server (clears blocker B3)

```bash
sudo /opt/aviteus/deploy/ec2/setup.sh test-forms YOUR-NAME@aviteushealthcare.co.uk
```

It sends one test through each form (staff request, registration, contact), each labelled "WEBSITE TEST, please ignore", then reports whether the business email and the visitor confirmation went out. Then check each inbox, including junk. When all three arrived, set `lead-routing` to approved in `src/claims.json`, with the date and the inboxes as evidence.

## Step 5. Upload the new site (not yet visible)

Once the director has approved B1, B2 and B3 (`docs/16-director-sign-off.md`):

```bash
SSH_OPTS="-i ~/.ssh/YOUR-KEY.pem" deploy/ec2/deploy.sh live ubuntu@SERVER
```

This runs the tests, builds the production site, validates every schema graph and uploads it. Visitors still see the old site. `release.sh` refuses any live build that is noindex, blocks crawlers, carries the preview banner, or has a sitemap on the wrong domain.

## Step 6. Upload the renewed Cyber Essentials certificate

The old certificate (certified 4 March 2025) expired on 4 March 2026. Google still lists two copies of it. After the switch, both old addresses redirect to the compliance page. The new pages link to `/files/cyber-essentials-certificate.pdf`, so upload the renewed certificate under that exact name:

```bash
scp -i ~/.ssh/YOUR-KEY.pem cyber-essentials-certificate.pdf ubuntu@SERVER:/tmp/
```

```bash
sudo install -m 644 /tmp/cyber-essentials-certificate.pdf /var/www/aviteus/shared/files/
```

## Step 7. Switch (about 2 minutes)

On the server:

```bash
sudo /opt/aviteus/deploy/ec2/setup.sh switch-live
```

It copies the old site's PDFs into the new site, warns about any linked PDF that is missing, turns the old config off with a backup, enables the new one, tests it and checks the home page. Then, on your computer:

```bash
deploy/ec2/smoke-test.sh live
```

All checks must pass.

**Undo.** If anything looks wrong:

```bash
sudo /opt/aviteus/deploy/ec2/setup.sh switch-back
```

To go back one release of the new site instead:

```bash
deploy/ec2/deploy.sh rollback-live ubuntu@SERVER
```

**Certificate renewal.** Certbot set your certificate up with its nginx plugin. `switch-live` moves renewal to the webroot method, so renewals no longer edit nginx files. If it reports it could not, check port 80 is open in the security group and run `sudo certbot renew --dry-run`.

**Optional staging copy.** To preview changes before they go live, add a `staging` DNS record for the server, then run `setup.sh staging-password`, `CERT_EMAIL=... setup.sh cert-staging` and `deploy.sh staging`. It is password protected and noindex. Not needed for launch.

## The subdomains (decide, then act)

`register.aviteushealthcare.co.uk` (candidate login) and `app.aviteushealthcare.co.uk` (CRM login) are in Google's index. A CRM login page has no business in search results. Decide for each:

- **Keep out of Google** (recommended for `app.`): add this line inside that subdomain's `server { }` block, then `sudo nginx -t && sudo systemctl reload nginx`:

  ```nginx
  add_header X-Robots-Tag "noindex, nofollow" always;
  ```

  If that block already has `add_header` lines, add it next to them. If it has none, this one line is enough.

- **Keep in Google** (possible for `register.`, if workers sign up there): then the new site's registration form and the portal compete. Tell the developer which one is the real sign-up route, and the other will link to it.

## Step 8. The first week after launch

| Do this | Why |
|---|---|
| Google Search Console: add a **Domain** property (DNS TXT check), submit `https://aviteushealthcare.co.uk/sitemap.xml`, and request indexing for the home, hire-staff, nursing, care-homes and jobs pages | Google learns the new pages and the old-URL redirects faster |
| Bing Webmaster Tools: import from Search Console | Bing's index feeds Microsoft Copilot and is one of the sources ChatGPT search uses |
| Check that `switch-live` and later deploys show `IndexNow: HTTP 200` or `202` | Each live deploy tells Bing and Yandex which pages changed. The key file is created on the server automatically |
| Rich Results Test on 5 URLs: home, nursing, care homes, one guide, contact | Confirms Google reads the schema from the live server |
| PageSpeed Insights on the home page, mobile | Lab score here was Performance 99, Accessibility 100. Confirm on the real server |
| Google Business Profile: website set to `https://aviteushealthcare.co.uk/` | Same address everywhere (NAP) |
| If you did not use staging, remove the staging address from `ALLOWED_ORIGINS` in the env file, then `sudo systemctl restart aviteus-leads` | Only the live site should be able to send enquiries |
| After a week with no problems: `sudo rm -r /etc/aviteus/nginx-backup/*.restored` | Old backups that were already used |
| Search Console, Pages report: look for 404s from old URLs | Any old URL with links pointing at it gets a redirect added to `deploy/nginx/snippets/aviteus-site.conf` |

## Step 9. Backups and monitoring

- **Backups.** Check whether the server's volume already has snapshots. If not: Data Lifecycle Manager, one policy for the volume, daily snapshot, keep 7. Restore one test snapshot once, so you know it works. The privacy notice now says backups are kept for 7 days, so keep the two the same.
- **Server health.** CloudWatch alarm on `StatusCheckFailed_System` with the **Recover** action. AWS then moves the server to new hardware by itself if the hardware fails.
- **Site up.** A Route 53 health check on `https://aviteushealthcare.co.uk/api/health`, with an email alert. That one URL proves nginx and the form handler are both running.
- **Updates.** Security updates install automatically every day. Once a month, run `sudo apt full-upgrade` and reboot at a quiet time.

## Changing the site later

1. Edit the page in `src/pages/`.
2. Run `deploy/ec2/deploy.sh live ...` (or `staging` first, if you set it up).
3. Run `deploy/ec2/smoke-test.sh live`.

CSS and JavaScript URLs now carry a content hash (`styles.css?v=560e754fe2`). So the server can let browsers cache them for a year, and visitors still get the new file the moment it changes.

## UK search, AI answers and trust: what the server now guarantees

Each line is checked by `smoke-test.sh` or by the build. "Verified" means it was tested against nginx 1.24 on Ubuntu 24.04 in this session.

| Requirement | How it is met | Status |
|---|---|---|
| One canonical address | `http`, `www` and `http://www` all reach `https://aviteushealthcare.co.uk` in **one** redirect | Verified |
| No duplicate copy of the site | Requests to the bare IP or the `amazonaws.com` name get no site, unless another site on the server already claims to be the default (`inspect` shows this) | Verified |
| Expired certificate not served | Both old Cyber Essentials PDF addresses redirect to the compliance page | Verified |
| Every linked PDF opens | `smoke-test.sh` follows every `/files/` link on every page in the sitemap | Verified |
| One URL per page | `/about-us` → `/about-us/`, `/index.html` → `/`, query strings kept | Verified |
| Old URLs keep their value | 12 old addresses redirect once to the new page | Verified |
| Real 404s, no soft 404s | Missing pages return status 404 with the branded page. Empty folders return 404, not 403 | Verified |
| Pages readable without JavaScript | Every page is complete HTML, with the JSON-LD graph in the page source | Verified |
| Nothing hidden that misleads | The "STAGING PREVIEW, not for publication" banner was in every build, hidden with CSS. Crawlers and AI tools read hidden text, so it is now removed from all builds except the client preview | **Fixed this session** |
| Staging never indexed | Password, `X-Robots-Tag: noindex`, noindex meta and `Disallow: /` | Verified |
| Wrong build can't go live | `release.sh` refuses noindex, blocked or preview builds for the live slot | Verified |
| HTTPS and security headers | TLS 1.2 and 1.3 only, HSTS, CSP, nosniff, Referrer-Policy and Permissions-Policy, on every file type | Verified |
| Speed | HTTP/2, gzip, CSS and JS cached for a year (content-hashed), HTML revalidated on every visit, London region | Verified (London latency after launch) |
| AI crawlers welcome | `robots.txt` names GPTBot, OAI-SearchBot, ChatGPT-User, PerplexityBot, Google-Extended, ClaudeBot and Bingbot. `llms.txt` is served as UTF-8 text | Verified |
| Fresh content signalled | Sitemap `lastmod` matches each page's visible "Last updated" date. IndexNow ping on every live deploy | Built. IndexNow can only be confirmed live |
| UK language and locale | `lang="en-GB"`, `og:locale en_GB`, UK spelling, +44 numbers and a GB address in the schema | Verified |
| UK company disclosures (Companies Act 2006) | Registered name, number, place of registration and registered office in every footer. ICO number shown | Verified. VAT line waits on B2 |
| UK GDPR and PECR | No cookies or tracking before consent. Enquiries stored on encrypted UK disk. Server logs deleted after 30 days. No personal data in the handler's logs | Built. Privacy notice now names AWS London and the 30-day logs. Still needs director sign-off (B1) |

**Left out on purpose:**

- **CloudFront CDN.** Visitors are in the UK and the server is in London, so a CDN adds cost and a second place to configure with little gain. Add it later if traffic grows.
- **hreflang tags.** One language and one country. Google only needs these when there are alternate versions of a page.
- **"geo" meta tags.** Google ignores them. Location comes from the address in the schema, the Business Profile and the page copy.

## Keyword check (Ubersuggest, UK, 15 December 2026)

| Keyword | UK searches a month | Difficulty (0 to 100) | Page | Action |
|---|---|---|---|---|
| healthcare staffing agency | 880 | 24 | Home | Already the home title |
| nursing agency london uk | 390 | 23 | Agency nurses | **Added this session** |
| nursing agency london | 320 | 22 | Agency nurses | **Added this session**: title, description and opening paragraph now name London and the Harrow office |
| healthcare recruitment agency london | 210 | 34 | Home, About | Already covered by "Harrow, London" copy |
| care staffing agency | 140 | 25 | Home | Already covered |
| "Harrow" agency searches | Too few to measure | n/a | About, Contact | Titles already name Harrow. Local searches are won by the Business Profile, not page titles |
| support worker jobs london | 2,400 | 19 | Support worker jobs | **Added this session**: title, H1, description and opening paragraph |
| healthcare assistant jobs london | 880 | 16 | HCA jobs | **Added this session** |
| mental health support worker jobs london | 590 | 21 | Support worker jobs | **Added this session**: description and a new question in the FAQ |
| healthcare assistant jobs london nhs | 320 | 30 | HCA jobs | Hospitals are named. Not targeted harder: people looking for NHS posts mostly apply through the NHS Jobs site |
| care assistant jobs harrow | 110 | 15 | Candidates, jobs hub | **Added this session**: "office in Harrow" line |
| agency nurse jobs london | 110 | 13 | Nurse jobs | **Added this session** |

**Worker searches are the bigger prize.** The six worker searches above add up to about 4,400 a month, more than twice the five client searches (about 1,900), and they are easier to rank for. But Google shows its jobs box above normal results for these, filled from real job adverts. The role pages can rank under it. To get into the box itself, post real vacancies on Indeed (Aviteus already has an Indeed company page): Indeed feeds Google's jobs box. Job-advert schema was not added to the role pages, because Google only allows it on a page for one real, open vacancy with a closing date. Fake or stale job adverts get a manual penalty.

The nursing page did not mention London anywhere. London nursing searches are the largest low-difficulty local group, and the office is in north west London. The new title is `Nursing Agency in London | RGN, RMN & RNLD | Aviteus` (52 characters). Nurse coverage claims still stop at England until Scotland and Northern Ireland registration is confirmed (blocker B4 in the compliance checklist).

## Costs

The server already exists, so the only new costs are snapshots (if not already set up) and SES (if chosen). Check them in the AWS Pricing Calculator for eu-west-2. No figures are given here because AWS prices change and depend on the account's plan.

# Launching on AWS EC2

**Status on 15 December 2026: ready to install, not yet live.** Everything the server needs is in this repository and has been tested on Ubuntu 24.04 with nginx 1.24, the same versions EC2 will run. Two things stand between this and a live site:

1. **Someone with the AWS account has to run the steps below.** This work was done without access to your AWS account or your domain's DNS, on purpose.
2. **Three launch blockers are still open** (`docs/08-launch-checklist.md`, section 3). The live build refuses to run until they are approved. One of them, testing the forms on the real server, can only be cleared on EC2. That is why there is a staging step.

## What runs where

```
Visitor ──HTTPS──► EC2 in London (eu-west-2), Ubuntu 24.04
                    ├─ nginx: serves the static HTML pages, redirects, security headers
                    │    ├─ aviteushealthcare.co.uk          (live, indexed)
                    │    └─ staging.aviteushealthcare.co.uk  (password, noindex)
                    └─ lead handler (Python, port 8081, local only)
                         ├─ stores each enquiry in SQLite on the server
                         └─ emails it out on port 587 (Amazon SES or Microsoft 365)
```

**Why this shape.** The site is plain HTML, so one small server is enough. There is no database server, no Node.js and no WordPress to patch. Hosting in London keeps visitors' enquiries in the UK and gives UK visitors the shortest round trip.

**Which version of the site.** EC2 serves the static build (`build.py`). The React app in `lovable-app/` stays as the copy for Lovable later. Do not host both: two copies of the same pages compete in Google.

## The files

| File | Job |
|---|---|
| `deploy/ec2/deploy.sh` | Run on your computer. Builds the site, uploads it, switches it live. Also does first-time set-up and rollback |
| `deploy/ec2/setup.sh` | Runs on the server. Installs nginx, certificates, the form handler, log retention and security updates |
| `deploy/ec2/release.sh` | Runs on the server. Unpacks a release, checks it, switches over in one step, keeps the last 5 for rollback |
| `deploy/ec2/smoke-test.sh` | 51 checks on the live site, 47 on staging: redirects, status codes, headers, search signals |
| `deploy/nginx/` | nginx config, split so live and staging share the same rules |
| `deploy/aviteus-leads*.service`, `.timer` | Keep the form handler running; retry unsent emails and delete expired enquiries every 10 minutes |
| `server/lead-handler.env.example` | Template for the form handler's settings. The real file lives only on the server |

## Step 0. Fix the current site today (5 minutes)

The live site's menu links return 404 right now. On the current server, inside the `location /` block of its nginx config, add:

```nginx
try_files $uri $uri.html $uri/ =404;
```

Then run `sudo nginx -t` and `sudo systemctl reload nginx`. This stops enquiries being lost while the new server is set up.

## Step 1. AWS account basics

- Turn on MFA for the root user. Do the rest of the work as a named user (IAM Identity Center or an IAM user), not as root.
- Set a billing alarm (Billing, Budgets) so a mistake cannot run up a bill.
- Pick the **Europe (London) eu-west-2** region in the top right corner. Every step below assumes London.

## Step 2. Create the server

In EC2, **Launch instance**:

| Setting | Value | Why |
|---|---|---|
| Name | `aviteus-web` | |
| Image | Ubuntu Server 24.04 LTS, 64-bit (Arm) | Supported until 2029. Tested here |
| Instance type | `t4g.small` (2 GB memory) | More than enough for a site this size. `t4g.micro` also works |
| Key pair | Create one, keep the `.pem` file safe | Needed for SSH |
| Storage | 20 GB, gp3, **encrypted** | Enquiries are personal data |
| Security group: inbound | HTTP 80 and HTTPS 443 from anywhere (IPv4 and IPv6). SSH 22 from **your office IP only** | Never open SSH to the world |
| Advanced: Metadata version | **V2 only (token required)** | Blocks a common server attack |
| Advanced: Termination protection | On | Stops an accidental delete |

Then **Elastic IPs**, allocate one, and associate it with `aviteus-web`. The server's address must not change, because DNS points at it.

## Step 3. DNS (part one)

Wherever the domain's DNS is managed:

1. **A day before go-live,** lower the TTL on the `aviteushealthcare.co.uk` and `www` records to 300 seconds. That makes the switch take minutes, not hours.
2. **Now,** add `staging.aviteushealthcare.co.uk` as an A record pointing at the Elastic IP. Leave the main records pointing at the old server for now.

## Step 4. First-time server set-up

From the repository folder on your computer (macOS, Linux, or Windows with WSL):

```bash
SSH_OPTS="-i ~/.ssh/aviteus-ec2.pem" deploy/ec2/deploy.sh bootstrap ubuntu@ELASTIC_IP
```

Then connect to the server:

```bash
ssh -i ~/.ssh/aviteus-ec2.pem ubuntu@ELASTIC_IP
```

On the server:

```bash
sudo /opt/aviteus/deploy/ec2/setup.sh staging-password
```

```bash
sudo CERT_EMAIL=it@aviteushealthcare.co.uk /opt/aviteus/deploy/ec2/setup.sh cert staging
```

`setup.sh` checks that DNS points at this server before asking Let's Encrypt for a certificate, so a mistake fails safely.

## Step 5. Email for the forms

Every form submission is stored first, then emailed. AWS blocks outgoing port 25 by default, so the handler uses port 587. Choose one:

- **Amazon SES in London.** Verify the domain in SES, add the three DKIM records it gives you, and request production access (new accounts can only send to verified addresses). Create SMTP credentials. Host: `email-smtp.eu-west-2.amazonaws.com`.
- **Microsoft 365 or Google Workspace,** if Aviteus already uses one. Use a licensed mailbox and `smtp.office365.com` or `smtp.gmail.com`.

Whichever you choose, check the domain has **SPF, DKIM and DMARC** records. Without them, enquiry emails land in junk.

Then on the server:

```bash
sudo nano /etc/aviteus/lead-handler.env
```

Fill in the inboxes, the SMTP details and the retention period. The file is readable by root only and is never committed.

```bash
sudo /opt/aviteus/deploy/ec2/setup.sh handler
```

`setup.sh handler` refuses to start while example values are still in the file.

## Step 6. Files from the old server

Four PDFs linked from the new pages live only on the old server: the Modern Slavery statement, the Carbon Reduction Plan, the timesheet and the Cyber Essentials certificate. Copy the old `/files/` folder to `/var/www/aviteus/shared/files/` on EC2. It sits outside the release folders, so deploys and rollbacks never touch it.

## Step 7. Staging, and clearing the form blocker

```bash
SSH_OPTS="-i ~/.ssh/aviteus-ec2.pem" deploy/ec2/deploy.sh staging ubuntu@ELASTIC_IP
```

```bash
deploy/ec2/smoke-test.sh staging USERNAME:PASSWORD
```

Then open `https://staging.aviteushealthcare.co.uk`, and send one real test through each of the three forms: request staff, register, contact. Check that:

- each one reaches the right inbox, and not the junk folder;
- the visitor gets the confirmation email;
- the CRM gets it, if one is connected.

When all three arrive, set `lead-routing` to approved in `src/claims.json`, with the date and the inboxes as evidence. That clears blocker B3.

## Step 8. Build the live site

Once the director has approved `privacy-review` (B1) and `vat-status` (B2):

```bash
SSH_OPTS="-i ~/.ssh/aviteus-ec2.pem" deploy/ec2/deploy.sh live ubuntu@ELASTIC_IP
```

This runs the tests, builds the production site and validates every schema graph. It then uploads the build to the live slot. The live slot is not public yet, because DNS still points at the old server.

`release.sh` refuses any live build that is noindex, blocks crawlers in robots.txt, carries the preview banner, or has a sitemap on the wrong domain. Putting the staging copy live by mistake would drop the site out of Google, so that is blocked.

## Step 9. Go-live (about 15 minutes)

1. At the DNS provider, point the `aviteushealthcare.co.uk` and `www` A records at the Elastic IP. **Delete any AAAA records** for the old server, or IPv6 visitors will keep reaching it.
2. Wait until `dig +short aviteushealthcare.co.uk` shows the Elastic IP, usually 5 minutes with the lower TTL.
3. On the server:

   ```bash
   sudo CERT_EMAIL=it@aviteushealthcare.co.uk /opt/aviteus/deploy/ec2/setup.sh cert live
   ```

4. On your computer:

   ```bash
   deploy/ec2/smoke-test.sh live
   ```

All checks must pass. HTTPS will fail for a few minutes between the DNS switch and the certificate. Search engines retry, so a short gap does no harm.

**Rollback.** One command puts the previous release back in about a second:

```bash
deploy/ec2/deploy.sh rollback-live ubuntu@ELASTIC_IP
```

If the new server itself is the problem, point DNS back at the old server.

## Step 10. The first week after launch

| Do this | Why |
|---|---|
| Google Search Console: add a **Domain** property (DNS TXT check), submit `https://aviteushealthcare.co.uk/sitemap.xml`, and request indexing for the home, hire-staff, nursing, care-homes and jobs pages | Google learns the new pages and the old-URL redirects faster |
| Bing Webmaster Tools: import from Search Console | Bing's index feeds Microsoft Copilot and is one of the sources ChatGPT search uses |
| Check that the deploy log shows `IndexNow: HTTP 200` or `202` | Each live deploy tells Bing and Yandex which pages changed. The key file is created on the server automatically |
| Rich Results Test on 5 URLs: home, nursing, care homes, one guide, contact | Confirms Google reads the schema from the live server |
| PageSpeed Insights on the home page, mobile | Lab score here was Performance 99, Accessibility 100. Confirm on the real server |
| Google Business Profile: website set to `https://aviteushealthcare.co.uk/` | Same address everywhere (NAP) |
| Remove the staging address from `ALLOWED_ORIGINS` in the env file, then `sudo systemctl restart aviteus-leads` | Staging should not be able to send real enquiries after launch |
| Search Console, Pages report: look for 404s from old URLs | Any old URL with links pointing at it gets a redirect added to `deploy/nginx/snippets/aviteus-site.conf` |

## Step 11. Backups and monitoring

- **Backups.** Data Lifecycle Manager: one policy for the server's volume, daily snapshot, keep 7. Restore one test snapshot once, so you know it works. The privacy notice now says backups are kept for 7 days, so keep the two the same.
- **Server health.** CloudWatch alarm on `StatusCheckFailed_System` with the **Recover** action. AWS then moves the server to new hardware by itself if the hardware fails.
- **Site up.** A Route 53 health check on `https://aviteushealthcare.co.uk/api/health`, with an email alert. That one URL proves nginx and the form handler are both running.
- **Updates.** Security updates install automatically every day. Once a month, run `sudo apt full-upgrade` and reboot at a quiet time.

## Changing the site later

1. Edit the page in `src/pages/`.
2. Run `deploy/ec2/deploy.sh staging ...` and check it.
3. Run `deploy/ec2/deploy.sh live ...`.

CSS and JavaScript URLs now carry a content hash (`styles.css?v=560e754fe2`). So the server can let browsers cache them for a year, and visitors still get the new file the moment it changes.

## UK search, AI answers and trust: what the server now guarantees

Each line is checked by `smoke-test.sh` or by the build. "Verified" means it was tested against nginx 1.24 on Ubuntu 24.04 in this session.

| Requirement | How it is met | Status |
|---|---|---|
| One canonical address | `http`, `www` and `http://www` all reach `https://aviteushealthcare.co.uk` in **one** redirect | Verified |
| No duplicate copy of the site | Requests to the bare IP or the `amazonaws.com` name get no site | Verified |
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

The nursing page did not mention London anywhere. London nursing searches are the largest low-difficulty local group, and the office is in north west London. The new title is `Nursing Agency in London | RGN, RMN & RNLD | Aviteus` (52 characters). Nurse coverage claims still stop at England until Scotland and Northern Ireland registration is confirmed (blocker B4 in the compliance checklist).

## Costs

Use the AWS Pricing Calculator for eu-west-2 with: one `t4g.small` running all month, 20 GB gp3, one Elastic IP, 7 daily snapshots, and SES if chosen. No figures are given here because AWS prices change and depend on the account's plan.

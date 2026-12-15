# Needs client input

Last updated 1 December 2026. Nothing below has been invented. Each item is either held back on the site or marked as a gap until the client supplies it.

| # | What | Why it matters | Where it goes |
|---|---|---|---|
| 1 | **Named authors and reviewers** for the guides: name, role, qualifications (for example an RGN or registered manager), LinkedIn | E-E-A-T: Google and AI assistants weigh who wrote health-related content | Byline on every guide; `Person` schema with `jobTitle`, `knowsAbout`, `sameAs` |
| 2 | **Team details** for the About page (the `team` claim) | Experience and trust; a named director is already public at Companies House | About page, `Person` schema |
| 3 | **Case studies with real outcomes**, with each client's written permission (for example "covered 120 night shifts at a 60-bed nursing home over winter") | The single strongest Experience signal, and original data AI tools can cite | New case study pages under `/resources/` or `/clients/` |
| 4 | **Own data**: for example fill rate, average time to confirm a shift, number of workers by region, shifts covered last year, from records | "Original data or statistics" in the brief. Never published without records (CAP Code 3.7) | Home, service pages, cost guide |
| 5 | **Pay ranges by role and region** (worker side) | Workers ask AI what agencies pay; competitors publish dated rate tables | Role pages and the become-an-HCA guide |
| 6 | **Referral scheme amount and rules** (approved claim, amount unknown) | Worker query; competitors publish theirs | Find work page, new refer-a-friend page |
| 7 | **Google Business Profile** access, plus a plan to ask clients and workers for reviews | Local pack, reviews, and the review data AI assistants quote | Then `aggregateRating` can be added, but only for genuine reviews |
| 8 | **Where Aviteus actually has workers and clients**, by region | Location and service-area pages without thin doorway pages | New region pages, once there is real local detail for each |
| 9 | **Press mentions, awards, partner badges, memberships** (for example REC or APSCo), if any exist | Authoritativeness | About and compliance pages |
| 10 | **Framework award letters** (HealthTrust Europe, NHS Wales) on file | CAP Code: claims must be provable on request | Kept on file. The claim is already live |
| 11 | **Renewed Cyber Essentials certificate** as `cyber-essentials-certificate.pdf` | The link on the site points at this file name | `/files/` |
| 12 | **Terms of business** for clients, and website terms of use | Trust signal; a refund policy does not apply to a staffing agency | New legal pages, after legal review |
| 13 | **Photos and video** (team, office, workers, with consent) | Multimodal search, `ImageObject` and `VideoObject` markup, and the design gap against the old site | Hero, sector and job pages |
| 14 | **Privacy notice `[TBC]` items**, VAT status, live form test, Scotland and Northern Ireland nurse agency registration | Open launch blockers (see `docs/08-launch-checklist.md`) | Privacy notice, footer, launch |
| 15 | **Search Console and Bing Webmaster Tools** access after launch | Real queries, indexing, Core Web Vitals field data (INP) | Monitoring |
| 16 | **How designated body status fits with placing no doctors** | Answers given on 25 November 2026 conflict | Kept off the site until resolved |

## For the AWS EC2 launch (added 15 December 2026)

| # | Needed | Why | Used in |
|---|---|---|---|
| 17 | **Who owns the AWS account**, and a named person to run `docs/15-aws-ec2-launch.md` | Nothing can be launched without the account. The account should belong to Aviteus Healthcare Ltd, not to a contractor | Steps 1 to 9 |
| 18 | **Access to the domain's DNS** (which company it is registered and managed with) | Staging record now, live records at go-live, SPF, DKIM and DMARC for email, Search Console check | Steps 3, 5, 9, 10 |
| 19 | **Email route for enquiries:** Amazon SES or the existing Microsoft 365 / Google Workspace mailbox | Decides the SMTP settings. The privacy notice must then name that provider and where it stores data | Step 5, privacy notice "Email delivery" line |
| 20 | **Which inboxes get each form** (staff requests, registrations, general) and the address for certificate expiry warnings | Go in the server's env file, never in the repository | Step 5 |
| 21 | **The four PDFs from the old server's `/files/` folder** | Linked from the new pages; only the old server has them | Step 6 |
| 22 | **Director sign-off of the privacy notice changes:** hosting is now named as AWS (London, UK), server logs 30 days, backups 7 days | These are now true of the set-up in this repository, but they are part of blocker B1 | Privacy notice |

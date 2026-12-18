# Director sign-off sheet

**Prepared 15 December 2026.** The new site cannot go live until the three items in Part A are signed off. Part B does not block launch, but each item either protects the company or puts hidden selling points back on the site.

Each answer is recorded in `src/claims.json`: set `approved` to `true` and write the evidence and the date in `evidence`. The build reads that file. Nothing is shown on the site until it is approved there.

"Recommended answer" is the developer's suggestion. The director decides.

## Part A. Must be signed off before launch

### A1. Privacy notice (`privacy-review`)

The page `/privacy-policy/` has 7 gaps marked `[TBC]`.

| Gap | What to write | Recommended answer |
|---|---|---|
| Date approved | The date the director signs this off | The date of sign-off |
| Email provider and location | Who sends the form emails | "Amazon Web Services (SES), London, UK" if SES is chosen in step 3 of `docs/15`. If Microsoft 365: "Microsoft 365, data stored in the UK" (check the tenant's data location in the Microsoft 365 admin centre first) |
| CRM or applicant system | Where candidate and client records are kept | The system behind `app.aviteushealthcare.co.uk`, and where it is hosted. If it runs on the same EC2 server: "Our own system, hosted by AWS in London, UK" |
| Transfers outside the UK | Whether any provider above stores or reads data outside the UK | If everything above is in the UK: "We do not transfer your information outside the UK." Otherwise name the country and the safeguard |
| Staff requests with no booking | How long they are kept | 2 years. A care home that asks once often asks again |
| Registrations with no work | How long they are kept | 12 months. Long enough to offer work when a match comes up, short enough to defend |
| General messages | How long they are kept | 12 months |

Copies held by the website itself are already deleted after 90 days. That matches the server setting.

**Evidence to record:** "Approved by [name], [role], on [date]."

### A2. VAT status (`vat-status`)

The footer must show the VAT number if the company is VAT registered.

**Recommended answer:** give the VAT number. Supplying care staff is normally standard rated for VAT, so an agency of this size is likely to be registered. Anyone can check a number on GOV.UK ("Check a UK VAT number"), so it must be exact. If the company is not registered, say so and nothing is shown.

### A3. Form delivery on the live server (`lead-routing`)

Done on the server, not by the director. `setup.sh test-forms` sends three labelled tests (see `docs/15`, step 4). The director confirms the three emails arrived in the right inboxes.

All three forms go to **vikas@aviteushealthcare.co.uk**. Run the test with a different address (for example your own) so the visitor confirmations arrive somewhere else and both sides can be checked.

**Evidence to record:** "Tested [date]: staff request, registration and contact all reached vikas@aviteushealthcare.co.uk, not in junk. Confirmations received."

## Part B. Does not block launch

### Protects the company

| Item | Why it matters | Recommended answer |
|---|---|---|
| **Renewed Cyber Essentials certificate** | The certificate online expired on 4 March 2026. The new compliance page links to the renewed one, and the link is dead until it is uploaded | Upload it as `cyber-essentials-certificate.pdf` before the switch (`docs/15`, step 6) |
| **Nurses in Scotland or Northern Ireland** (`scotland-reg`, `ni-reg`) | A nurse agency must register with the Care Inspectorate (Scotland) or RQIA (Northern Ireland) | "We do not supply nurses in Scotland or Northern Ireland." The site already limits nurse claims to England |
| **Designated body status** | The old site names a designated body and a Responsible Officer for doctors' revalidation. The director also said Aviteus places no doctors. Both cannot be true | Keep it off the new site. The old page disappears at the switch. If the GMC still lists Aviteus as a designated body, ask the GMC how to close it |
| **LinkedIn says "CQC regulated"** | The CQC record for Aviteus was archived on 3 September 2025. A care home that checks will find no registration | Edit the LinkedIn company page and any directory listing that says "CQC regulated". The new site says plainly that Aviteus is not CQC registered and does not need to be |
| **Trustpilot company text** | It says "a leading global healthcare recruitment service provider" and gives 07418 347802 as the phone number | Replace with the same one-line description and main number used on the website: 020 3488 8172 |
| **Trustpilot reviews** (`trustpilot`) | 4.5 out of 5 from 46 reviews. But 13 reviews arrived between 23 and 28 November 2026, several read like staff reviews, and two 1-star reviews from 2026 (one calls the agency a scam) have no reply. Since April 2025, fake reviews and reviews by staff posing as customers are banned under the Digital Markets, Competition and Consumers Act 2024 | Do not link to Trustpilot from the site yet. First, check who wrote the November reviews. Reply politely to every negative review. Approve the link only if no review came from staff or a reward |

### Puts selling points back on the site

These are hidden today because there is no evidence on file. Care home managers decide on exactly these points. **Vetting alone is hidden in 8 places.**

| Claim | What it unlocks | Evidence needed |
|---|---|---|
| `vetting` | The full list of checks: interview, right to work, enhanced DBS, two references, mandatory training, occupational health, NMC check | Written compliance procedure and one anonymised worker file |
| `profiles` | "You get the worker's profile before the shift" | One sample profile |
| `confirmation` | "Written confirmation of every booking" | One sample confirmation |
| `compliance-files` | "Ask for any worker's file" | The procedure, and the worker privacy notice that allows it |
| `replacement` | What happens if a worker is not right | The clause in the client terms |
| `training-list`, `nurse-skills`, `ld-skills`, `mh-skills` | Named training and clinical skills | The training matrix |
| `account-manager` | "A named contact for your service" | List of clients and their named contact |
| `apsco` | APSCo membership on the compliance page and in the schema | Current year certificate. The one online covers 2024 only (member since 7 March 2024, number 7070) |
| `nhs-supply` | NHS supply mentioned on the nursing and hospital pages | An NHS booking or framework call-off in the last 6 months |
| `office-hours` | Opening hours on the contact page | Confirm Monday to Friday, 9am to 5:30pm, or the real hours |
| `team` | Named people on the About page. Named experts are one of the strongest trust signals for search engines and AI answers | Names, roles, and written consent from each person |
| `socials` | Facebook and Instagram links in the footer and the schema | Which accounts the company runs. Search found two Facebook pages (Kenton and Harrow) and Instagram @aviteushealthuk. Close or merge the duplicate page |

### Decisions for the business

| Decision | Options | Recommended |
|---|---|---|
| `app.aviteushealthcare.co.uk` (CRM login) is in Google | Hide it or leave it | Hide it. One line of nginx config (`docs/15`, "The subdomains") |
| `register.aviteushealthcare.co.uk` (candidate portal) is in Google | Make the portal the sign-up route, or the website form | Pick one. Two sign-up routes split candidates and confuse Google. Tell the developer which, and the other will point to it |
| Google's jobs box for London searches | Post real vacancies on Indeed, or not | Post them. "Support worker jobs London" alone is searched about 2,400 times a month, and Google fills the jobs box from adverts like Indeed's |
| Google Business Profile | Check it exists and matches the website | Same name, address (Suite 5, 3rd Floor, Alpha House, 296 Kenton Road, Harrow HA3 8DD), phone (020 3488 8172) and website. Category: "Employment agency" |

## Sign-off

| Item | Answer | Signed | Date |
|---|---|---|---|
| A1 Privacy notice | | | |
| A2 VAT status | | | |
| A3 Form delivery | | | |
| Nurses in Scotland or Northern Ireland | | | |
| Designated body | | | |

"""
AEO content: one source for the direct answers, key takeaways and visible FAQs.

tools/apply_aeo.py writes this into src/pages, and tools/aeo_report.py turns it
into docs/11-question-research.md. Rules for every answer:
  - 40 to 60 words, self-contained, conclusion first
  - only facts that are on the site, approved in src/claims.json, or cited
  - no invented rates, reviews, statistics or credentials
"""

UPDATED = "2026-12-01"

# path -> (question heading, direct answer, [key takeaways])
ANSWERS = {
"/": (
 "What does Aviteus Healthcare do?",
 "Aviteus Healthcare is a UK healthcare staffing agency based in Harrow, London. Since 2021 we have supplied agency nurses, healthcare assistants, senior carers and support workers to care homes, supported living and mental health services across the UK. Our staffing line, 020 3488 8172, is answered by a person 24 hours a day.",
 ["Nurses (RGN, RMN, RNLD), healthcare assistants, senior carers and support workers",
  "Same-day cover, shifts booked ahead and block bookings",
  "Approved supplier on the HealthTrust Europe and NHS Wales frameworks",
  "Workers never pay a fee to find work with us"]),
"/hire-staff/": (
 "How do I hire agency care staff from Aviteus?",
 "Ring 020 3488 8172 or send the two-minute request form. Tell us the role, dates, shift times and type of service. If you are new to us, we agree rates and terms in writing first. We then look for workers whose experience fits your service and confirm who is coming before the shift.",
 ["Urgent cover, temporary shifts, block bookings and agency nurses",
  "No price list: the rate depends on role, timing, notice and location",
  "Terms and rates agreed in writing before the first shift",
  "No minimum booking once the agreement is in place"]),
"/hire-staff/emergency-cover/": (
 "Can I get agency care staff today?",
 "Often, yes. Ring 020 3488 8172, which is answered day and night, and tell us the role, start time and postcode. We start calling nearby workers while we talk. Healthcare assistants are usually easier to find at short notice than nurses, and RMNs are the hardest. Nobody can honestly promise every urgent shift.",
 ["Phone is the fastest route for anything in the next 24 hours",
  "Have the role, times, postcode and must-have skills ready",
  "Urgency never changes the checks we require",
  "Short-notice, night and bank holiday shifts usually cost more"]),
"/hire-staff/temporary-staffing/": (
 "What is temporary care staffing?",
 "Temporary staffing means booking agency workers for gaps you can see coming: holidays, training days, sickness cover or a vacancy you are still recruiting for. You can book single shifts, block book the same workers for weeks, or arrange a long line of cover. We supply the workers, handle their checks and invoice from signed timesheets.",
 ["Single shifts, block bookings and long lines of cover",
  "Block booking keeps familiar faces for the people you support",
  "Booking ahead widens the choice of experienced workers",
  "After 12 weeks in one role, equal-treatment rules apply"]),
"/hire-staff/nursing-staff/": (
 "Which agency nurses can Aviteus supply?",
 "We supply registered nurses from three fields of the NMC register: adult nurses (RGN), mental health nurses (RMN) and learning disability nurses (RNLD). They cover days, nights and weekends in nursing homes, mental health services and learning disability services. You can check any nurse's registration on the public NMC register before they arrive.",
 ["RGN, RMN and RNLD nurses for days, nights and weekends",
  "We do not supply midwives, health visitors or doctors",
  "Anyone can check a nurse on the NMC register in a minute",
  "RMNs and RNLDs need the most notice"]),
"/sectors/care-homes/": (
 "Can Aviteus staff care and nursing homes?",
 "Yes. We supply registered nurses, senior carers, healthcare assistants, night carers and team leaders to residential, nursing and dementia care homes across the UK. We send people who know how a care home day runs, and we keep sending the same workers wherever we can, because familiar faces matter to residents.",
 ["Nurses for nights in nursing homes",
  "Block booking keeps familiar faces on dementia units",
  "Hoist, PEG feeding and other skills on request",
  "Rates agreed in writing, invoiced from signed timesheets"]),
"/sectors/supported-living/": (
 "Do you supply support workers for supported living?",
 "Yes. We supply support workers, senior support workers, team leaders and RNLD nurses to supported living, learning disability and autism services. We cover day shifts, waking nights, sleep-ins and one-to-one or two-to-one hours, and we work hard to send the same people back, because routine matters to the people you support.",
 ["Sleep-ins, waking nights and one-to-one or two-to-one hours",
  "Experienced, confident workers for lone-working shifts",
  "Drivers available if you give us notice",
  "We do not write or review support plans"]),
"/sectors/mental-health/": (
 "Can you supply staff for mental health services?",
 "Yes. We supply RMNs, mental health healthcare assistants and support workers to mental health wards, locked and step-down rehabilitation, community and crisis services, and older adult units. Before we book anyone we ask about observation levels, your physical intervention method and handover, so we only offer people trained for your service.",
 ["RMNs, mental health HCAs and support workers",
  "Only staff trained in your approved intervention method",
  "Enhanced observations covered on request",
  "Not supplied: psychiatrists, psychologists, AMHPs or secure transport"]),
"/compliance/": (
 "Is Aviteus Healthcare a registered company?",
 "Yes. Aviteus Healthcare Ltd is registered in England and Wales, company number 13337393, and was incorporated on 15 April 2021. We are registered with the Information Commissioner's Office (ZB303299), hold a current Cyber Essentials certificate, and are an approved supplier on the HealthTrust Europe and NHS Wales frameworks.",
 ["Companies House number 13337393",
  "ICO registration ZB303299",
  "Cyber Essentials certified",
  "Modern slavery statement and carbon reduction plan published"]),
"/candidates/": (
 "How does agency care work with Aviteus work?",
 "You register once, talk to a consultant and complete your checks. After that we offer you shifts close to where you live, and you choose which ones to accept. Agency work suits people who want flexibility around children, study or another job. You are paid weekly, and you never pay us a fee.",
 ["You choose which shifts to accept",
  "Paid weekly",
  "Free mandatory training, Basic Life Support and uniform",
  "Help with your DBS, PVG or AccessNI application"]),
"/candidates/register/": (
 "How do I register with Aviteus Healthcare?",
 "Fill in the short form on this page, which takes about five minutes. A recruitment consultant will ring you to talk about your experience and the work you want. You then complete the full application online, upload your documents and finish your checks before we start offering you shifts. Registering is free.",
 ["About five minutes to register",
  "Have your right to work proof and ID ready",
  "Free: UK law bans agencies charging work-seekers",
  "We do not hold a sponsor licence"]),
"/jobs/": (
 "What care roles does Aviteus recruit for?",
 "We recruit healthcare assistants, support workers, senior carers, team leaders and registered nurses (RGN, RMN and RNLD) for agency shifts in care homes, nursing homes, supported living and mental health services across the UK. We do not recruit doctors, therapists or social workers, and we do not offer visa sponsorship.",
 ["Healthcare assistants, support workers, senior carers, team leaders, nurses",
  "Agency shifts across the UK",
  "No doctors, therapists or social workers",
  "No visa sponsorship"]),
"/jobs/healthcare-assistant/": (
 "What does an agency healthcare assistant do?",
 "An agency healthcare assistant gives everyday personal care in care homes, nursing homes and hospitals: helping people wash, dress, eat and move safely, taking basic observations, noticing changes and writing care notes. With Aviteus you choose your shifts, are paid weekly and get free mandatory training, Basic Life Support and a uniform.",
 ["Personal care, safe moving, basic observations and care notes",
  "No degree needed: paid care experience and current training",
  "Paid weekly, never below the legal minimum wage",
  "Free mandatory training, Basic Life Support and uniform"]),
"/jobs/support-worker/": (
 "What does an agency support worker do?",
 "An agency support worker helps people with learning disabilities, autism or mental health needs live as independently as possible, in supported living, residential services or the community. Shifts include days, waking nights, sleep-ins and one-to-one hours. With Aviteus you choose your shifts, are paid weekly and get free mandatory training.",
 ["Supported living, learning disability, autism and mental health",
  "Days, waking nights, sleep-ins and one-to-one hours",
  "Drivers are offered more community shifts",
  "Paid weekly, free mandatory training"]),
"/jobs/registered-nurse/": (
 "Can I do agency nursing with Aviteus?",
 "Yes, if you are on the NMC register as an adult (RGN), mental health (RMN) or learning disability (RNLD) nurse. We offer agency shifts mostly in nursing homes and mental health services, including days, nights and weekends. You choose which shifts to accept, are paid weekly and get free mandatory training.",
 ["RGN, RMN and RNLD nurses on the NMC register",
  "Mostly nursing homes and mental health services",
  "Revalidation stays your responsibility",
  "Paid weekly, no visa sponsorship"]),
"/about-us/": (
 "Who is Aviteus Healthcare?",
 "Aviteus Healthcare Ltd is a healthcare staffing agency founded in April 2021 and based at Alpha House, 296 Kenton Road, Harrow, HA3 8DD. We supply agency nurses, healthcare assistants, senior carers and support workers to care homes, supported living and mental health services across the UK, with a staffing line open 24 hours a day.",
 ["Founded 15 April 2021, company number 13337393",
  "Office in Harrow, north west London",
  "Care and nursing staff for care providers across the UK",
  "Staffing line answered 24 hours a day"]),
"/contact-us/": (
 "How do I contact Aviteus Healthcare?",
 "Ring 020 3488 8172, which is answered 24 hours a day, or email info@aviteushealthcare.co.uk. Care workers can also message us on WhatsApp on 07418 347802. Our office is at Alpha House, 296 Kenton Road, Harrow, HA3 8DD. For staff needed today or tonight, always phone rather than email.",
 ["Phone: 020 3488 8172, answered 24 hours a day",
  "Email: info@aviteushealthcare.co.uk",
  "WhatsApp for care workers: 07418 347802",
  "Office: Alpha House, 296 Kenton Road, Harrow, HA3 8DD"]),
"/resources/": (
 "What do these guides cover?",
 "These are practical guides for care managers and care workers, written by the Aviteus Healthcare team. For managers: the checks to make before booking agency staff, what drives agency costs, agency versus bank versus permanent staff, choosing the right nurse and planning for shortages. For workers: the documents you need and how to become an agency HCA.",
 ["Guides for care managers and for care workers",
  "Each guide cites its sources",
  "Each guide shows the date it was last updated",
  "Questions we are asked most, answered plainly"]),
"/resources/checks-before-booking-agency-staff/": (
 "What should you check before booking agency care staff?",
 "Check five things for every agency worker: right to work, a criminal record check at the right level, two references, current mandatory training and, for nurses, NMC registration with no restrictions. Ask the agency for written confirmation before the shift, check nurses on the public NMC register yourself, and keep a record for inspection.",
 ["Right to work, criminal record check, references, training, NMC",
  "Get confirmation in writing before the shift, not after",
  "Two checks you can do yourself in minutes",
  "Keep a record: inspectors will ask how agency staff were checked"]),
"/resources/plan-for-staff-shortages/": (
 "How should a care service plan for sudden staff shortages?",
 "Write a one-page plan before you need it: who decides, who to call in order, which shifts are safety-critical, and what your agency needs to hear. Keep agency terms signed in advance, so an urgent call is only about the shift. Track which gaps repeat, and block book those instead of firefighting them.",
 ["A one-page plan agreed before the morning someone rings in sick",
  "Agency terms signed in advance",
  "Know which shifts are safety-critical",
  "Repeat gaps are cheaper to block book than to fight each time"]),
"/resources/agency-registration-documents/": (
 "What documents do you need to join a care agency?",
 "You need proof of your right to work in the UK, photo ID, proof of address from the last three months, your National Insurance number, details of two referees and any training certificates you hold. Nurses also need their NMC PIN. Most non-UK nationals now prove right to work with an online share code.",
 ["Right to work proof, often an eVisa share code",
  "Photo ID and recent proof of address",
  "National Insurance number and two referees",
  "Training certificates, and the NMC PIN for nurses"]),
"/resources/agency-vs-bank-vs-permanent-staff/": (
 "Agency, bank or permanent staff: which is right for your care service?",
 "Permanent staff are the backbone of safe, consistent care. Bank staff suit regular gaps when you have your own pool of trusted workers. Agency staff suit urgent cover, specialist roles you cannot recruit for, and peaks your bank cannot fill. Most services use all three, and block booking agency shifts closes the continuity gap.",
 ["Permanent: best continuity, slowest to recruit",
  "Bank: flexible and familiar, limited by the size of your pool",
  "Agency: fastest and widest choice, costs more per hour",
  "After 12 weeks in one role, agency workers gain equal basic pay and conditions"]),
"/resources/agency-staff-costs/": (
 "What does agency care staff cost, and what drives the price?",
 "An agency rate covers the worker's pay, holiday pay, employer National Insurance and pension, plus the agency's costs for checks, training, insurance and an out-of-hours desk. The worker's pay can never be below the National Living Wage, £12.71 an hour from April 2026. Role, timing, notice and location then move the rate.",
 ["The pay floor is the National Living Wage: £12.71 an hour from April 2026",
  "Holiday pay, National Insurance and pension sit on top of pay",
  "Nights, weekends, bank holidays and short notice cost more",
  "Booking ahead and block booking are the reliable ways to save"]),
"/resources/rgn-rmn-rnld-nurse-differences/": (
 "What is the difference between an RGN, an RMN and an RNLD?",
 "They are registered nurses from different fields of the NMC register. An RGN, now called an adult nurse, cares for adults with physical health needs. An RMN is a mental health nurse. An RNLD is a learning disability nurse. Book the field that matches the people your service supports, and check registration on the NMC register.",
 ["RGN: adult nursing, physical health",
  "RMN: mental health nursing",
  "RNLD: learning disability nursing",
  "Check any nurse's field and status on the public NMC register"]),
"/resources/become-agency-healthcare-assistant/": (
 "How do you become an agency healthcare assistant in the UK?",
 "You need the right to work in the UK and usually some paid care experience. Gather your documents, register with an agency, complete a criminal record check, references and mandatory training, then choose your shifts. No degree is needed. A Care Certificate or a level 2 or 3 care qualification helps, and agencies must never charge you a fee.",
 ["Right to work in the UK comes first",
  "Paid care experience and current mandatory training",
  "Criminal record check and two references",
  "Agencies cannot charge you a fee for finding you work"]),
}

# path -> heading for the FAQ block, and the questions in order
FAQ_HEADINGS = {}
FAQS = {
"/": [
 ("How quickly can you get someone to us?", "It depends on the role, the time and your postcode. A healthcare assistant in a well-connected town is far easier to find at short notice than an RMN in a rural area. Ring 020 3488 8172 as early as you can and we will tell you honestly how it looks."),
 ("What does agency staff cost?", "The hourly rate depends on the role, the time and day of the shift, how much notice you give and where you are. Nights, weekends and bank holidays cost more. We agree rates with you in writing before anyone works a shift, as UK agency rules require."),
 ("Do we need to sign anything first?", "Yes, a short client agreement. UK agency rules require terms to be agreed in writing before an agency supplies staff. It covers rates, how bookings and cancellations work, and any fee if you later employ a worker directly. Once it is signed you can book one shift or a hundred."),
 ("Where do you cover?", "We supply care services across England, Scotland, Wales and Northern Ireland from our office at Alpha House, 296 Kenton Road, Harrow. Tell us your postcode and we will tell you who we have nearby. Nurse cover in Scotland and Northern Ireland depends on local registration rules, so please call first."),
 ("Can we have the same workers each time?", "Yes, whenever they are free. Block booking the same shifts in advance is the most reliable way to keep the same people, and it helps residents who find new faces unsettling. Tell us who has worked well for you and we will offer them your shifts first."),
],
"/hire-staff/": [
 ("Do I have to sign a contract?", "Yes, a short one. The Conduct of Employment Agencies and Employment Businesses Regulations 2003 require an agency to agree terms with a client in writing before it supplies staff. Ours cover rates, bookings, cancellations and any fee if you later take on one of our workers directly."),
 ("Is there a minimum booking?", "No. Once the client agreement is in place you can book a single shift. Many services start with one urgent shift, then move to block bookings for the gaps they can see coming, because the same workers come back and the cost is easier to plan."),
 ("Which roles can you supply?", "We supply registered nurses (RGN, RMN and RNLD), senior carers, healthcare assistants, support workers and team leaders. We do not supply doctors, therapists, social workers or domestic and kitchen staff. If you are unsure which role you need, describe the shift and we will help you choose."),
 ("How do you choose who to send?", "We match on the setting as well as the job title. We ask about the people your service supports, the skills the shift needs, such as hoist use or PEG feeding, and the postcode. Then we contact workers who live close enough and have done that kind of work before."),
 ("What affects the price?", "Five things move the rate: the role, when the shift is, how much notice you give, how many shifts you book and any specialist skills. A registered nurse costs more than a healthcare assistant, and nights, weekends and bank holidays cost more than weekday days."),
],
"/hire-staff/emergency-cover/": [
 ("Do urgent shifts cost more?", "Usually, yes. Short-notice, night, weekend and bank holiday shifts are normally charged at a higher hourly rate, because they are harder to fill and the worker's pay reflects that. We confirm the rate on the phone before we book anyone, so there are no surprises on the invoice."),
 ("Are urgent workers checked the same way?", "Yes. Urgency never changes the checks. We will not send anyone whose pre-employment checks are incomplete, however urgent the shift or late the hour. Ask us for the check details of any worker before they arrive, and see our compliance page for our registrations and published policies."),
 ("What should I have ready when I ring?", "The role you need, the start and finish time, the full address and postcode, any must-have skills such as hoist use or medication training, and who the worker should report to when they arrive. With those five details we can start calling workers straight away."),
 ("What if you cannot fill the shift?", "We tell you plainly and quickly, so you have time to try other options, and we keep you updated while we search rather than going quiet. If the same shifts keep falling short, block booking them in advance is the most reliable fix."),
 ("Do I need an account first?", "If you are new to us, we need written terms before we can supply anyone. For urgent requests we can agree them by email while the search is under way, so the paperwork does not hold up finding a worker for your shift."),
],
"/hire-staff/temporary-staffing/": [
 ("What is block booking?", "Block booking means reserving a run of shifts in advance, such as every Saturday night for six weeks, with the same workers. It gives residents familiar faces, saves your team repeated inductions and is usually easier to plan and price than a string of last-minute single shifts."),
 ("How far ahead should I book?", "As early as you can. A week's notice gives us a much wider choice of experienced workers than a same-day call, especially for nurses and for services that are hard to reach by public transport. For school holidays and Christmas, book several weeks ahead."),
 ("Can we employ one of your workers directly?", "Your client agreement explains what happens if you want to employ one of our workers directly, including any transfer fee or extended hire period. UK agency rules allow either option, and we go through the terms with you before the first shift."),
 ("Who pays the worker?", "We do, not your service. We invoice you from the timesheets your team signs, at the rates agreed in writing. Workers receive a key information document from us explaining who pays them, how much, how often and any deductions, as the law requires."),
 ("What happens after 12 weeks?", "Under the Agency Workers Regulations 2010, an agency worker who stays in the same role with the same hirer for 12 weeks becomes entitled to the same basic pay and conditions as a comparable directly employed worker. Long lines of cover can reach this point, so plan for it with us."),
],
"/hire-staff/nursing-staff/": [
 ("Can an agency nurse be nurse in charge?", "Yes, if you book them for that role and they have the experience. Tell us when you book, so we choose a nurse who has led shifts in a similar service, and brief them on your medication systems, escalation routes and who is on call."),
 ("How can I check a nurse's registration?", "Search the NMC register online by name or PIN. It is public and free, and shows the nurse's field of practice and any conditions or restrictions. It is worth checking for every agency nurse, including ours, before the shift starts."),
 ("What is the difference between RGN, RMN and RNLD?", "An RGN, now called an adult nurse, cares for adults with physical health needs. An RMN specialises in mental health. An RNLD supports people with learning disabilities. They are separate fields of the NMC register, so book the field that matches the people your service supports."),
 ("Why are RMN shifts harder to fill?", "Mental health nurses are a smaller part of the nursing workforce than adult nurses, and demand from hospitals and mental health services is high. Booking ahead, or block booking regular shifts, gives us the best chance of finding an experienced RMN who fits your service."),
 ("Do you supply nurses in Scotland and Northern Ireland?", "Please call us about nurse cover in Scotland or Northern Ireland. Agencies that supply nurses there must be registered with the Care Inspectorate in Scotland or the RQIA in Northern Ireland, and we will confirm what we can offer your service."),
],
"/sectors/care-homes/": [
 ("Can you find a nurse for tonight?", "Ring 020 3488 8172 straight away. We will tell you quickly whether there is a nurse who can reach you in time, and keep you updated while we look. RGNs who already work nights in care homes are the people we try first."),
 ("What should I check before booking agency staff?", "Check right to work, a criminal record check at the right level, references, training dates and, for nurses, the NMC register. Our checklist for care managers explains each check, what to ask the agency and the two checks you can do yourself in minutes."),
 ("Can we ask for the same carers each week?", "Yes, when they are free. Block booking the same shifts is the most reliable way to keep them, and it suits residents living with dementia, who often find new faces unsettling. Tell us which workers have fitted in well and we will offer them first."),
 ("Do you supply domestic or kitchen staff?", "No. We supply care and nursing staff only: nurses, senior carers, healthcare assistants, night carers and team leaders. Supervision on shift also stays with your nurse or senior in charge, who should brief agency workers on residents, routines and emergency procedures."),
 ("What will our inspector expect to see?", "Inspectors expect you to know how agency staff were checked and inducted. CQC Regulation 19 requires that the people working in your service are fit and properly checked. Keep a record of each agency worker's checks and induction, and ask us for details before the shift, not after."),
],
"/sectors/supported-living/": [
 ("Do you cover sleep-ins?", "Yes. Tell us the hours and any waking duties during the night, so we agree the right rate and brief the worker properly. Sleep-ins, waking nights and day support are charged differently, and a sleep-in with regular waking duties may need booking as a waking night."),
 ("Can the person meet the worker first?", "If there is time, yes. Book ahead and we will arrange an introduction before the first shift. For someone who finds change hard, a short meeting beforehand can make the first shift go far more smoothly for them, for the worker and for your team."),
 ("What do you need to know about the person?", "Only what the worker needs to support them safely: their needs, routines, communication and known risks. Please share this with us by phone or another secure route we agree, rather than through the website form, which is not designed for health or care information."),
 ("Can your support workers drive?", "Some can. Tell us when you book if the shift needs a driver, whether the worker will use their own car or the service's vehicle, and what insurance you need. Fewer workers drive, so give us as much notice as you can."),
 ("Do you cover two-to-one support?", "Yes. Two-to-one hours need two workers who are confident with the person's behaviour support plan and with each other. Tell us the hours, the approach your service uses and any restrictive practice in the plan, and we will only offer workers trained in it."),
],
"/sectors/mental-health/": [
 ("Can you staff enhanced observations?", "Tell us the observation level, the hours and the training your policy requires, and we will tell you what we can cover. One-to-one and two-to-one observations take more staff hours, so booking ahead gives us the best chance of offering consistent, experienced workers."),
 ("Are your staff trained in restraint?", "Services use different physical intervention methods, and staff must be trained in the one your service has approved. Tell us your method when you book and we will only offer people who hold current training in it. Nobody untrained in your approach will be sent."),
 ("Can you send a male or female worker for observations?", "Yes. Tell us if a male or female worker is needed for an observation or personal care, and why, so we can plan for it. Requests like this are lawful where there is a genuine reason, such as privacy and dignity during personal care."),
 ("How much notice do you need for an RMN?", "As much as possible. RMNs are among the hardest nurses to find, especially at short notice and outside cities. A week's notice, or a block booking of regular shifts, gives us the widest choice of experienced mental health nurses for your service."),
 ("What do you not provide?", "We do not supply psychiatrists, psychologists or approved mental health professionals, and we do not provide secure transport or escorts. We also never send anyone to carry out physical intervention unless they hold current training in your service's approved method, whatever the urgency."),
],
"/compliance/": [
 ("What should I check before booking any agency worker?", "Check right to work, a criminal record check at the right level, references, training dates and, for nurses, the NMC register. Our checklist for care managers explains each one, what to ask the agency, and the checks you can do yourself without relying on anyone's word."),
 ("Do workers pay for their own checks or training?", "Workers never pay us a fee for finding them work, which UK law forbids. Mandatory training and Basic Life Support are free to our workers, and we help them through their DBS, PVG or AccessNI application. Ask us how the criminal record check fee is handled for your role."),
 ("Is Aviteus regulated by CQC?", "In England, staffing agencies that supply workers to care providers are not registered with CQC, and the care provider stays responsible for the people working in its service. In Scotland and Northern Ireland, agencies supplying nurses must register with the Care Inspectorate and RQIA respectively."),
 ("Do you publish a modern slavery statement?", "Yes. Our modern slavery statement and our carbon reduction plan, signed in January 2025, are published on this page. The carbon reduction plan reports total emissions of 493 tonnes CO2e in 2022 and 348 tonnes in 2024, and commits us to net zero by 2045."),
 ("How do you protect personal data?", "We are registered with the Information Commissioner's Office (ZB303299) and hold a current Cyber Essentials certificate. Our privacy notice explains what we collect through each form, why we collect it, how long we keep it and the rights you have over it."),
],
"/candidates/": [
 ("How long until I can start?", "It depends mostly on how quickly your checks come back, and the criminal record check usually takes longest. Having your right to work share code, ID, proof of address, referees and training certificates ready before you apply makes the biggest difference to how soon you start."),
 ("Do I have to take every shift I'm offered?", "No. You choose which shifts to accept and turn down the rest, with no penalty. Telling us the days, times and distance that suit you helps us offer the right shifts first, so you spend less time saying no and more time working."),
 ("Can I work for you alongside another job?", "Yes, as long as your other contract allows it. Many agency workers fit shifts around a permanent job, including NHS roles, but some employers have rules about agency work and rest breaks, so check your contract before you start with us."),
 ("Will I get written terms?", "Yes. Before you start you will get your terms in writing and a key information document. The law requires this document, which explains who pays you, how much, how often and any deductions, so you know exactly what to expect before your first shift."),
 ("How often will I be paid?", "Weekly. You submit a timesheet signed by the service after each shift, and pay follows on the weekly cycle set out in your terms. Your hourly rate is shown before you accept a shift, and it is never below the legal minimum wage for your age."),
],
"/candidates/register/": [
 ("Does it cost anything to register?", "No. Registering is free, and UK law does not allow employment agencies to charge you for finding you work. If anyone asks you for money in our name, do not pay, and email info@aviteushealthcare.co.uk so we can act on it."),
 ("How long do the checks take?", "The criminal record check usually takes the longest, from a few days to several weeks. If you are on the DBS Update Service and your certificate is at the right level for the work, things can move faster. Having your documents ready also saves time."),
 ("Can I register without care experience?", "Most agency shifts need some paid care experience, because you will often join a team you have not worked with before. Register anyway and tell us what you have done. We will be straight with you about whether we can offer you work now."),
 ("Do you sponsor visas?", "No. We do not hold a sponsor licence, so we cannot offer visa sponsorship. You need the right to work in the UK before you register. Never pay anyone who offers you a sponsored care job, whether they use our name or anyone else's."),
 ("What documents do I need?", "Proof of your right to work, such as a UK or Irish passport or an eVisa share code, photo ID, proof of address from the last three months, your National Insurance number, two referees and any training certificates. Nurses also need their NMC PIN."),
],
"/jobs/": [
 ("What is the difference between a healthcare assistant and a support worker?", "Healthcare assistants usually work in care homes and hospitals, with more personal and clinical care such as washing, moving and basic observations. Support workers usually help people in supported living or their own homes, with more focus on daily life, independence and activities. Many people do both."),
 ("Can I do agency work without qualifications?", "Yes, for healthcare assistant and support worker roles you do not need a degree. Services look for paid care experience and up-to-date mandatory training. A Care Certificate, or a level 2 or 3 qualification in health and social care, strengthens your application. Nurses must be NMC registered."),
 ("Which care role pays the most?", "Registered nurses earn the most, because the role needs NMC registration. Senior carers and team leaders usually earn more than healthcare assistants and support workers. Every shift has its own hourly rate, which you see before you accept, and nights and weekends often pay more."),
],
"/jobs/healthcare-assistant/": [
 ("How is an HCA different from a support worker?", "HCAs usually work in care homes and hospitals and do more personal care. Support workers usually help people in their own homes or supported living, with more focus on daily life and independence. The skills overlap, and plenty of our workers do both kinds of shift."),
 ("Do I need a qualification to be an HCA?", "No degree is needed. Services look for paid care experience and current mandatory training. A Care Certificate, or a level 2 or 3 qualification in health and social care, helps your application, and we will tell you honestly if you need more experience first."),
 ("How much does an agency HCA earn?", "Each shift has its own hourly rate, set by the setting, the time of day, the day of the week and the location. You see the rate before you accept a shift, it is never below the legal minimum wage, and you are paid weekly."),
 ("What training do I need?", "Services expect up-to-date mandatory training, usually including safeguarding, moving and handling, Basic Life Support, infection control and fire safety. With Aviteus, mandatory training and Basic Life Support are free, and we help you refresh certificates that have expired before your first shift."),
 ("Is visa sponsorship available?", "No. We do not hold a sponsor licence, so you need the right to work in the UK before you apply. Never pay anyone who offers you a sponsored care job: UK employment agencies are not allowed to charge you for finding you work."),
],
"/jobs/support-worker/": [
 ("Do I need experience to be a support worker?", "Most agency shifts need some paid experience, because you will often work alone or join a new team. Experience with learning disabilities, autism or positive behaviour support is especially useful. Register and tell us what you have done, and we will be honest about what we can offer."),
 ("What is a sleep-in shift?", "A sleep-in is a night shift where you sleep at the service and are available if needed. A waking night means staying awake and working through the night. They are paid differently, so check which one a shift is before you accept it."),
 ("Do support workers need to drive?", "Not always, but driving opens up more shifts, especially for community activities and appointments. If you drive, tell us whether you have a car, business insurance and how far you will travel, so we can offer you the right shifts first."),
 ("What training do support workers need?", "Mandatory training usually covers safeguarding, moving and handling, Basic Life Support, infection control and medication awareness. Many services also want positive behaviour support or autism awareness training. Mandatory training and Basic Life Support are free for Aviteus workers, and we help you renew them."),
 ("Is visa sponsorship available for support workers?", "No. We do not hold a sponsor licence, so we cannot sponsor visas for support workers or any other role. You need the right to work in the UK before you register, and you should never pay anyone who offers you a sponsored job."),
],
"/jobs/registered-nurse/": [
 ("Do I need UK nursing experience?", "UK experience helps, because agency nurses often step straight into a shift with little induction. You must be on the NMC register with no restrictions that affect the work. Tell us about your experience and settings, and we will offer shifts that fit what you have done."),
 ("Do you help with revalidation?", "Revalidation is your responsibility as a nurse. Every three years you need 450 practice hours, 35 hours of CPD including 20 participatory, five pieces of feedback, five reflective accounts, a reflective discussion and confirmation. Ask your consultant for records of the shifts you have worked with us."),
 ("Can I do agency shifts alongside my NHS job?", "Often, yes, but check your NHS contract first. Some trusts have rules about their own staff doing agency work, and you must keep within working time limits and take proper rest between shifts. Many nurses use agency work for flexible extra hours."),
 ("Can I be nurse in charge on agency shifts?", "Yes, if you have the experience and the service books you for it. We tell you before the shift if you will be in charge, and the service should brief you on medication systems, escalation routes and who is on call before you start."),
 ("Is visa sponsorship available for nurses?", "No. We do not hold a sponsor licence, so we cannot sponsor visas for nurses or any other role. You need the right to work in the UK and current NMC registration before you register with us for agency nursing shifts."),
],
"/about-us/": [
 ("Where is Aviteus Healthcare based?", "Our office is Suite 5, 3rd Floor, Alpha House, 296 Kenton Road, Harrow, HA3 8DD, in north west London. We supply care services across England, Scotland, Wales and Northern Ireland. Please ring 020 3488 8172 before you visit, so we can make sure the right person is in."),
 ("When was Aviteus Healthcare founded?", "Aviteus Healthcare Ltd was incorporated on 15 April 2021 and is registered in England and Wales under company number 13337393. You can check our company record, officers and filing history for free on the Companies House register at any time."),
 ("How is Aviteus different from larger agencies?", "We ask about the people your service supports before choosing who to send, we tell you plainly when a shift is hard to fill, and we agree rates in writing before anyone starts. Our staffing line is answered by a person day and night, not an answering service."),
 ("Is Aviteus on any frameworks?", "Yes. Aviteus Healthcare is an approved supplier on the HealthTrust Europe and NHS Wales frameworks, which NHS and public sector buyers use to book agency staff on agreed terms. Ask us for the framework details your procurement team needs before you book."),
 ("What does Aviteus not do?", "We supply nurses and care staff for temporary and agency work. We do not supply doctors, therapists or social workers, and we do not currently offer permanent recruitment or visa sponsorship. If you need those services, we would rather tell you now than waste your time."),
],
"/contact-us/": [
 ("What is the quickest way to book staff?", "Phone 020 3488 8172. The line is answered by a person day and night, and we can start calling workers while we talk. For shifts next week or later, the online request form is just as good and gives you a written record of the booking."),
 ("Should I email or phone?", "Phone for anything urgent, especially staff needed today or tonight: 020 3488 8172 is answered 24 hours a day, including weekends and bank holidays. Email info@aviteushealthcare.co.uk for anything that can wait, such as invoices, compliance files or general questions about working with us."),
 ("How do I make a complaint?", "Email info@aviteushealthcare.co.uk with 'Complaint' in the subject, or choose 'Complaint or feedback' in the contact form. Tell us what happened, when, and what you would like us to do. Complaints about personal data are covered in our privacy notice, including your right to complain to the ICO."),
 ("How do I send a timesheet?", "Download the timesheet from our timesheets page, have it signed by the service at the end of each shift and send it to us as that page explains. We need signed timesheets to pay you on time and to invoice the service correctly."),
 ("Can I visit the office?", "Yes, but please ring 020 3488 8172 first so we can make sure the right person is in. We are in Suite 5 on the third floor of Alpha House, 296 Kenton Road, Harrow, HA3 8DD. Most visits are arranged in advance, by appointment."),
],
"/resources/agency-vs-bank-vs-permanent-staff/": [
 ("Is agency staff more expensive than bank staff?", "Usually, per hour, because an agency rate also covers recruitment, checks, training, insurance, an out-of-hours desk and its margin. Bank staff still cost you holiday pay, employer National Insurance, pension and your own admin time. Compare the full cost of each option, not only the hourly figure."),
 ("Can agency workers become permanent?", "Yes, if you and the worker agree. UK agency rules let the agency charge a transfer fee or require an extended hire period first, and the terms must be in your written client agreement. Check them before you offer a worker a permanent job."),
 ("What is the 12-week rule for agency workers?", "Under the Agency Workers Regulations 2010, after 12 calendar weeks in the same role with the same hirer, an agency worker is entitled to the same basic pay and working conditions as a comparable directly employed worker. Breaks between assignments can pause or reset the count."),
 ("How do I keep continuity with agency staff?", "Block book the same shifts in advance and ask for the same workers. Give each new worker a short, written induction and a named contact on shift. Familiar agency workers who know your residents give far better continuity than a new face every shift."),
],
"/resources/agency-staff-costs/": [
 ("What is the minimum an agency care worker can be paid?", "The National Living Wage for workers aged 21 and over is £12.71 an hour from 1 April 2026, and rises to £13.21 from April 2027. Agency workers must be paid at least the legal minimum for their age for every hour worked, including travel between assignments in some cases."),
 ("Why are agency nurses paid more than carers?", "Registered nurses need a degree-level qualification, NMC registration and revalidation every three years, and fewer of them are available for agency work. Nurse rates are higher at every agency for the same reason, and mental health and learning disability nurses are usually the hardest to find."),
 ("Is there a fee if we cancel a shift?", "That depends on the cancellation terms in your client agreement, which must be agreed in writing before the first shift. Read them before you book. Late cancellations are where most invoice disputes start, so agree a clear notice period with your agency."),
 ("How can we reduce agency spend?", "Book ahead, block book repeat gaps, give clear shift details so the first worker is the right one, and avoid late cancellations. Track which shifts you fill through agencies each month: repeat patterns are cheaper to plan for than to cover at short notice."),
],
"/resources/rgn-rmn-rnld-nurse-differences/": [
 ("Is an RGN the same as an adult nurse?", "Yes. RGN stands for Registered General Nurse, the older name still widely used in job adverts. The NMC now calls this field adult nursing. An RGN is trained to care for adults with physical health needs, in hospitals, nursing homes and the community."),
 ("Can an RGN work in mental health?", "An RGN can work in mental health settings in roles that match their competence, such as physical health care, but an RMN is trained specifically in mental health nursing. If the role needs mental health nursing skills, book an RMN rather than an RGN."),
 ("How do I check which field a nurse is registered in?", "Search the NMC register online by name or PIN. The entry shows the nurse's field of practice, such as adult, mental health or learning disabilities, and any conditions or restrictions on their practice. It is free and takes about a minute."),
 ("Which nurse does a nursing home need?", "Most nursing homes for older people need RGNs, because residents mainly have physical health needs. Homes with dementia or mental health units may also need RMNs, and services for people with learning disabilities may need RNLDs. Match the nurse to the residents and to your registration."),
],
"/resources/become-agency-healthcare-assistant/": [
 ("Can you be a healthcare assistant with no experience?", "Some employers train new HCAs from scratch, but most agency shifts need paid care experience, because you join teams at short notice. If you have none, start with a permanent or bank care job, complete the Care Certificate, then move into agency work once you have experience."),
 ("How much do agency healthcare assistants earn?", "Agency HCAs are paid by the hour, at a rate that varies with the setting, time, day and location. Pay can never be below the legal minimum wage, which is £12.71 an hour for workers aged 21 and over from 1 April 2026."),
 ("Do agency workers get holiday pay?", "Yes. Agency workers are entitled to paid holiday, 5.6 weeks a year for full-time work. For irregular hours, holiday builds up at 12.07% of the hours you work in each pay period, and your key information document explains how your agency handles it."),
 ("Can a healthcare assistant become a nurse?", "Yes. Many nurses started as HCAs. Routes include a nursing degree, a registered nurse degree apprenticeship or a nursing associate apprenticeship, often while you keep working. Experience as an HCA counts strongly in your favour when you apply for a place."),
],
}

# Sources cited on the new guides (shown on the page as a "Sources" list)
SOURCES = {
 "nlw": ("National Minimum Wage and National Living Wage rates (GOV.UK)", "https://www.gov.uk/national-minimum-wage-rates"),
 "nlw2027": ("Minimum wage rates for 2027 (GOV.UK)", "https://www.gov.uk/government/publications/minimum-wage-rates-for-2027"),
 "holiday": ("Holiday entitlement (GOV.UK)", "https://www.gov.uk/holiday-entitlement-rights"),
 "awr": ("The Agency Workers Regulations 2010 (legislation.gov.uk)", "https://www.legislation.gov.uk/uksi/2010/93/contents"),
 "conduct": ("The Conduct of Employment Agencies and Employment Businesses Regulations 2003", "https://www.legislation.gov.uk/uksi/2003/3319/contents"),
 "ea1973": ("Employment Agencies Act 1973, section 6 (legislation.gov.uk)", "https://www.legislation.gov.uk/ukpga/1973/35/section/6"),
 "ni": ("Rates and thresholds for employers 2025 to 2026 (GOV.UK)", "https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2025-to-2026"),
 "pension": ("Automatic enrolment: contributions (The Pensions Regulator)", "https://www.thepensionsregulator.gov.uk/en/employers/managing-a-scheme/automatic-enrolment-contributions"),
 "sfc": ("The state of the adult social care sector and workforce in England, 2025 (Skills for Care)", "https://www.skillsforcare.org.uk/Adult-Social-Care-Workforce-Data/workforceintelligence/Reports-and-visualisations/National-information/The-State-of-report.aspx"),
 "nmcreg": ("Search the NMC register (Nursing and Midwifery Council)", "https://www.nmc.org.uk/registration/search-the-register/"),
 "reval": ("Revalidation requirements (Nursing and Midwifery Council)", "https://www.nmc.org.uk/revalidation/requirements/"),
 "cqc18": ("Regulation 18: Staffing (CQC)", "https://www.cqc.org.uk/guidance-providers/regulations/regulation-18-staffing"),
 "cqc19": ("Regulation 19: Fit and proper persons employed (CQC)", "https://www.cqc.org.uk/guidance-providers/regulations/regulation-19-fit-proper-persons-employed"),
 "rtw": ("Check a job applicant's right to work (GOV.UK)", "https://www.gov.uk/check-job-applicant-right-to-work"),
 "dbs": ("DBS checks: eligibility guidance (GOV.UK)", "https://www.gov.uk/government/collections/dbs-eligibility-guidance"),
 "carecert": ("The Care Certificate (Skills for Care)", "https://www.skillsforcare.org.uk/Developing-your-workforce/Care-Certificate/Care-Certificate.aspx"),
}

# ----------------------------------------------------------------------------
# Hub and spoke. Pillars: /hire-staff/ (care providers), /candidates/ (care
# workers), /resources/ (guides). Each entry: (target, anchor text, reason).
# tools/apply_aeo.py writes these as a visible "Related reading" block.
H, W, G = "Pillar: care providers", "Pillar: care workers", "Pillar: guides"
RELATED = {
"/hire-staff/": [
 ("/resources/agency-staff-costs/", "What drives agency care staff costs", "Pillar to cost cluster"),
 ("/resources/agency-vs-bank-vs-permanent-staff/", "Agency vs bank vs permanent staff", "Pillar to comparison cluster"),
 ("/resources/checks-before-booking-agency-staff/", "Checks to make before booking agency staff", "Pillar to trust cluster"),
 ("/sectors/care-homes/", "Agency staff for care and nursing homes", "Pillar to sector page"),
 ("/sectors/supported-living/", "Support workers for supported living", "Pillar to sector page"),
 ("/sectors/mental-health/", "Staff for mental health services", "Pillar to sector page")],
"/hire-staff/emergency-cover/": [
 ("/hire-staff/", "All staffing services and what affects the price", H),
 ("/resources/plan-for-staff-shortages/", "Plan for sudden staff shortages", "Prevention for urgent buyers"),
 ("/hire-staff/temporary-staffing/", "Block book repeat gaps instead", "Cheaper alternative to urgent cover"),
 ("/resources/agency-staff-costs/", "Why short-notice shifts cost more", "Answers the price objection")],
"/hire-staff/temporary-staffing/": [
 ("/hire-staff/", "All staffing services", H),
 ("/resources/agency-vs-bank-vs-permanent-staff/", "Agency vs bank vs permanent staff compared", "Comparison query"),
 ("/resources/agency-staff-costs/", "What goes into an agency hourly rate", "Pricing query"),
 ("/hire-staff/emergency-cover/", "Need someone today instead?", "Sibling service")],
"/hire-staff/nursing-staff/": [
 ("/hire-staff/", "All staffing services", H),
 ("/resources/rgn-rmn-rnld-nurse-differences/", "RGN, RMN or RNLD: which nurse you need", "Definition cluster"),
 ("/resources/checks-before-booking-agency-staff/", "How to check an agency nurse before the shift", "Trust cluster"),
 ("/sectors/mental-health/", "Mental health services we staff", "Where RMNs work")],
"/sectors/care-homes/": [
 ("/hire-staff/", "All staffing services", H),
 ("/hire-staff/nursing-staff/", "Agency nurses for nursing homes", "Most-requested role in care homes"),
 ("/resources/checks-before-booking-agency-staff/", "Agency staff checklist for care managers", "Inspection readiness"),
 ("/resources/plan-for-staff-shortages/", "A one-page staff shortage plan", "Prevention")],
"/sectors/supported-living/": [
 ("/hire-staff/", "All staffing services", H),
 ("/resources/rgn-rmn-rnld-nurse-differences/", "When a service needs an RNLD nurse", "Definition cluster"),
 ("/hire-staff/temporary-staffing/", "Block booking to keep the same support workers", "Continuity"),
 ("/resources/checks-before-booking-agency-staff/", "Checks to make before an agency worker starts", "Trust cluster")],
"/sectors/mental-health/": [
 ("/hire-staff/", "All staffing services", H),
 ("/hire-staff/nursing-staff/", "Agency RMN nurses", "Role page for this sector"),
 ("/resources/rgn-rmn-rnld-nurse-differences/", "RMN vs RGN: what is the difference", "Definition cluster"),
 ("/resources/checks-before-booking-agency-staff/", "Checks to make before booking", "Trust cluster")],
"/compliance/": [
 ("/about-us/", "Who Aviteus Healthcare is", "Entity page"),
 ("/resources/checks-before-booking-agency-staff/", "What to check before booking agency staff", "Supporting guide"),
 ("/hire-staff/", "Our staffing services", H)],
"/about-us/": [
 ("/compliance/", "Our registrations and policies", "Trust evidence"),
 ("/hire-staff/", "Staffing services for care providers", H),
 ("/candidates/", "Agency care work with Aviteus", W),
 ("/contact-us/", "Contact details and directions", "NAP")],
"/contact-us/": [
 ("/about-us/", "About Aviteus Healthcare", "Entity page"),
 ("/request-staff/", "Request staff online", "Conversion"),
 ("/candidates/register/", "Register for care work", "Conversion"),
 ("/accessibility/", "Accessibility statement", "Trust page that otherwise has no in-content links")],
"/candidates/": [
 ("/jobs/", "The roles we recruit for", "Pillar to roles hub"),
 ("/resources/become-agency-healthcare-assistant/", "How to become an agency healthcare assistant", "How-to cluster"),
 ("/resources/agency-registration-documents/", "Documents you need to register", "Checklist cluster"),
 ("/candidates/register/", "Register with Aviteus", "Conversion")],
"/jobs/": [
 ("/candidates/", "Working with Aviteus: shifts, pay and support", W),
 ("/resources/become-agency-healthcare-assistant/", "How to become an agency healthcare assistant", "How-to cluster"),
 ("/resources/agency-registration-documents/", "Documents you need to register", "Checklist cluster")],
"/jobs/healthcare-assistant/": [
 ("/candidates/", "Working with Aviteus", W),
 ("/resources/become-agency-healthcare-assistant/", "Step-by-step: becoming an agency HCA", "How-to cluster"),
 ("/jobs/support-worker/", "Agency support worker shifts", "Sibling role"),
 ("/resources/agency-registration-documents/", "Documents to get ready", "Checklist cluster")],
"/jobs/support-worker/": [
 ("/candidates/", "Working with Aviteus", W),
 ("/resources/become-agency-healthcare-assistant/", "HCA vs support worker, and how to start", "Comparison inside how-to"),
 ("/jobs/healthcare-assistant/", "Agency healthcare assistant shifts", "Sibling role"),
 ("/resources/agency-registration-documents/", "Documents to get ready", "Checklist cluster")],
"/jobs/registered-nurse/": [
 ("/candidates/", "Working with Aviteus", W),
 ("/resources/rgn-rmn-rnld-nurse-differences/", "RGN, RMN and RNLD explained", "Definition cluster"),
 ("/resources/agency-registration-documents/", "Documents nurses need to register", "Checklist cluster")],
"/candidates/register/": [
 ("/resources/agency-registration-documents/", "Full list of documents to get ready", "Checklist cluster"),
 ("/resources/become-agency-healthcare-assistant/", "New to agency work? Start here", "How-to cluster"),
 ("/candidates/", "Working with Aviteus", W)],
"/resources/checks-before-booking-agency-staff/": [
 ("/resources/", "All guides", G),
 ("/resources/rgn-rmn-rnld-nurse-differences/", "Which nurse your service needs", "Sibling guide"),
 ("/compliance/", "Aviteus registrations and policies", "Brand trust page"),
 ("/hire-staff/", "Book agency staff", H)],
"/resources/plan-for-staff-shortages/": [
 ("/resources/", "All guides", G),
 ("/hire-staff/emergency-cover/", "Urgent same-day cover", "Service this guide prepares for"),
 ("/resources/agency-staff-costs/", "What agency cover costs", "Sibling guide"),
 ("/resources/agency-vs-bank-vs-permanent-staff/", "Agency vs bank vs permanent staff", "Sibling guide")],
"/resources/agency-registration-documents/": [
 ("/resources/", "All guides", G),
 ("/resources/become-agency-healthcare-assistant/", "How to become an agency HCA", "Sibling guide"),
 ("/candidates/register/", "Register with Aviteus", "Conversion"),
 ("/candidates/", "Working with Aviteus", W)],
"/resources/agency-vs-bank-vs-permanent-staff/": [
 ("/resources/", "All guides", G),
 ("/resources/agency-staff-costs/", "What agency staff cost", "Sibling guide"),
 ("/hire-staff/temporary-staffing/", "Temporary staffing and block booking", "Service page"),
 ("/hire-staff/", "All staffing services", H)],
"/resources/agency-staff-costs/": [
 ("/resources/", "All guides", G),
 ("/resources/agency-vs-bank-vs-permanent-staff/", "Agency vs bank vs permanent staff", "Sibling guide"),
 ("/hire-staff/", "What affects our prices", H),
 ("/hire-staff/temporary-staffing/", "Block booking to save on agency spend", "Service page")],
"/resources/rgn-rmn-rnld-nurse-differences/": [
 ("/resources/", "All guides", G),
 ("/hire-staff/nursing-staff/", "Book an RGN, RMN or RNLD nurse", "Service page"),
 ("/sectors/mental-health/", "Mental health services we staff", "Sector page"),
 ("/jobs/registered-nurse/", "Agency nursing shifts for nurses", "Worker-side page")],
"/resources/become-agency-healthcare-assistant/": [
 ("/resources/", "All guides", G),
 ("/jobs/healthcare-assistant/", "Agency healthcare assistant shifts", "Role page"),
 ("/resources/agency-registration-documents/", "Documents you need to register", "Sibling guide"),
 ("/candidates/register/", "Register with Aviteus", "Conversion")],
}

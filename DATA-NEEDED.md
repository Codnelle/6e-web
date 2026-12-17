# Data needed for the website

Everything on the site that is still a draft, a placeholder or a guess. For each item it says what's needed and who most likely has it. "Where" is the page and section the item appears in; "chat" means the website's chat assistant, which repeats some figures in its answers.

Mark each item **Confirmed** (with the final value), **Change to …** or **Remove**. Figures that can't be confirmed come off the site.

## What the call with Dan answered (15 Dec 2026)

From the presales walkthrough with Dan. Only what matters for the website. Revenue, deal stages, funding and internal issues from the call are left out on purpose.

**Changes the website needs**

- **Verticals: Dan says there are five.** Banking, data centres, multi-site retail, telecom tower sites and enterprise buildings. The site lists 8 industries (including healthcare, energy & utilities, industrial and transport) and has no telecom tower solution. ATMs belong under banking, and racks under data centres.
- **Protocols.** Dan named Modbus (RS-485 and TCP/IP), SNMP and BACnet/IP. The site claims "140+ protocols" and also names OPC UA and MQTT, so those still need confirming (2.1).
- **"Any OEM" needs a qualifier.** Integration needs the OEM's protocol documentation; 6th Energy won't reverse-engineer protocols. Suggested wording: "any device from any OEM with a documented protocol".
- **Platform structure.** Three core platforms: BMS, DCIM and Energy Management. Modules: ticketing, asset management, workflow automation, workforce management and battery health monitoring (BHMS). They all link up and can sit inside the core platforms. The site's application list (2.11) lacks ticketing, asset management, workflow and workforce management.
- **Two ways customers buy.** (1) Customers with hardware only get the full 6th Energy platform. (2) Customers that already have platforms, even from large players like Eaton or Schneider, add the modules they're missing. Examples: BHMS, which those players don't offer, or the **Next Generation Command and Control Centre (NGCC)**, a "dashboard of dashboards" that pulls 15–20 vendors' systems into one view. The site doesn't say this. It's a strong message: "Already have a BMS? Add what's missing."
- **Who builds what.** Hardware is designed and built in-house (R&D, production). ScaleData and the AI layer are developed by Pearl (Chennai), the group's platform company, and sold under the 6th Energy brand. The site says "Our own hardware, data platform and applications. Nothing stitched together." Rajan should confirm that wording is OK.
- **AI (Tryxi).** It's Pearl's AI layer and still "in the pipeline", so "in development" on the site is right. The spelling is still unconfirmed (2.9).
- **How a project runs** (new content for the discovery-call page or a "How we work" section): discovery call → site survey → solution design with expected ROI → technical presentation → proof of concept (POC) with agreed success criteria → installation and commissioning sign-off → handover to product delivery → 24x7 monitoring by the remote monitoring centre (RMC/NOC), or a dedicated project manager for large accounts. "Start with a POC" could be a call to action.
- **Banking detail for the banking solution.** A branch typically has about 16 cameras, plus about 4 in the gold loan section, which RBI norms require to have its own cameras, recorder and devices. Telecom tower sites have 1–4 cameras. Same hardware across verticals; the scale and the platform setup differ.
- **Logos.** Ask Sales which recurring banking customers would agree to show their logo (4.1). Don't name customers that are still at POC stage.

**Lessons from the old website**

- The old site's white-paper pages had open comment sections that filled with spam, once including explicit content. The new site has no comment sections. Its forms should get spam protection (a hidden "honeypot" field, or HubSpot's CAPTCHA).
- The newsletter was paused after a bug in the in-house system sent about 10,000 emails. Any newsletter sign-up on the new site should go through HubSpot, not the in-house system.
- Leads come almost only through Rajan's personal network today. Getting inbound leads from the website is the goal, which is why the HubSpot setup (8.1) matters.

**Still open after the call:** 2.6 (which business systems we integrate with), 2.7 (what we can control remotely), and all the numbers in sections 1 and 3.

## Figures in the Solutions explainer videos

The four animated explainers (data centres, retail, telecom, buildings) quote one deck figure each in their closing caption. If a figure changes, the video needs re-rendering (sources in `videos/source/explainers/`).

- Data centres: "99%+ infrastructure uptime" (3.7)
- Retail: "Up to 30% less energy used" (3.1)
- Telecom: "40–60% fewer field visits" (3.2)
- Buildings: "Alerts picked up in under a minute" (1.7)
- All five end on the film's closing shot: "45,000+ sites" (1.1) and "17 countries", which doesn't match the 18 in 1.4.

Store, tower and building names, times and readings in the videos (Store 112, TN-0412, 44 litres, PUE 1.52 and so on) are an illustrative story, not customer data.

## Insights (blog) and case studies

- **Insights** (`insights/`, 7 articles) are general guides written for search and AI answers. They repeat only figures already on the site: up to 30% energy (3.1), 40–60% fewer field visits (3.2), under 1 minute acknowledgement (1.7), 3,000+ bank branches (3.5) and about 16 cameras per branch (from the call with Dan). Edit `content/content.py` and run `python3 content/build.py` to rebuild.
- **Case studies** (`case-studies/`, 5 pages) are **illustrative placeholders**. The organisations, numbers and stories are made up, each page says so in a banner, and the pages are set to noindex. Replace them with approved case studies (4.3) before launch.

## 1. Company numbers (homepage "UNiLENZ in numbers" and elsewhere)

Source today: 6E introduction deck v23.0. Owner: Ops / Strategy.

| # | Claim on the site | Where | Question | Owner | Status |
|---|---|---|---|---|---|
| 1.1 | 45,000+ sites deployed | Numbers strip, chat | Still current? "Sites" or "locations"? | Ops, Strategy | |
| 1.2 | 500,000+ sensors connected | Numbers strip, How it works (Sense), chat | Still current? | Ops | |
| 1.3 | 400+ end customers | Numbers strip, chat | Still current? Do we count end customers or contracts? | Sales | |
| 1.4 | 18 countries; 4 continents | Numbers strip, Global presence, chat | Confirm. The site also lists the 18 countries (1.5) | Ops | |
| 1.5 | Country list: India, Nepal, Maldives, Myanmar, Thailand, Indonesia, Philippines, South Korea, Iraq, Kuwait, Qatar, Oman, Algeria, Tunisia, Kenya, Congo, Liberia, Lesotho | Global presence | Correct and complete? Any we shouldn't name? | Ops | |
| 1.6 | 22+ years running mission-critical operations | Global presence, Company menu | The deck says 22+ in one place and 15+ in another. Which is it? | Strategy | |
| 1.7 | Under 1 minute average alert acknowledgement, 24x7 | Numbers strip, How it works (Execute), stack diagram, Portfolio, chat | Is this an average, and measured over what period? | Ravi Kumar | |
| 1.8 | "Alarm picked up in 38s" | Command centre sample feed | It's labelled illustrative. OK as an example, or change it? | Ravi Kumar | |

## 2. Product facts

Owner: Product (Dan for integration and remote-control claims).

| # | Claim on the site | Where | Question | Owner | Status |
|---|---|---|---|---|---|
| 2.1 | 140+ protocols (BACnet, Modbus, OPC UA, SNMP, MQTT…) | How it works, Portfolio, chat | Confirm the count and the named protocols | Product | Dan named Modbus RS-485/TCP, SNMP, BACnet/IP. 140+, OPC UA and MQTT unconfirmed |
| 2.2 | 50B+ data points a month | Portfolio (ScaleData) | Confirm | Product | |
| 2.3 | 20+ sensor types, 8 camera types incl. thermal, 7 gateway variants | Portfolio (Devices) | Confirm the counts | Product | |
| 2.4 | SCALE X connects over Wi-Fi, cellular, LoRa, Ethernet; decides locally if the connection drops | Portfolio, How it works | Confirm | Product | |
| 2.5 | ScaleData runs on private cloud, public cloud or on-premises; "you own your data"; role-based access, audit trails | Portfolio, chat | Confirm. Any certifications (ISO 27001, SOC 2) we can name? | Product, IT security | |
| 2.6 | Live data joins with business systems (ERP etc.) "in real time" | Hero sub-heading, How it works, CIO row, chat | What exactly do we integrate with today? | Dan | Call covered OEM devices and third-party platforms, not business systems (ERP). Still open |
| 2.7 | What we control remotely ("remote control", "resolved remotely", "autonomous HVAC control", "remote load cut-off") | How it works, Solutions, sample feed | Which equipment can we really control remotely? | Dan | Not covered on 15 Dec call |
| 2.8 | Acts "before a fault stops business" | Hero, How it works, Command centre | OK to promise this? | Ravi Kumar | |
| 2.9 | Tryxi (AI engine), "in development" | Menu, How it works, Portfolio, chat | Spelled "Tryxi" or "Tricksy"? OK to show while it's in development? | Product | **Removed from the site** at the user's request. Spelling still open if it comes back |
| 2.10 | Vendor neutral, works with any OEM, brownfield and greenfield, no rip-and-replace | How it works, chat | Confirm | Product | Yes, but only with the OEM's protocol documentation. Reword |
| 2.11 | List of applications: BMS, EMS, DCIM, HVAC & cooling AI, battery health, power quality, fire & life safety, access control, CCTV analytics, solar & BESS, EV charging, ESG | Portfolio | Correct and complete? | Product | Add ticketing, asset management, workflow automation, workforce management, NGCC. Core = BMS, DCIM, EMS |

## 3. Results and impact figures

Owner: CFO's team. Each needs a source (which customers, what period, how it was measured).

| # | Claim on the site | Where | Owner | Status |
|---|---|---|---|---|
| 3.1 | Up to 30% reduction in energy consumption | Measurable impact, chat | CFO's team | |
| 3.2 | 40–60% fewer field visits | Measurable impact, chat | CFO's team | |
| 3.3 | 35% fewer service calls through predictive maintenance | Measurable impact | CFO's team | |
| 3.4 | 99% alert accuracy through multimodal sensor fusion | Measurable impact | Product | |
| 3.5 | 3,000+ bank branches with autonomous HVAC control | Measurable impact | Sales, Ops | |
| 3.6 | 500+ potential fire incidents flagged early | Measurable impact | Ops | |
| 3.7 | 99%+ infrastructure uptime | Command centre | CFO's team | |
| 3.8 | 10–20% lower operating costs | Command centre | CFO's team | |
| 3.9 | 30–50% faster resolution | Command centre | CFO's team | |
| 3.10 | Not on the site yet: 30% energy, 99.5% power, ₹643 Cr | (none yet) | CFO's team: add only once each is explained | |

## 4. Customers and proof

Owner: Sales / Marketing.

| # | What's needed | Where | Today | Status |
|---|---|---|---|---|
| 4.1 | Customer logos we have permission to show (5 or more), as SVG or PNG files | Customers ("Trusted by teams that run at scale") | 5 empty placeholder boxes | |
| 4.2 | 3 real testimonials: quote, person's name or title, company type, and one result each | Customers | Demo quotes marked "Demo content" (e.g. "38% fewer site visits", "2x faster response") | |
| 4.3 | Case studies, written or video (optional) | Customers, Resources | None. The chat says "being added" | |
| 4.4 | Confirm the industries we serve: Data centres, Commercial buildings, Industrial & manufacturing, Energy & utilities, Infrastructure & transport, Telecom, Healthcare, Retail & banking | "Built for businesses that run on locations" strip, chat | From the deck; needs a check | Done: the strip now shows Dan's five verticals |
| 4.5 | Confirm the 8 solutions are the ones to lead with (Data centres; Banks & retail; Smart buildings; Airports; Solar/BESS/DG; Chillers; ESG; Retail energy) | Solutions | From the deck | Done: Solutions rebuilt as Dan's five verticals (Banking & ATMs, Data centres, Multi-site retail, Telecom tower sites, Enterprise buildings) |

## 5. Videos and images

Owner: Marketing. Each video: MP4, ideally 30–120 s, plus a still image for the thumbnail.

| # | Video slot | Where | Status |
|---|---|---|---|
| 5.1 | "UNiLENZ in two minutes" | Platform menu | |
| 5.2–5.6 | Portfolio tour (5): Devices · SCALE X · ScaleData · Applications · 24x7 command centre (Tryxi removed) | Portfolio tour | |
| 5.8–5.15 | Solutions (8): Data centres · Banks & retail · Smart buildings · Airports · Solar/BESS/DG · Chillers · ESG · Retail store energy | Solutions | |
| 5.16 | Hero video: done (original animation). Swap for real footage later if you want | Hero | Done |
| 5.17 | Photos (optional): command centre, team, devices, sites | Anywhere | None on the site today |

## 6. Brand

| # | What's needed | Today | Owner | Status |
|---|---|---|---|---|
| 6.1 | Final logo files (SVG) for UNiLENZ and 6th Energy | A placeholder icon drawn in code | Marketing | |
| 6.2 | Brand colours and font | Navy, mint green and Titillium Web are placeholders | Marketing | |
| 6.3 | Favicon (browser-tab icon) | None | Marketing | |
| 6.4 | Share image and description for LinkedIn/WhatsApp previews | None. Suggested cover line: "Cost, uptime and risk of your operations, in real time." | Marketing | |
| 6.5 | Headline and sub-heading sign-off; "platform" or "system" in the sub-heading | Headline 1 with "platform" is live | Leadership | |

## 7. Company and contact details

| # | What's needed | Where | Today | Status |
|---|---|---|---|---|
| 7.1 | Contact email for enquiries | Footer (all pages), form error messages | hello@6thenergy.com (placeholder) | |
| 7.2 | Phone number, office address(es) (optional) | Footer / Contact | None | |
| 7.3 | LinkedIn page URL (and any other social links) | Footer | Link goes nowhere | |
| 7.4 | About 6th Energy: short story, leadership, offices | Company menu, footer | Points to "Global presence" | |
| 7.5 | Careers: a page or link to your jobs site | Company menu, footer | Link goes nowhere | |
| 7.6 | Customer "Login" URL | Header | Link goes nowhere | |
| 7.7 | Privacy policy and legal/terms pages (text from Legal) | Footer, all forms, popup | Missing | |
| 7.8 | Company legal name for the copyright line | Footer | "© 6th Energy" | |

## 8. Lead capture and booking

| # | What's needed | Today | Owner | Status |
|---|---|---|---|---|
| 8.1 | HubSpot portal ID and form ID | Code ready; IDs not set (see HUBSPOT-SETUP.md) | Marketing ops | |
| 8.2 | Who receives new leads, and how fast we follow up | Not set | Sales | |
| 8.3 | Real calendar for discovery calls (HubSpot Meetings, Calendly or Cal.com link) | Fake slots (weekdays 10:00–17:00 IST) | Sales | |
| 8.4 | Review the 7 PDF downloads (drafts written from the deck, no statistics), or supply designed versions | Draft PDFs in `downloads/` | Marketing, Product | |
| 8.5 | Approve the Multi-Site Audit Playbook's scoring bands (my own framework, not from the deck) | Draft | Product | |
| 8.6 | Popup timing and the announcement bar: keep? | Opens from the bar at the top | Marketing | |
| 8.7 | Cookie notice wording (needed if HubSpot tracking or analytics are turned on) | None | Legal | |

## 9. Going live

| # | What's needed | Owner | Status |
|---|---|---|---|
| 9.1 | Web address: the main domain (6thenergy.com) or a subdomain (e.g. unilenz.6thenergy.com)? | Leadership, IT | |
| 9.2 | Hosting: who will host it (e.g. Netlify, Vercel, Cloudflare Pages, GitHub Pages) and who manages DNS | IT | |
| 9.3 | Website analytics: which tool (GA4, HubSpot, Plausible)? | Marketing | |

Once confirmed, the "Figures are draft and pending verification" notes and the `TODO before launch` comments come off the site.

## Customer logos (marquee)
The 16 logos in `logos/` were traced from the customer slide (p-003) of the Schneider Electric deck. These are end customers served through Schneider Electric. Before launch: confirm we may name them, and replace the traces with official vector files from each brand.

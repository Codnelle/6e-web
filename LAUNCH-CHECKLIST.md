# UNiLENZ website: launch checklist

Source: UNiLENZ positioning 1.1, page 12 ("Check before launch") and page 13 ("What we need from you").

## Claims to verify before launch

| # | Claim | Owner | Where it appears in `index.html` | Status |
|---|-------|-------|----------------------------------|--------|
| 1 | 45,000+ locations | Ops, Strategy | Numbers strip, "Locations connected" (`data-count="45000"`) | [ ] |
| 2 | 22 years | Ops, Strategy | Numbers strip, "Running physical operations" (`data-count="22"`) | [ ] |
| 3 | Under 1 min alarm pickup | Ravi Kumar | Numbers strip (`<` + `data-count="1"`); also the "38s" line in the sample feed | [ ] |
| 4 | Acts before a fault stops business | Ravi Kumar | Hero sub-heading; "Act" step; command centre section | [ ] |
| 5 | What we control remotely | Dan | Not stated on page yet; sample feed says "resolved remotely" and must be checked | [ ] |
| 6 | Live data join with business systems | Dan | Hero sub-heading ("into your business data in real time"); "Connect" step; CIO row | [ ] |
| 7 | 30% energy, 99.5% power, ₹643 Cr | CFO's team | Not on the page. Add only once each figure's meaning is confirmed | [ ] |
| 8 | Customer logos | Sales | Logo row (5 dashed placeholders) | [ ] |

## Added from the 6E introduction deck (v23.0), all pending sign-off

- [ ] 45,000+ sites, 500,000+ sensors, 400+ customers, 18 countries (numbers strip, presence section)
- [ ] 50B+ data points a month, 140+ protocols (stack section)
- [ ] Up to 30% energy, 40-60% fewer field visits, 35% fewer service calls, 99% alert accuracy, 3,000+ bank branches, 500+ fire incidents (impact section)
- [ ] 99%+ uptime, 10-20% lower operating costs, 30-50% faster resolution (command centre; from the customer benefits page)
- [ ] Tryxi is spelled "Tryxi" on most pages and "Tricksy" on one; confirm the name. Marked "In development" on the site
- [ ] 22+ years in the deck vs 15+ years in mission-critical operations; the site says 22+ years

## Decisions from the PDF (page 13)

- [ ] Yes to headline 1 with the new sub-heading (live on the page now)
- [ ] "Platform" or "system" in the sub-heading (page uses "platform")
- [ ] Yes to the LinkedIn line and cover: "Cost, uptime and risk of your operations, in real time."
- [ ] Owners named for number sign-off and customer logos

## Site clean-up before going live

- [ ] Remove the "Figures are draft and pending verification" footnote once all numbers are signed off
- [ ] Remove the `TODO before launch` HTML comments
- [ ] Replace the guessed industry list (Retail, Quick-service restaurants, Banking & ATMs, Logistics, Telecom, Healthcare, Manufacturing, Hospitality)
- [ ] Replace `hello@6thenergy.com` with the real contact address
- [x] Connect the demo form to a real backend or CRM (HubSpot, see above)
- [ ] Add About, Careers, LinkedIn, Legal and Privacy links
- [ ] Add real photography or video for the hero, if wanted
- [ ] Final logo and brand colours (the mint and navy palette is a placeholder)

## Product videos (placeholders on the site)

To drop a video in, add `data-src="videos/name.mp4"` (and optional `data-poster`) to the matching `.vph` element in `index.html`. It swaps automatically.

- [ ] Portfolio tour (6): devices, SCALE X, ScaleData, Tryxi (in development), UNiLENZ applications, 24x7 command centre
- [ ] Solutions (8): data centres/MSCs/exchanges, banks and multi-site retail, smart buildings, airports and tenant energy, solar-BESS-DG, chiller optimisation, sustainability and ESG, retail store energy

## Discovery calls, lead magnets, testimonials

- [ ] Discovery call page (`discovery-call.html`): availability is placeholder. Connect a real calendar (Calendly, Cal.com, Google Calendar) before launch
- [x] Forms connected to HubSpot via `leads.js` (demo form, bookings, downloads, popup)
- [ ] Add your HubSpot `portalId` and `formId` to `leads.js` (steps in `HUBSPOT-SETUP.md`). Until then leads are only saved in the visitor's own browser
- [ ] Send one test lead from each form and check it arrives in HubSpot
- [ ] Lead magnets: 6 draft PDFs are in `downloads/`, written from the 6E deck with no statistics. Have Marketing and Product review the copy, and swap in real designed versions if you have them
- [ ] Testimonials (homepage): replace the placeholder quotes with real, approved customer quotes and results. Add a customer story video
- [ ] Add a privacy policy link to the forms (they say "agree to be contacted")

## Flagship lead magnet: Multi-Site Audit Playbook

- [ ] Review `downloads/unilenz-site-audit-playbook.pdf` (8 pages, my draft: scorecard, baseline, on-site checklist, 30-60-90 plan). The scoring bands are my own framework, not from the 6E deck
- [ ] Popup (`popup.js`) opens once per visitor after 45 s, at 60% scroll, or on exit intent. Confirm those timings are right for you
- [ ] Add a privacy policy link in the popup and forms

## Hero video
- [x] `videos/hero.mp4` replaced with AI-generated cinematic footage of the 6E portfolio (Higgsfield): bank branch and ATM, data centre, telecom tower site, rooftop HVAC, IoT gateway, 24x7 command centre. 16.8 s seamless loop, 5.9 MB. Details in `videos/source/README.md`.
- [ ] Optional: swap in real footage of 6th Energy sites later (same file name, no code change).

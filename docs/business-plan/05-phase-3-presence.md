# Phase 3 — Presence (Public Website + Demo Showcase)

**Milestone (exit criteria):** public website live with 2+ case studies, 3 named offers, and the Phase 0 demo portfolio packaged for public, unattended use.

## Objective

Turn the proof (Phase 2 case studies) and the portfolio (Phase 0 demos) into a public credibility machine. Because the demos already exist, this phase is about **packaging, not building**: a marketing site around them, public-hardening the demos, and wiring everything to capture leads. The differentiating idea stands: a prospect doesn't read that AI can answer their missed calls — they text a number and watch it happen.

## Entry Criteria

- Phase 2 complete: 2+ case studies with numbers, playbooks written, at least one paying retainer client.
- **Do not start this phase early.** A website without case studies is a brochure; every week spent on it before proof exists is a week stolen from proof.

## The Website

**Positioning:** niche-first. The headline speaks to the locked niche ("AI that answers when your hands are full" beats "AI solutions for business"). A general small-business layer can wrap it later (Phase 5).

**Site structure:**
1. **Home** — niche headline, the strongest case-study number above the fold, 3 offers, demo call-to-action
2. **Offers** (one page each) — problem in the owner's words, what's included, fixed price, ROI story, case study, FAQ
3. **Live demos** — the showcase (below)
4. **Case studies** — the Phase 2 write-ups
5. **About** — who you are, why trust you (SMBs buy the person)
6. **Contact / book a call** — with the booking + instant-response automation you sell (drink your own champagne; the buying experience *is* a demo)

**Build note:** by now the web skills exist (Demo 1) — the marketing site is a straightforward build in the same stack, and it *is* a portfolio piece for the "Website That Works" offer. Still: engineering effort goes into demo hardening, not brochure polish.

## Packaging the Demo Portfolio for Public Use

The four Phase 0 demos were built for supervised show-and-tell. Public and unattended is a different bar:

1. **Missed-call text-back line** — the flagship. "Call this number. We won't pick up. Watch what happens." Needs: per-caller rate limits, monthly telephony/LLM budget caps with alerts, abuse filtering.
2. **Booking chat widget** — live on the fictional-business demo site, taking real test bookings. Needs: prompt-injection resistance check, per-IP rate limits, graceful out-of-scope refusals.
3. **Before/after website** — publish both versions with a comparison walkthrough.
4. **Content engine** — upload a photo → get posts; enter a business type → get a newsletter (the productized pipeline from this repo). Needs: input validation, output moderation, usage caps.

Cross-cutting rules:
- Fictional businesses only — never demo with a real client's data.
- Every demo page follows one format: *the pain → try it yourself → what it costs to have this → case study link* — and ends in a lead-capture moment ("want this for your business?").
- Update each demo's skin/content to the locked niche if Phase 1 changed it.
- **Video walkthroughs alongside live demos:** some owners won't click around; a 90-second "watch what happens when you call" video captures them. Cheap to make now that the demos exist.

## Lead Capture & Measurement

- One call-to-action everywhere: book a 15-minute call (via the booking system you sell).
- Capture: analytics on demo usage (which demos get tried → which offers to lead with), source tracking on every lead.
- A simple CRM record from day one — even a sheet — so Phase 4 has data.

## What We Build Together (in this repo)

- The marketing site (copy drafted from offer one-pagers and case studies)
- Demo hardening: rate limiting, budget caps, abuse filtering, uptime checks (workflows describe how each demo runs and gets tested; `tools/` scripts do the work)
- Demo usage analytics reporting

## Output / Exit Criteria

- [ ] Website live on a real domain with offers, case studies, about, booking
- [ ] All four demos public, rate-limited, capped, capturing leads
- [ ] The buying experience itself uses the automations being sold
- [ ] Analytics + lead tracking in place
- [ ] A monthly test-every-demo ritual documented as a workflow

## Perspectives to Pressure-Test

- **The demos are the moat — maintain them like a product.** A broken public demo is worse than no demo. Uptime checks and the monthly test ritual are not optional.
- **Public demos are a cost and abuse surface.** Telephony and LLM APIs behind an open webpage will be found by bots and pranksters. Caps and alerts before launch, not after the first surprise bill.
- **Don't gold-plate.** The demos already work; resist the rebuild urge. Ship the packaging, then iterate based on which demos leads actually use.
- **SEO is a slow game — treat it as a bonus, not a plan.** The site converts warm traffic (from Phase 4 outreach and referrals); expecting Google to deliver strangers in month one is fantasy.

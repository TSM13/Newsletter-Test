# Phase 2 — Presence (Website + Working Demos)

**Milestone (exit criteria):** public website live with 2+ case studies, 3 named offers, and at least 2 interactive demos a prospect can actually try.

## Objective

Turn the Phase 1 proof into a credibility machine. The differentiating idea — the one most competitors won't do — is **working demos**: a prospect doesn't read that AI can answer their missed calls, they text a number and watch it happen. This phase is where this repo starts growing real product code.

## Entry Criteria

- Phase 1 complete: 2+ case studies with numbers, playbooks written, at least one paying retainer client.
- **Do not start this phase early.** A website without case studies is a brochure; every week spent on it before proof exists is a week stolen from proof.

## The Website

**Positioning:** niche-first. The headline speaks to the locked niche ("AI that answers when your hands are full" beats "AI solutions for business"). A general small-business layer can wrap it later (Phase 4).

**Site structure:**
1. **Home** — niche headline, the strongest case-study number above the fold, 3 offers, demo call-to-action
2. **Offers** (one page each) — problem in the owner's words, what's included, fixed price, ROI story, case study, FAQ
3. **Live demos** — the showcase (below)
4. **Case studies** — the Phase 1 write-ups
5. **About** — who you are, why trust you (SMBs buy the person)
6. **Contact / book a call** — with the booking + instant-response automation you sell (drink your own champagne; the buying experience *is* a demo)

**Build vs buy:** the marketing site itself can be simple and fast to ship (any modern stack or even a quality site builder). Engineering effort goes into the demos, not the brochure. Custom-code the site only if it doubles as a portfolio piece for the "Website That Works" offer.

## The Demo Showcase

Build in order of impact (from `01-use-case-library.md`, Demo = ★★★):

1. **Missed-call text-back — live line.** A real phone number on the site: "Call this number. We won't pick up. Watch what happens." Highest-impact demo; viscerally sells the flagship offer.
2. **Booking chat widget** — embedded on the site, trained on a fictional business ("Riverside Plumbing"), taking real test bookings.
3. **Fictional-business before/after website** — a deliberately dated "before" site and the AI-rebuilt "after," with booking and chat live on the after version. Sells the website offer and doubles as the sandbox for every other demo.
4. **Social content engine** — upload a job photo, get a month of drafted posts back.
5. **Client newsletter** — this repo's existing `tools/` + `workflows/generate_newsletter.md` pipeline, productized as a demo: enter a business type, receive a drafted newsletter.

Each demo page follows one format: *the pain → try it yourself → what it costs to have this → case study link.*

**Demo infrastructure notes:**
- Fictional businesses only — never demo with a real client's data.
- Rate-limit and cap everything (per-IP and monthly budget caps on telephony and LLM APIs) — public demos with API keys behind them are a cost and abuse surface.
- Every demo ends in a lead-capture moment ("want this for your business?").

## Lead Capture & Measurement

- One call-to-action everywhere: book a 15-minute call (via the booking system you sell).
- Capture: analytics on demo usage (which demos get tried → which offers to lead with), source tracking on every lead.
- A simple CRM record from day one — even a sheet — so Phase 3 has data.

## What We Build Together (in this repo)

- Demo applications (each demo is a small self-contained app; the WAT pattern applies — workflows describe how each demo runs, `tools/` scripts do the work)
- Site copy drafted from the offer one-pagers and case studies
- Demo usage analytics reporting

## Output / Exit Criteria

- [ ] Website live on a real domain with offers, case studies, about, booking
- [ ] 2+ interactive demos live, rate-limited, capturing leads
- [ ] The buying experience itself uses the automations being sold
- [ ] Analytics + lead tracking in place
- [ ] All demo code in this repo with workflows documenting operation

## Perspectives to Pressure-Test

- **The demos are the moat — maintain them like a product.** A broken demo is worse than no demo. Uptime checks and a monthly test-every-demo ritual go in a workflow.
- **Don't gold-plate.** Two excellent demos beat five mediocre ones. Ship the missed-call line and the booking chat, then iterate based on which demos leads actually use.
- **SEO is a slow game — treat it as a bonus, not a plan.** The site converts warm traffic (from Phase 3 outreach and referrals); expecting Google to deliver strangers in month one is fantasy.
- **Consider video walkthroughs alongside live demos.** Some owners won't click around; a 90-second "watch what happens when you call" video captures them. Cheap to make once the demos exist.

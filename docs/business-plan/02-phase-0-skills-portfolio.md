# Phase 0 — Skills & Portfolio

**Milestone (exit criteria):** 4 working demos built, each shown to at least 2 real people, plus a learning log of what was mastered. This phase is where the founder becomes the builder the business claims to be.

## Objective

Build the technical skills (sites, automations, AI integration) by building the actual portfolio — working examples of AI use cases that will later anchor the website, the sales conversations, and the delivery playbooks. Nothing built here is throwaway: every demo becomes a Phase 1 validation prop, then a Phase 3 public showcase piece, then the seed of a delivery playbook.

**Why building comes first (the founder's call, and the logic that makes it sound):** for a builder, "can I show you something I made?" is a far easier customer conversation than a cold interview. The portfolio doesn't postpone the sales problem — it *is* the answer to it. But that only holds if the demos actually get shown to people, which is why "shown to 2 real people" is baked into every demo's done-definition.

## Entry Criteria

- None. This starts now.

## The Guardrails (non-negotiable)

The known failure mode of builder-first: skill-building becomes permanent procrastination from customer contact. Three rules prevent it:

1. **Every demo has a hard time-box.** When time is up, it ships as-is. Polish happens later, if a customer reaction justifies it. Suggested boxes below assume part-time effort — scale to your real capacity, but *set the box before starting and honor it.*
2. **"Done" includes showing it.** A demo is not complete until 2 real people (any business owner, or adjacent — an office manager, a friend who runs anything) have seen it and reacted. Reactions go in the learning log.
3. **Four demos, then stop building.** The urge to add "just one more demo" before talking to strangers is the trap. Phase 1 starts when demo 4 ships, ready or not.

## The Demo Sequence

Ordered by learning value (each builds on the last) and sales impact. All four use the same fictional business — suggested: **"Riverside Plumbing"** (home-services default; trivially re-skinnable if Phase 1 locks a different niche).

### Demo 1 — Website rebuild, before & after
- **What:** A deliberately dated "before" site for Riverside Plumbing, and a modern, fast, conversion-focused "after" — clear services, prominent phone/booking, reviews, service-area pages.
- **Learning goals:** Modern web stack fundamentals, hosting/deployment, responsive design, basic conversion principles (calls-to-action, page speed, mobile-first).
- **Suggested stack:** A modern framework you'll reuse (e.g., Next.js or Astro) deployed on a free tier (Vercel/Netlify/Cloudflare Pages). Build the "after" by hand — this is the skill being acquired; use AI as your pair-programmer throughout (that's also the skill).
- **Time-box:** 3 weeks.
- **Done when:** Both versions live on real URLs; loads fast on a phone; 2 people have seen the before/after and reacted.
- **Later becomes:** The sandbox every other demo plugs into; the flagship prop for the "Website That Works" offer.

### Demo 2 — Booking chat widget
- **What:** A chat widget on the Riverside site, trained on its services/pricing/hours, that answers questions and captures a booking request (name, job, preferred time) into a simple store or email.
- **Learning goals:** First real AI integration — LLM API calls, system prompts and guardrails, retrieval over business info, capturing structured data from conversation, cost control (caps, rate limits).
- **Suggested stack:** Direct Claude API integration (small serverless function + embeddable widget). Building it raw once teaches what no-code chat tools hide; evaluate those tools afterward from knowledge.
- **Time-box:** 3 weeks.
- **Done when:** A stranger can ask it plumbing questions and book a fake appointment end-to-end; it refuses out-of-scope requests gracefully; 2 real reactions logged.
- **Later becomes:** The "Never Miss a Job" offer's web component; the live widget on the Phase 3 public site.

### Demo 3 — Missed-call text-back (the flagship)
- **What:** A real phone number for Riverside Plumbing. Call it, nobody answers, and within seconds you get an SMS that engages you, captures the job details, and offers a booking. The single most visceral demo in the portfolio.
- **Learning goals:** Telephony APIs (Twilio or similar), webhooks, SMS conversation flows driven by an LLM, connecting conversation output to the Demo 2 booking flow.
- **Suggested stack:** Twilio (number + SMS + missed-call webhook) → serverless function → Claude API → booking store. Budget note: this is the first demo with meaningful running costs (number rental + usage) — put spend caps on everything.
- **Time-box:** 3 weeks.
- **Done when:** Anyone can call the number from their own phone and experience the full loop; 2 real reactions logged (watch their faces on this one — that reaction is the business case).
- **Later becomes:** The centerpiece sales prop for Phase 1 interviews and the flagship offer's core delivery playbook.

### Demo 4 — Content engine
- **What:** Two connected pieces: (a) upload a job photo or a two-line job description, get back a week of social posts in the business's voice; (b) a productized client newsletter — enter a business type and a few details, receive a drafted monthly newsletter.
- **Learning goals:** Prompt engineering for voice/brand consistency, image-input models, turning an existing pipeline into a self-serve product.
- **Suggested stack:** Part (b) reuses this repo's existing newsletter pipeline (`workflows/generate_newsletter.md`, `tools/generate_newsletter_content.py`, `tools/build_newsletter_html.py`) — wrap it in a simple input form. Part (a) is a new small tool following the same WAT pattern.
- **Time-box:** 2 weeks (shorter — it stands on existing code and Demo 1–3 skills).
- **Done when:** Both pieces produce output a real business could actually post/send with light edits; 2 real reactions logged.
- **Later becomes:** The "Reputation Engine" offer's content half; proof that offers can be productized, not just delivered by hand.

## The Learning Log

Keep a running log (add entries to `refinement-log.md` or a `learning-log.md` here): per demo — what was learned, what was harder than expected, what each of the 2 viewers said, and what you'd charge for it now that you know what it takes. That last question quietly builds the pricing intuition Phase 1 needs.

## What We Build Together (in this repo)

- All four demos live here (each as a small self-contained app; the WAT pattern applies — a workflow doc describing how each demo runs, `tools/` scripts where automatable)
- The learning log
- Updates to `01-use-case-library.md` as building reveals real effort levels (correct the Effort column with experience)

## Output / Exit Criteria

- [ ] Demo 1: before/after website live on real URLs
- [ ] Demo 2: booking chat working end-to-end on the demo site
- [ ] Demo 3: live missed-call text-back line anyone can call
- [ ] Demo 4: content engine producing usable social posts + newsletters
- [ ] Each demo shown to 2+ real people, reactions logged
- [ ] Learning log complete; use-case library effort ratings corrected
- [ ] **Phase 1 (validation interviews) scheduled to begin — demos in hand**

## Perspectives to Pressure-Test

- **The time-boxes are the plan.** Slipping one deadline is life; slipping three is the failure mode arriving on schedule. If a demo isn't done at its box, ship what exists and log why.
- **Showing beats perfecting.** A rough demo shown to a plumber teaches more than a polished demo shown to no one. The 2-viewer rule exists because the reactions are the real curriculum.
- **Watch the "one more demo" urge at the end.** The portfolio's purpose is conversations, not completeness. Demo 5 ideas go in the use-case library for later.
- **Skills compound across demos by design** — web (1) → AI integration (2) → telephony/automation (3) → productization (4). Resist reordering; each depends on the last.
- **Budget reality check:** Demos 1–2 cost nearly nothing; Demo 3 introduces real (small) monthly costs. Caps and alerts on every API from day one — that discipline is itself a skill clients will pay for.

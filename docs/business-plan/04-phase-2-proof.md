# Phase 2 — Proof

**Milestone (exit criteria):** 2–3 completed pilots, at least 2 written case studies with real numbers, and a documented delivery playbook for each offer piloted.

## Objective

Prove you can deliver the offers repeatably and capture the evidence (case studies) and the method (playbooks) that everything downstream — the public site, sales — is built from. Delivery is faster than it would have been: the Phase 0 demos are already working prototypes of most offer components. A pilot that makes a client happy but produces no playbook and no case study is a failed pilot.

## Entry Criteria

- Phase 1 complete: niche locked, 3 offers defined, 2+ pilot candidates identified.

## What You Do

### 1. Structure the pilots

- **2–3 pilots maximum.** More spreads you thin; fewer proves nothing about repeatability.
- **Free or heavily discounted — but never casual.** Recommended: charge a small amount (e.g., $250–500) so the client is invested, in exchange for a written agreement covering: defined scope (one offer, as spec'd), measurement access (they share the numbers), a testimonial + case-study rights if targets are met, and a defined end date.
- **Pick pilots that look like the businesses you want more of.** A pilot with an unusual snowflake business produces a playbook that transfers nowhere.

### 2. Instrument before you implement

The case study is only as good as the baseline. Before switching anything on, capture 2–4 weeks of: missed-call counts, response times, no-show rates, review counts, lead volume — whatever the offer claims to move. No baseline, no story.

### 3. Deliver, and write the playbook as you go

Every pilot produces a **delivery playbook** — the exact, repeatable procedure. These live in this repo as `workflows/` documents (the WAT framework literally becomes the delivery system):

- `workflows/deliver_<offer-name>.md` — step-by-step: discovery questions, accounts/access needed, tool configuration, testing checklist, client training, handoff
- Supporting scripts in `tools/` where steps are automatable (setup scripts, config templates, reporting)

*(Per repo convention: new workflows get created here deliberately as the core Phase 2 deliverable — each one reviewed together before it's considered "the way we do it.")*

### 4. Measure, write the case study, ask for referrals

Case study format (one page): who the business is → the problem in their words → what was installed → **numbers: before vs after** → owner quote. This becomes the spine of the Phase 3 website.

End every successful pilot with: a testimonial request, a referral ask ("who else do you know who loses calls like this?"), and a retainer conversation (pilot pricing ends; care plan begins).

## What We Build Together (in this repo)

- `workflows/deliver_*.md` — one delivery playbook per piloted offer
- `tools/` scripts for the automatable delivery steps and for client reporting (e.g., a monthly "here's what your AI did" report — retention gold for retainers)
- Case-study drafts (markdown here → published on the Phase 3 site)

## Output / Exit Criteria

- [ ] 2–3 pilots completed to their defined end dates
- [ ] Baseline + after metrics captured for each
- [ ] 2+ case studies written with real numbers and owner quotes
- [ ] A delivery playbook (`workflows/deliver_*.md`) per piloted offer, detailed enough that a competent stranger could follow it
- [ ] At least 1 pilot converted to a paying retainer
- [ ] Pricing validated or revised (in `refinement-log.md`)

## Perspectives to Pressure-Test

- **The retention question matters more than the install.** Anyone can set up a chatbot; the business is whether it still works — and is still valued — in month 3. The monthly report tool exists to make the retainer's value visible. If pilots churn the moment the pilot ends, the model has a problem *and it's better to learn that now.*
- **Watch your hours ruthlessly.** Log time per pilot. If delivery takes 40 hours, a $1,995 package is a bad job, not a business. The playbook's purpose is to drive hours down; the target is 8–12 hours per install by the second repetition.
- **Free clients can be the most demanding clients.** The small pilot fee and written scope exist to prevent scope creep. "While you're in there, could you also…" is answered with "that's a great candidate for the next package."
- **A failed pilot is a successful experiment** if it's documented. If the AI receptionist annoys customers or the owner won't approve social posts, that's exactly the knowledge that makes the offers real. Log it.

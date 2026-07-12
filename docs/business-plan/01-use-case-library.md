# AI Use-Case Library for Small Businesses

*The raw material for the demo portfolio (Phase 0), offers (Phase 1), pilots (Phase 2), and the marketing site (Phase 3). Each use case is rated for effort, ROI story strength, demo-ability, and platform risk (how likely the tools SMBs already use will build this in).*

**Ratings:** Effort = Low / Med / High to implement repeatably. Demo = how compelling a working example website/widget would be. Platform risk = Low / Med / High.

## 1. Customer Communication

| Use case | What it is | Best-fit niches | Effort | ROI story | Demo | Platform risk |
|---|---|---|---|---|---|---|
| **Missed-call text-back** | Missed call triggers an instant AI SMS that engages the caller, captures the job, offers booking | Home services, salons, dental | Low–Med | "62% of calls to small businesses go unanswered; each missed call is a lost $300–5,000 job" | ★★★ (live phone demo) | Med |
| **AI receptionist / voice agent** | AI answers the phone, qualifies, books, takes messages | Home services, med spas, law | Med–High | Replaces $2,500+/mo answering service or missed revenue | ★★★ | Med–High |
| **Website chat that actually books** | Chat widget trained on the business's services/pricing that captures leads and books appointments | All | Low | Converts after-hours visitors who would otherwise bounce | ★★★ (embeddable on demo sites) | High (Wix/Squarespace bundling) |
| **FAQ / quote-request auto-responder** | AI drafts responses to email/form inquiries within minutes | Professional services, contractors | Low | Speed-to-lead: responding in 5 min vs 24 hrs multiplies conversion | ★★ | Med |

## 2. Scheduling & Operations

| Use case | What it is | Best-fit niches | Effort | ROI story | Demo | Platform risk |
|---|---|---|---|---|---|---|
| **Smart appointment booking + reminders** | Self-serve booking, AI-written confirmations/reminders, reduces no-shows | Salons, dental, gyms, trainers | Low | "No-shows cost you X/week; reminders cut them 30–50%" | ★★★ | High |
| **Reactivation campaigns** | AI identifies lapsed customers and drafts personalized win-back messages | Salons, dental, gyms, auto repair | Low | Cheapest revenue there is — customers who already know you | ★★ | Med |
| **Quote/estimate drafting** | Owner speaks or photos the job; AI drafts the itemized estimate | Contractors, landscaping, auto | Med | Turns 45-minute evening paperwork into 5 minutes on site | ★★ | Low |
| **Job intake & dispatch summaries** | AI structures messy inbound requests into clean job tickets | Home services, property mgmt | Med | Fewer dropped balls, faster dispatch | ★ | Med |

## 3. Marketing & Content

| Use case | What it is | Best-fit niches | Effort | ROI story | Demo | Platform risk |
|---|---|---|---|---|---|---|
| **Review management** | AI monitors and drafts personalized responses to every review; flags problems | All local businesses | Low | Response rate + recency directly affect local search ranking | ★★ | Med |
| **Review generation** | Post-job automated ask, routed so happy customers go public | Home services, dental, auto | Low | "Go from 40 reviews to 200 — the #1 local trust signal" | ★★ | Med |
| **Social content engine** | AI turns job photos/before-afters into a month of posts in the owner's voice | Landscaping, salons, restaurants, gyms | Low | Consistent presence with zero owner time | ★★★ (show a generated month) | High |
| **Client newsletter** | Monthly AI-drafted, owner-approved newsletter (this repo's existing pipeline is a working prototype) | Professional services, gyms, real estate | Low | Stay top-of-mind for referrals/repeat business | ★★★ (already built here) | Med |
| **Local SEO content** | AI-drafted service-area and FAQ pages targeting local search | Home services, law, dental | Med | Rank for "emergency plumber [town]" — highest-intent traffic | ★★ | Med |

## 4. Websites

| Use case | What it is | Best-fit niches | Effort | ROI story | Demo | Platform risk |
|---|---|---|---|---|---|---|
| **AI-rebuilt website** | Modern, fast, conversion-focused site with booking + chat baked in | Businesses with dated/no sites | Med | "Your website is your #1 salesperson and it's asleep" | ★★★ (before/after demos — flagship demo asset) | High |
| **Conversion audit + fixes** | AI-assisted analysis of why the current site doesn't convert, then targeted fixes | All | Low–Med | Cheaper than a rebuild, fast wins | ★★ | Med |

## 5. Back Office & Admin

| Use case | What it is | Best-fit niches | Effort | ROI story | Demo | Platform risk |
|---|---|---|---|---|---|---|
| **Invoice / paperwork automation** | AI drafts invoices, follow-ups on unpaid ones | Contractors, freelancers | Med | Gets owners paid faster; unpaid-invoice follow-up is universally hated | ★ | High (QuickBooks) |
| **Document drafting** | Contracts, proposals, intake forms from templates + job details | Law, real estate, insurance | Med | Hours per week of skilled time recovered | ★★ | Med |
| **Meeting/call notes → CRM** | AI transcribes calls and updates customer records | Real estate, insurance, sales-heavy | Med | No more "what did we agree to?" | ★ | High |

## 6. Sales Follow-Up

| Use case | What it is | Best-fit niches | Effort | ROI story | Demo | Platform risk |
|---|---|---|---|---|---|---|
| **Lead nurture sequences** | AI-personalized follow-up for quotes that didn't close | Contractors, real estate, B2B services | Low–Med | "80% of sales need 5+ follow-ups; most owners stop at 1" | ★★ | Med |
| **Speed-to-lead automation** | Instant multi-channel response the moment a lead comes in | All lead-driven businesses | Low | Contacting a lead in 5 min vs 30 min = ~20x better connect rate | ★★ | Med |

## How to Read This Library

- **Demo priorities (Phase 0):** build demos where Demo = ★★★ first — AI-rebuilt website before/after, booking chat, missed-call text-back, social content engine, and the newsletter (already prototyped in this repo's `tools/` + `workflows/`). See `02-phase-0-skills-portfolio.md` for the build order.
- **Offer construction (Phase 1):** an offer bundles 2–3 use cases from the same row of pain. E.g., "Never Miss a Job" = missed-call text-back + booking chat + speed-to-lead.
- **Platform-risk hedge:** lead with Low/Med platform-risk use cases in long-term positioning; High-risk ones are still fine as door-openers today.

## Perspectives to Pressure-Test

- *Are we selling time-savings or revenue?* Revenue stories (missed calls, reviews, speed-to-lead) close faster than efficiency stories. Lead with revenue.
- *Which of these would a $30/mo SaaS do "well enough"?* Those are door-openers, not moats. The moat rows are the integration-heavy, judgment-heavy ones (quoting, intake, document drafting).
- *What's missing?* Industry-specific gold likely exists that a generic list can't see — Phase 1 interviews should end with "what's the most annoying 30 minutes of your day?" and feed answers back into this library.

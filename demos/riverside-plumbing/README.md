# Riverside Plumbing — Demo 1 (Before/After Website)

**Riverside Plumbing is a fictional business.** All names, numbers, and addresses are invented (555 phone numbers, fake address). This demo is Phase 0, Demo 1 of the business plan (`docs/business-plan/02-phase-0-skills-portfolio.md`).

## Structure

- `before/` — a deliberately dated ~2009-era site, written in raw hand-coded HTML (no framework), the way bad small-business sites actually were built — and how thousands still look today
- `after/` — (coming next) the modern rebuild in Astro: fast, mobile-first, conversion-focused

## What's wrong with the "before" site — the audit checklist

Every flaw below is deliberate, and each maps to lost revenue. This list is the seed of the future "Website Conversion Audit" offer — when auditing a real prospect's site, this is what to look for.

### Conversion killers (cost the owner money directly)
1. **Phone number is buried** — it appears only on the Contact page, in body text. A plumbing customer with water on the floor should see a tappable phone number within one second of landing on any page.
2. **No call to action** — "CALL TODAY FOR A FREE ESTIMATE!!!" doesn't include the number, and nothing is clickable. No booking, no form, no next step.
3. **"Leave a message and we'll call back in 1–2 business days"** — the missed-call problem, in writing. This sentence alone justifies the "Never Miss a Job" offer.
4. **Email checked "about once a week," AOL address** — signals the business is unreachable and dated.
5. **No after-hours path at all** — emergencies happen at 2am; the site offers business hours only ("emergency service during normal business hours" is the punchline).
6. **No prices, no ranges, no financing info** — "we don't give prices" pushes comparison shoppers to competitors who do.
7. **No reviews or testimonials** — zero social proof; the #1 local trust signal is absent.
8. **No service area stated** — visitors can't tell if they're even in range.

### Mobile & technical (most traffic is mobile; this site ignores it)
9. **No viewport/responsive design** — fixed 750px table layout; on a phone it's a tiny, pinch-zooming mess. Most local-service searches happen on phones.
10. **Table-based layout, `<font>` tags, `<marquee>`, `<blink>`** — pre-2005 construction; invisible to the owner, obvious to browsers and Google.
11. **"Best viewed in Internet Explorer 6"** — a browser retired over a decade ago.
12. **No SEO fundamentals** — no meta description, no headings structure (h1/h2), no local keywords, no Google Business Profile link; effectively invisible in search.
13. **"Last updated 2011," visitor counter, guestbook, under-construction pages** — signals abandonment; customers wonder if the business still exists.

### Trust & presentation
14. **Comic Sans + Times New Roman + neon-on-navy color scheme** — visual chaos reads as unprofessional, which for a trade business reads as "will this person's work be sloppy too?"
15. **Typos ("All You're Plumbing Needs", "with in", "anyways")** — small, but trust compounds in details.
16. **Wall-of-text paragraphs** — no scannable structure; visitors bounce rather than read.

### The meta-joke
17. The contact page says *"We are NOT accepting E-Mails about website advertising services, we are happy with our website"* — because the hardest part of selling a website rebuild is rarely the website; it's the owner who doesn't feel the problem. The demo's job is to make the problem *felt* by showing before and after side by side.

## How to view

Open `before/index.html` in any browser — it's plain HTML, no build step needed. (That's one honest advantage of the old way: no factory required. The After site will show what the factory buys you.)

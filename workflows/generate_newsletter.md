# Workflow: Generate Newsletter

## Objective
Research a topic, generate polished newsletter content with Claude, render it as an
email-safe HTML file with data charts, and send it to tmatvey71@gmail.com.

---

## Inputs Required

Before starting, confirm these with the user if not already provided:

| Input | Description | Default |
|---|---|---|
| `topic` | Newsletter subject (be specific — e.g. "AI agents in healthcare 2025", not "AI") | required |
| `audience` | One-sentence description of the target reader | "informed general readers" |
| `tone` | Writing style | analytical |

**Tone options:** `analytical` (data-driven, professional) · `accessible` (plain language, conversational) · `technical` (assumes domain expertise)

---

## Steps

### Step 1 — Research the topic

```
python tools/research_topic.py --topic "<topic>" --num-results 8
```

- Reads: nothing (calls Tavily API)
- Writes: `.tmp/research.json`
- Expected output: 6–10 articles with cleaned text and source URLs

**If fewer than 4 results:** Ask the user if they want to proceed with limited research
or try a narrower/rephrased query before continuing.

**If TAVILY_API_KEY is missing:** Stop and instruct the user to add it to `.env`.
Free tier signup at app.tavily.com.

---

### Step 2 — Generate newsletter content

```
python tools/generate_newsletter_content.py --audience "<audience>" --tone <tone>
```

- Reads: `.tmp/research.json`
- Writes: `.tmp/newsletter_content.json`
- Expected output: subject line, headline, intro, 3–5 sections, key stats, TL;DR bullets, sources

**If Claude returns malformed JSON:** The script retries once automatically.
If it fails twice, stop and report the error. Do not proceed to step 3.

---

### Step 3 — Generate charts

```
python tools/generate_charts.py
```

- Reads: `.tmp/newsletter_content.json`
- Writes: `.tmp/chart_main.png`, `.tmp/charts_manifest.json`

**If fewer than 3 key stats:** Script skips chart generation and writes an empty manifest.
This is normal — continue to step 4. The HTML builder handles the no-chart case gracefully.

**If chart file exceeds 65 KB:** Script prints a warning. If this happens, re-run the script —
the data is already bounded. If it persists, the topic likely produced large floating-point
values; the chart will still render correctly.

---

### Step 4 — Build HTML email

```
python tools/build_newsletter_html.py
```

- Reads: `.tmp/newsletter_content.json`, `.tmp/charts_manifest.json`
- Writes: `.tmp/newsletter.html`

**If output exceeds 80 KB:** Script prints a warning. Options to reduce size:
1. Remove one content section from `.tmp/newsletter_content.json` and re-run step 4
2. Re-run step 3 with fewer stats (edit `key_stats` in the JSON to keep only top 4)

**Gmail clips emails over 102 KB** — this is a hard ceiling, not a guideline.

---

### Step 5 — Sanity check (agent step)

Read `.tmp/newsletter.html` and verify:

- [ ] Subject line is specific and compelling (check `.tmp/newsletter_content.json`)
- [ ] At least 3 content sections rendered
- [ ] TL;DR box is present
- [ ] "By the Numbers" chart section is present (if key_stats existed)
- [ ] Sources section is present with links
- [ ] No placeholder text (`[INSERT]`, `None`, `null`) visible anywhere
- [ ] File size reported by step 4 is under 80 KB

If the subject line is weak or the content seems thin, you may re-run step 2 with a
more specific `--audience` value or a different `--tone` and re-run steps 3–4.

---

### Step 6 — Send via Gmail MCP (agent step)

Use `mcp__claude_ai_Gmail` to send the newsletter:

- **To:** tmatvey71@gmail.com
- **Subject:** the `subject_line` value from `.tmp/newsletter_content.json`
- **Body:** full HTML content from `.tmp/newsletter.html`
- **Content type:** HTML (not plain text)

---

## Expected Final Output

A polished HTML newsletter in the inbox with:
- Deep navy header with the main headline
- Hook introduction paragraph
- TL;DR callout box with 3–5 bullets
- 3–5 research-backed content sections with source attribution
- "By the Numbers" horizontal bar chart (when stats available)
- Sources footer with clickable links
- Navy footer

---

## Edge Cases

| Situation | Action |
|---|---|
| Topic too broad ("technology", "AI") | Ask user to narrow before proceeding — Tavily results will be unfocused |
| TAVILY_API_KEY not set | Stop. Instruct user to add key to `.env` (free at app.tavily.com) |
| ANTHROPIC_API_KEY not set | Stop. Instruct user to add key to `.env` |
| Tavily returns < 4 articles | Warn user, ask whether to proceed or rephrase |
| Claude JSON fails twice | Stop and report. Save `.tmp/content_raw.txt` manually for inspection |
| HTML > 102 KB | Remove a section or reduce key_stats to top 3, re-run steps 3–4 |
| Chart warnings on size | Usually fine — proceed unless over 80 KB total HTML |
| Gmail MCP unavailable | Save `.tmp/newsletter.html` and tell the user to open it in a browser and forward manually |

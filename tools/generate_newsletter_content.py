import sys
import os
import json
import argparse
import re

sys.stdout.reconfigure(encoding="utf-8")

from dotenv import load_dotenv
load_dotenv()

import anthropic

SYSTEM_PROMPT = """You are a professional newsletter writer. Given research articles on a topic, produce polished newsletter content as structured JSON.

Output ONLY valid JSON — no markdown fences, no commentary, no extra text before or after.

Required schema:
{
  "subject_line": "Compelling 8-12 word subject line for the email",
  "preview_text": "90-character preview snippet shown in email clients before opening",
  "headline": "Main newsletter headline (short, punchy, max 12 words)",
  "intro_paragraph": "2-3 sentence introduction that hooks the reader",
  "sections": [
    {
      "heading": "Section heading",
      "body": "2-4 paragraph section body. Separate paragraphs with a blank line (\\n\\n). Include analysis and insight.",
      "key_stat": "One memorable statistic or fact from this section, quoted from a source article. Null if none found.",
      "source_url": "URL of the primary source article for this section"
    }
  ],
  "key_stats": [
    {
      "label": "Short label (max 4 words)",
      "value": 42,
      "unit": "%",
      "source_url": "URL where this number appears"
    }
  ],
  "tldr_bullets": ["3-5 concise bullet point takeaways for busy readers"],
  "sources": [{"title": "Article title", "url": "URL"}]
}

Rules:
- Write 3-5 sections
- key_stats: ONLY include a stat if you can find the exact number in one of the provided source articles. Include 3-6 stats if available. Return an empty array if no clear stats exist. Never fabricate numbers.
- Do not add any fields not in the schema above."""


def strip_json_fences(text: str) -> str:
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    return text.strip()


def call_claude(client: anthropic.Anthropic, user_message: str) -> str:
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=3000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_message}],
    )
    return response.content[0].text


def main():
    parser = argparse.ArgumentParser(description="Generate newsletter content from .tmp/research.json using Claude")
    parser.add_argument("--audience", default="informed general readers", help="Target audience description")
    parser.add_argument("--tone", choices=["analytical", "accessible", "technical"], default="analytical")
    args = parser.parse_args()

    with open(".tmp/research.json", encoding="utf-8") as f:
        research = json.load(f)

    articles_text = ""
    for i, article in enumerate(research["articles"], 1):
        articles_text += f"\n---\nArticle {i}: {article['title']}\nURL: {article['url']}\n{article['content']}\n"

    user_message = (
        f"Topic: {research['topic']}\n"
        f"Target audience: {args.audience}\n"
        f"Tone: {args.tone}\n\n"
        f"Research articles:{articles_text}\n"
        f"Write a newsletter based on this research. Return only the JSON object."
    )

    client = anthropic.Anthropic()

    print("Generating newsletter content with Claude...")
    raw = call_claude(client, user_message)
    cleaned = strip_json_fences(raw)

    try:
        content = json.loads(cleaned)
    except json.JSONDecodeError as e:
        print(f"WARNING: JSON parse failed ({e}), retrying...", file=sys.stderr)
        raw = call_claude(client, user_message)
        cleaned = strip_json_fences(raw)
        content = json.loads(cleaned)

    os.makedirs(".tmp", exist_ok=True)
    with open(".tmp/newsletter_content.json", "w", encoding="utf-8") as f:
        json.dump(content, f, indent=2, ensure_ascii=False)

    sections_count = len(content.get("sections", []))
    stats_count = len(content.get("key_stats", []))
    print(f"Generated: {sections_count} sections, {stats_count} key stats")
    print(f"Subject: {content.get('subject_line', '(none)')}")
    print("Written to .tmp/newsletter_content.json")


if __name__ == "__main__":
    main()

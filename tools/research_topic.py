import sys
import os
import json
import argparse
from datetime import datetime, timezone

sys.stdout.reconfigure(encoding="utf-8")

from dotenv import load_dotenv
load_dotenv()

from tavily import TavilyClient


def main():
    parser = argparse.ArgumentParser(description="Research a topic using Tavily and write results to .tmp/research.json")
    parser.add_argument("--topic", required=True, help="Topic to research")
    parser.add_argument("--num-results", type=int, default=6, help="Number of articles to fetch (default: 6)")
    args = parser.parse_args()

    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        print("ERROR: TAVILY_API_KEY not set in .env — get a free key at app.tavily.com", file=sys.stderr)
        sys.exit(1)

    client = TavilyClient(api_key=api_key)

    print(f"Searching Tavily for: {args.topic!r} ({args.num_results} results)...")
    response = client.search(
        query=args.topic,
        search_depth="advanced",
        max_results=args.num_results,
        include_answer=False,
        include_raw_content=False,
    )

    articles = []
    for result in response.get("results", []):
        content = result.get("content", "") or ""
        articles.append({
            "title": result.get("title", ""),
            "url": result.get("url", ""),
            "published_date": result.get("published_date", ""),
            "content": content[:1500],
        })

    output = {
        "topic": args.topic,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "articles": articles,
    }

    os.makedirs(".tmp", exist_ok=True)
    with open(".tmp/research.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    print(f"Fetched {len(articles)} articles")
    print("Written to .tmp/research.json")

    if len(articles) < 4:
        print(f"WARNING: Only {len(articles)} articles found — consider narrowing or rephrasing the topic")


if __name__ == "__main__":
    main()

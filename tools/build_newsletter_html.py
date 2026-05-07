import sys
import os
import json
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup


def preprocess_content(content: dict) -> dict:
    """Split section body text into paragraph lists for clean template rendering."""
    for section in content.get("sections", []):
        raw_body = section.get("body", "")
        paragraphs = [p.strip() for p in raw_body.split("\n") if p.strip()]
        section["body_paragraphs"] = paragraphs
    return content


def build_html_chart(key_stats: list) -> str:
    """Build an inline HTML table bar chart from key_stats — no images required."""
    if not key_stats or len(key_stats) < 3:
        return ""

    stats = key_stats[:6]
    max_val = max(float(s["value"]) for s in stats)

    rows = []
    for s in stats:
        val = float(s["value"])
        unit = s.get("unit", "")
        label = s["label"]
        pct = min(int(val / max_val * 100), 100)
        label_text = f"{val:g}" + (f" {unit}" if unit else "")

        rows.append(f"""
        <tr>
          <td style="width:38%;padding:5px 10px 5px 0;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif;font-size:12px;color:#374151;vertical-align:middle;line-height:1.3;">{label}</td>
          <td style="width:47%;vertical-align:middle;padding:5px 6px 5px 0;">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
              <tr>
                <td style="width:{pct}%;background-color:#1E3A5F;height:14px;border-radius:0 3px 3px 0;font-size:0;line-height:0;">&nbsp;</td>
                <td style="width:{100-pct}%;"></td>
              </tr>
            </table>
          </td>
          <td style="width:15%;padding:5px 0;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Arial,sans-serif;font-size:12px;font-weight:700;color:#1E3A5F;vertical-align:middle;white-space:nowrap;">{label_text}</td>
        </tr>""")

    return (
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
        'style="border-collapse:collapse;">'
        + "".join(rows)
        + "</table>"
    )


def main():
    with open(".tmp/newsletter_content.json", encoding="utf-8") as f:
        content = json.load(f)

    content = preprocess_content(content)

    key_stats = content.get("key_stats", [])
    html_chart = Markup(build_html_chart(key_stats)) if len(key_stats) >= 3 else None

    template_dir = Path(__file__).parent / "templates"
    env = Environment(
        loader=FileSystemLoader(str(template_dir)),
        autoescape=select_autoescape(["html", "j2"]),
    )
    template = env.get_template("newsletter.html.j2")

    html = template.render(content=content, html_chart=html_chart)

    os.makedirs(".tmp", exist_ok=True)
    output_path = ".tmp/newsletter.html"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    file_size = len(html.encode("utf-8"))
    kb = file_size // 1024
    print(f"Newsletter HTML written to {output_path} ({kb} KB)")
    if file_size > 80_000:
        print(f"WARNING: {kb} KB is approaching Gmail's 102 KB clip limit — consider removing one section or reducing chart DPI")


if __name__ == "__main__":
    main()

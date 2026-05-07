import sys
import os
import json

sys.stdout.reconfigure(encoding="utf-8")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    with open(".tmp/newsletter_content.json", encoding="utf-8") as f:
        content = json.load(f)

    key_stats = content.get("key_stats", [])
    charts_manifest = {"charts": []}
    os.makedirs(".tmp", exist_ok=True)

    if len(key_stats) < 3:
        print(f"Only {len(key_stats)} key stat(s) — skipping chart (need at least 3)")
        with open(".tmp/charts_manifest.json", "w", encoding="utf-8") as f:
            json.dump(charts_manifest, f, indent=2)
        return

    stats = key_stats[:6]
    labels = [s["label"] for s in stats]
    values = [float(s["value"]) for s in stats]
    units = [s.get("unit", "") for s in stats]

    fig, ax = plt.subplots(figsize=(6, max(2.5, len(stats) * 0.6)))
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")

    bar_color = "#1E3A5F"
    bars = ax.barh(range(len(stats)), values, color=bar_color, height=0.55, zorder=2)

    max_val = max(values) if values else 1
    for i, (bar, val, unit) in enumerate(zip(bars, values, units)):
        label = f"{val:g}{unit}"
        ax.text(bar.get_width() + max_val * 0.025, i, label,
                va="center", ha="left", fontsize=9, color="#333333", fontweight="bold")

    ax.set_yticks(range(len(stats)))
    ax.set_yticklabels(labels, fontsize=9, color="#333333")
    ax.invert_yaxis()
    ax.set_xlim(0, max_val * 1.3)
    ax.xaxis.set_visible(False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.spines["left"].set_color("#DDDDDD")
    ax.tick_params(axis="y", length=0, pad=8)
    ax.grid(axis="x", color="#F0F0F0", zorder=1, linewidth=0.8)

    plt.tight_layout(pad=0.6)

    chart_path = ".tmp/chart_main.png"
    plt.savefig(chart_path, dpi=96, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close()

    file_size = os.path.getsize(chart_path)
    kb = file_size // 1024
    if file_size > 65_000:
        print(f"WARNING: Chart is {kb} KB — consider reducing data points to stay under Gmail size limit")
    else:
        print(f"Chart saved: {chart_path} ({kb} KB)")

    caption = f"Key statistics — {content.get('headline', content.get('topic', 'this newsletter'))}"
    charts_manifest["charts"].append({
        "id": "main",
        "path": chart_path,
        "caption": caption,
    })

    with open(".tmp/charts_manifest.json", "w", encoding="utf-8") as f:
        json.dump(charts_manifest, f, indent=2)

    print("Written to .tmp/charts_manifest.json")


if __name__ == "__main__":
    main()

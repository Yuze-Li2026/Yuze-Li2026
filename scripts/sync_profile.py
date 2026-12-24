#!/usr/bin/env python3
"""Minimalist generator for Yuze-Li2026 GitHub Profile README & light/dark roadmap SVGs.

Usage:
  python scripts/sync_profile.py                       # Regenerate from local curriculum.json
  python scripts/sync_profile.py --check               # CI drift check
  python scripts/sync_profile.py --from-portal <path>  # Sync from Yuze-Li2026.github.io/data/projects.json
"""
from __future__ import annotations

import argparse
import html
import json
import math
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SHORT_FOCUS = {
    "discrete-mathematics": "MIT 6.042J (Fall 2010) 25-lecture Chinese notes, cheatsheet, glossary & Python verifiers",
    "linear-algebra-map": "MIT 18.06 (Gilbert Strang) 30-concept Obsidian vault & interactive prerequisite DAG",
    "algorithm-atlas": "DivCon 12-branch, 135-topic DSA knowledge graph with spaced repetition (Web / Android / Windows)",
    "stat-learning-numpy": "Li Hang's Statistical Learning Method (2nd Ed.) — 19 pure-NumPy models, 59 plots & tests",
    "machine-learning-dojo": "15 pure-NumPy units (Linear Regression → Micro-GPT), 39 primary sources & Pyodide WASM studio",
}


def sync_from_portal(source: str, local_cfg_path: Path) -> dict:
    if source.startswith("http://") or source.startswith("https://"):
        with urllib.request.urlopen(source, timeout=20) as resp:
            portal = json.loads(resp.read().decode("utf-8"))
    else:
        portal = json.loads(Path(source).read_text(encoding="utf-8"))

    prof = portal["profile"]
    combined = list(portal.get("studyBase", [])) + list(portal.get("projects", []))
    ordered_projects = sorted(combined, key=lambda x: x.get("order", 99))
    cur = {
        "owner": prof["handle"],
        "portalUrl": prof["portalUrl"],
        "repositories": [
            {
                "name": p["id"],
                "symbol": p["symbol"],
                "shortTitle": p.get("shortTitle", p["titleEn"]),
                "subTitle": p.get("subTitle", p["category"]),
                "metric": p.get("metricShort", ""),
                "liveUrl": p["live"],
                "liveLabel": p.get("liveLabelEn", "Live"),
                "accent": p.get("accent", "#1b3b6f"),
                "focus": SHORT_FOCUS.get(p["id"], p["summaryEn"]),
            }
            for p in ordered_projects
        ],
    }
    local_cfg_path.write_text(json.dumps(cur, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return cur


def generate_roadmap_svg(cfg: dict, dark: bool = False) -> str:
    repos = cfg["repositories"]
    n = len(repos)
    cols = min(5, max(1, n))
    rows = math.ceil(n / cols)

    bg = "#0d1117" if dark else "#faf9f6"
    border = "#30363d" if dark else "#e6e2d9"
    card_bg = "#161b22" if dark else "#ffffff"
    ink = "#e6edf3" if dark else "#1c1917"
    ink2 = "#8b949e" if dark else "#57534e"
    ink3 = "#6e7681" if dark else "#78716c"
    arrow_c = "#484f58" if dark else "#94a3b8"

    accent_dark = {"#1b3b6f": "#6ba3ff", "#0f766e": "#34d399", "#9a3412": "#f59e0b"}

    pad_x = 24
    gap_x = 18
    card_h = 108
    gap_y = 20
    width = 1200
    card_w = (width - 2 * pad_x - (cols - 1) * gap_x) / cols
    pad_y = 20
    height = int(pad_y * 2 + rows * card_h + (rows - 1) * gap_y)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="CS and ML Repositories">',
        '  <defs>',
        '    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">',
        f'      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{arrow_c}"/>',
        '    </marker>',
        '  </defs>',
        f'  <rect x="0.75" y="0.75" width="{width - 1.5}" height="{height - 1.5}" rx="10" fill="{bg}" stroke="{border}" stroke-width="1.2"/>',
    ]

    for idx, r in enumerate(repos):
        row = idx // cols
        col = idx % cols
        x = pad_x + col * (card_w + gap_x)
        y = pad_y + row * (card_h + gap_y)
        base_accent = r.get("accent", "#1b3b6f")
        accent = accent_dark.get(base_accent, base_accent) if dark else base_accent
        num = f"{idx + 1:02d}"

        parts.append(f'  <g transform="translate({x:.1f}, {y:.1f})">')
        parts.append(f'    <rect x="0" y="0" width="{card_w:.1f}" height="{card_h}" rx="8" fill="{card_bg}" stroke="{border}" stroke-width="1.1"/>')
        parts.append(f'    <rect x="0" y="0" width="{card_w:.1f}" height="3" rx="1.5" fill="{accent}"/>')
        parts.append(f'    <text x="14" y="27" font-family="Georgia, serif" font-size="16" font-weight="700" fill="{accent}">{html.escape(r["symbol"])}</text>')
        parts.append(f'    <text x="{card_w - 14:.1f}" y="26" text-anchor="end" font-family="ui-monospace, Menlo, monospace" font-size="11" fill="{ink3}">{num}</text>')
        parts.append(f'    <text x="14" y="55" font-family="Georgia, serif" font-size="15" font-weight="700" fill="{ink}">{html.escape(r["shortTitle"])}</text>')
        parts.append(f'    <text x="14" y="75" font-family="-apple-system, Segoe UI, sans-serif" font-size="12.2" fill="{ink2}">{html.escape(r["subTitle"])}</text>')
        parts.append(f'    <text x="14" y="95" font-family="ui-monospace, Menlo, monospace" font-size="10.8" fill="{ink3}">{html.escape(r["metric"])}</text>')
        parts.append('  </g>')

        if col < cols - 1 and idx < n - 1:
            ax1 = x + card_w + 3
            ax2 = x + card_w + gap_x - 3
            ay = y + card_h / 2
            parts.append(f'  <line x1="{ax1:.1f}" y1="{ay:.1f}" x2="{ax2:.1f}" y2="{ay:.1f}" stroke="{arrow_c}" stroke-width="1.3" marker-end="url(#arrow)"/>')

    parts.append('</svg>\n')
    svg = "\n".join(parts)
    ET.fromstring(svg)
    return svg


def generate_readme(cfg: dict) -> str:
    owner = cfg["owner"]
    portal = cfg["portalUrl"]
    repos = cfg["repositories"]

    lines = [
        '<p align="center">',
        f'  <a href="{portal}">',
        '    <picture>',
        '      <source media="(prefers-color-scheme: dark)" srcset="assets/cs-ai-roadmap-dark.svg" />',
        '      <img src="assets/cs-ai-roadmap.svg" alt="CS and ML Repositories" width="100%" />',
        '    </picture>',
        '  </a>',
        "</p>",
        "",
        "| Repository | Online | Focus |",
        "| --- | --- | --- |",
    ]

    for r in repos:
        repo_url = f"https://github.com/{owner}/{r['name']}"
        lines.append(f"| [`{r['name']}`]({repo_url}) | [{r['liveLabel']}]({r['liveUrl']}) | {r['focus']} |")

    lines += [
        "",
        f"About, awards, and contact: [{portal.replace('https://', '').rstrip('/')}]({portal})",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate or verify Yuze-Li2026 profile README & SVGs")
    parser.add_argument("--check", action="store_true", help="Verify generated files match committed files")
    parser.add_argument("--from-portal", default="", help="Sync curriculum.json from Yuze-Li2026.github.io/data/projects.json")
    args = parser.parse_args()

    cfg_path = ROOT / "curriculum.json"
    if args.from_portal:
        cfg = sync_from_portal(args.from_portal, cfg_path)
    else:
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))

    svg_light = generate_roadmap_svg(cfg, dark=False)
    svg_dark = generate_roadmap_svg(cfg, dark=True)
    readme_out = generate_readme(cfg)

    targets = [
        (ROOT / "assets" / "cs-ai-roadmap.svg", svg_light),
        (ROOT / "assets" / "cs-ai-roadmap-dark.svg", svg_dark),
        (ROOT / "README.md", readme_out),
    ]

    if args.check:
        for path, expected in targets:
            if not path.exists() or path.read_text(encoding="utf-8").replace("\r\n", "\n") != expected:
                print(f"[ERROR] {path.relative_to(ROOT)} out of sync", file=sys.stderr)
                return 1
        print(f"[OK] Profile README & light/dark roadmap SVGs synced ({len(cfg['repositories'])} repos)")
        return 0

    for path, content in targets:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
    print(f"[sync] Updated README.md & light/dark SVGs ({len(cfg['repositories'])} repos)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

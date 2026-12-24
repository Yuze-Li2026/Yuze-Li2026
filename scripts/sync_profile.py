#!/usr/bin/env python3
"""Minimalist generator for Yuze-Li2026 GitHub Profile README & roadmap SVG.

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


def sync_from_portal(source: str, local_cfg_path: Path) -> dict:
    if source.startswith("http://") or source.startswith("https://"):
        with urllib.request.urlopen(source, timeout=20) as resp:
            portal = json.loads(resp.read().decode("utf-8"))
    else:
        portal = json.loads(Path(source).read_text(encoding="utf-8"))

    prof = portal["profile"]
    ordered_projects = sorted(portal["projects"], key=lambda x: x.get("order", 99))
    cur = {
        "owner": prof["handle"],
        "displayName": prof["name"],
        "nameZh": prof.get("nameZh", ""),
        "affiliationEn": f"{prof['degreeEn']}, {prof['affiliationEn']}",
        "affiliationZh": f"{prof['affiliationZh']} · {prof['degreeZh']}",
        "portalUrl": prof["portalUrl"],
        "contacts": {
            k: prof["contacts"][k]
            for k in ("emailPrimary", "emailSecondary", "wechat", "qq")
            if prof.get("contacts", {}).get(k)
        },
        "repositories": [
            {
                "stage": p["stage"],
                "name": p["id"],
                "symbol": p["symbol"],
                "shortTitle": p.get("shortTitle", p["titleEn"]),
                "subTitle": p.get("subTitle", p["category"]),
                "metric": p.get("metricShort", ""),
                "liveUrl": p["live"],
                "liveLabel": p.get("liveLabelEn", "Live"),
                "ciWorkflow": p.get("ciWorkflow", "ci.yml"),
                "accent": p.get("accent", "#1b3b6f"),
                "coverage": p["summaryEn"],
            }
            for p in ordered_projects
        ],
        "honors": portal.get("honors", []),
    }
    local_cfg_path.write_text(json.dumps(cur, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return cur


def generate_roadmap_svg(cfg: dict) -> str:
    repos = cfg["repositories"]
    n = len(repos)
    cols = min(5, max(1, n))
    rows = math.ceil(n / cols)

    pad_x = 28
    gap_x = 18
    card_h = 114
    gap_y = 22
    width = 1200
    card_w = (width - 2 * pad_x - (cols - 1) * gap_x) / cols
    pad_top = 24
    pad_bot = 24
    height = int(pad_top + rows * card_h + (rows - 1) * gap_y + pad_bot)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="CS and ML Curriculum">',
        '  <defs>',
        '    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">',
        '      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#94a3b8"/>',
        '    </marker>',
        '  </defs>',
        f'  <rect x="0" y="0" width="{width}" height="{height}" rx="10" fill="#faf9f6" stroke="#e6e2d9" stroke-width="1.2"/>',
    ]

    for idx, r in enumerate(repos):
        row = idx // cols
        col = idx % cols
        x = pad_x + col * (card_w + gap_x)
        y = pad_top + row * (card_h + gap_y)
        accent = r.get("accent", "#1b3b6f")
        num = f"{idx + 1:02d}"

        parts.append(f'  <g transform="translate({x:.1f}, {y:.1f})">')
        parts.append(f'    <rect x="0" y="0" width="{card_w:.1f}" height="{card_h}" rx="8" fill="#ffffff" stroke="#e6e2d9" stroke-width="1.1"/>')
        parts.append(f'    <rect x="0" y="0" width="{card_w:.1f}" height="3.5" rx="1.75" fill="{accent}"/>')
        parts.append(f'    <text x="14" y="28" font-family="Georgia, serif" font-size="16" font-weight="700" fill="{accent}">{html.escape(r["symbol"])}</text>')
        parts.append(f'    <text x="{card_w - 14:.1f}" y="27" text-anchor="end" font-family="ui-monospace, Menlo, monospace" font-size="11" fill="#78716c">{num}</text>')
        parts.append(f'    <text x="14" y="58" font-family="Georgia, serif" font-size="15" font-weight="700" fill="#1c1917">{html.escape(r["shortTitle"])}</text>')
        parts.append(f'    <text x="14" y="78" font-family="-apple-system, Segoe UI, sans-serif" font-size="12.2" fill="#57534e">{html.escape(r["subTitle"])}</text>')
        parts.append(f'    <text x="14" y="100" font-family="ui-monospace, Menlo, monospace" font-size="10.8" fill="#78716c">{html.escape(r["metric"])}</text>')
        parts.append('  </g>')

        if col < cols - 1 and idx < n - 1:
            ax1 = x + card_w + 3
            ax2 = x + card_w + gap_x - 3
            ay = y + card_h / 2
            parts.append(f'  <line x1="{ax1:.1f}" y1="{ay:.1f}" x2="{ax2:.1f}" y2="{ay:.1f}" stroke="#94a3b8" stroke-width="1.3" marker-end="url(#arrow)"/>')

    parts.append('</svg>\n')
    svg = "\n".join(parts)
    ET.fromstring(svg)
    return svg


def generate_readme(cfg: dict) -> str:
    owner = cfg["owner"]
    portal = cfg["portalUrl"]
    repos = cfg["repositories"]
    c = cfg.get("contacts", {})
    name_zh = cfg.get("nameZh", "")
    title = f"### {cfg['displayName']} ({name_zh})" if name_zh else f"### {cfg['displayName']}"

    lines = [
        title,
        "",
        f"{cfg['affiliationEn']} · {cfg['affiliationZh']}  ",
        f"Homepage: [{portal.replace('https://', '').rstrip('/')}]({portal})",
        "",
        '<p align="center">',
        f'  <a href="{portal}"><img src="assets/cs-ai-roadmap.svg" alt="CS and ML Curriculum" width="100%" /></a>',
        "</p>",
        "",
        "| Repository | Live | CI | Summary |",
        "| --- | --- | --- | --- |",
    ]

    for r in repos:
        repo_url = f"https://github.com/{owner}/{r['name']}"
        ci_badge = f"[![CI](https://github.com/{owner}/{r['name']}/actions/workflows/{r['ciWorkflow']}/badge.svg)]({repo_url}/actions/workflows/{r['ciWorkflow']})"
        live_cell = f"[{r['liveLabel']}]({r['liveUrl']})"
        lines.append(f"| [{r['name']}]({repo_url}) | {live_cell} | {ci_badge} | {r['coverage']} |")

    if cfg.get("honors"):
        lines += ["", "#### Awards", ""]
        for h in cfg["honors"]:
            lines.append(f"- **{h.get('date', '')}** — {h.get('titleEn', '')} ({h.get('detailEn', '')})")

    lines += [
        "",
        "#### Contact",
        "",
        f"Email: `{c.get('emailPrimary', '')}` · `{c.get('emailSecondary', '')}`  ",
        f"WeChat: `{c.get('wechat', '')}` · QQ: `{c.get('qq', '')}`",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate or verify Yuze-Li2026 profile README & SVG")
    parser.add_argument("--check", action="store_true", help="Verify generated files match committed files")
    parser.add_argument("--from-portal", default="", help="Sync curriculum.json from Yuze-Li2026.github.io/data/projects.json")
    args = parser.parse_args()

    cfg_path = ROOT / "curriculum.json"
    if args.from_portal:
        cfg = sync_from_portal(args.from_portal, cfg_path)
    else:
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))

    svg_out = generate_roadmap_svg(cfg)
    readme_out = generate_readme(cfg)

    svg_path = ROOT / "assets" / "cs-ai-roadmap.svg"
    readme_path = ROOT / "README.md"

    if args.check:
        if not svg_path.exists() or svg_path.read_text(encoding="utf-8").replace("\r\n", "\n") != svg_out:
            print("[ERROR] assets/cs-ai-roadmap.svg out of sync", file=sys.stderr)
            return 1
        if not readme_path.exists() or readme_path.read_text(encoding="utf-8").replace("\r\n", "\n") != readme_out:
            print("[ERROR] README.md out of sync", file=sys.stderr)
            return 1
        print(f"[OK] Profile README & roadmap SVG synced ({len(cfg['repositories'])} repos)")
        return 0

    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(svg_out, encoding="utf-8", newline="\n")
    readme_path.write_text(readme_out, encoding="utf-8", newline="\n")
    print(f"[sync] Updated README.md & assets/cs-ai-roadmap.svg ({len(cfg['repositories'])} repos)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

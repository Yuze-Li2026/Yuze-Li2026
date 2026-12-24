#!/usr/bin/env python3
"""Data-driven generator for Yuze-Li2026 GitHub Profile README & scalable SVG roadmap.

Usage:
  python scripts/sync_profile.py                       # Regenerate from local curriculum.json
  python scripts/sync_profile.py --check               # CI drift check
  python scripts/sync_profile.py --from-portal <path>  # Pull directly from Yuze-Li2026.github.io/data/projects.json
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
    cur = json.loads(local_cfg_path.read_text(encoding="utf-8")) if local_cfg_path.exists() else {}
    cur.update(
        {
            "owner": prof["handle"],
            "displayName": prof["name"],
            "affiliationEn": f"{prof['affiliationEn']} · {prof['degreeEn']}",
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
                    "metric": p.get("metricShort", " · ".join(p.get("metrics", [])[:2])),
                    "liveUrl": p["live"],
                    "liveLabel": p.get("liveLabelEn", "Live Site"),
                    "ciWorkflow": p.get("ciWorkflow", "ci.yml"),
                    "accent": p.get("accent", "#1b3b6f"),
                    "coverage": p["summaryEn"],
                }
                for p in portal["projects"]
            ],
            "honors": portal.get("honors", []),
            "plannedTracks": [tr["titleEn"] for tr in portal.get("plannedTracks", [])],
        }
    )
    local_cfg_path.write_text(json.dumps(cur, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return cur


def generate_roadmap_svg(cfg: dict) -> str:
    repos = cfg["repositories"]
    n = len(repos)
    cols = min(5, max(1, n))
    rows = math.ceil(n / cols)

    pad_x = 32
    gap_x = 18
    card_h = 128
    gap_y = 26
    width = 1200
    card_w = (width - 2 * pad_x - (cols - 1) * gap_x) / cols
    header_h = 72
    footer_h = 44
    height = int(header_h + rows * card_h + (rows - 1) * gap_y + footer_h)

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="CS and AI Self-Study Curriculum Roadmap">',
        '  <defs>',
        '    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">',
        '      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#64748b"/>',
        '    </marker>',
        '  </defs>',
        f'  <rect x="0" y="0" width="{width}" height="{height}" rx="14" fill="#fcfbf9" stroke="#e4dfd5" stroke-width="1.5"/>',
        '  <text x="32" y="34" font-family="Georgia, Times New Roman, serif" font-size="20" font-weight="700" fill="#14181f">Open-Source CS &amp; Machine Learning Self-Study Curriculum</text>',
        f'  <text x="32" y="54" font-family="-apple-system, Segoe UI, sans-serif" font-size="12.5" fill="#4b5563">Yuze Li · School of Software, Nanchang University · {n} interactive web apps · Automated CI</text>',
        f'  <text x="{width - 32}" y="38" text-anchor="end" font-family="ui-monospace, Menlo, monospace" font-size="12" fill="#0f766e">yuze-li2026.github.io</text>',
    ]

    for idx, r in enumerate(repos):
        row = idx // cols
        col = idx % cols
        x = pad_x + col * (card_w + gap_x)
        y = header_h + row * (card_h + gap_y)
        accent = r.get("accent", "#1b3b6f")
        num = f"{idx + 1:02d}"

        parts.append(f'  <g transform="translate({x:.1f}, {y:.1f})">')
        parts.append(f'    <rect x="0" y="0" width="{card_w:.1f}" height="{card_h}" rx="10" fill="#ffffff" stroke="#e4dfd5" stroke-width="1.3"/>')
        parts.append(f'    <rect x="0" y="0" width="{card_w:.1f}" height="5" rx="2.5" fill="{accent}"/>')
        parts.append(f'    <rect x="14" y="18" width="28" height="28" rx="7" fill="{accent}"/>')
        parts.append(f'    <text x="28" y="38" text-anchor="middle" font-family="Georgia, serif" font-size="17" font-weight="700" fill="#fcfbf9">{html.escape(r["symbol"])}</text>')
        parts.append(f'    <text x="{card_w - 14:.1f}" y="36" text-anchor="end" font-family="ui-monospace, Menlo, monospace" font-size="11" fill="#6b7280">STAGE {num}</text>')
        parts.append(f'    <text x="14" y="68" font-family="Georgia, serif" font-size="15.5" font-weight="700" fill="#14181f">{html.escape(r["shortTitle"])}</text>')
        parts.append(f'    <text x="14" y="88" font-family="-apple-system, Segoe UI, sans-serif" font-size="12.5" fill="#4b5563">{html.escape(r["subTitle"])}</text>')
        parts.append(f'    <rect x="14" y="99" width="{card_w - 28:.1f}" height="20" rx="5" fill="#f4f1ea"/>')
        parts.append(f'    <text x="{card_w / 2:.1f}" y="113" text-anchor="middle" font-family="ui-monospace, Menlo, monospace" font-size="10.8" fill="{accent}">{html.escape(r["metric"])}</text>')
        parts.append('  </g>')

        if col < cols - 1 and idx < n - 1:
            ax1 = x + card_w + 2
            ax2 = x + card_w + gap_x - 3
            ay = y + card_h / 2
            parts.append(f'  <line x1="{ax1:.1f}" y1="{ay:.1f}" x2="{ax2:.1f}" y2="{ay:.1f}" stroke="#64748b" stroke-width="1.6" marker-end="url(#arrow)"/>')

    parts.append(f'  <text x="32" y="{height - 16}" font-family="ui-monospace, Menlo, monospace" font-size="11" fill="#6b7280">Auto-generated from curriculum.json · MIT OCW + Classic Textbooks + Pure NumPy + Zero-Install GitHub Pages</text>')
    parts.append('</svg>\n')
    svg = "\n".join(parts)
    ET.fromstring(svg)
    return svg


def generate_readme(cfg: dict) -> str:
    owner = cfg["owner"]
    portal = cfg["portalUrl"]
    repos = cfg["repositories"]
    c = cfg.get("contacts", {})

    lines = [
        f"# {cfg['headlineEn']}",
        "",
        f"**{cfg['affiliationEn']}** · {cfg['affiliationZh']}",
        "",
        f"> {cfg['subtitleEn']}",
        "",
        f"{cfg['subtitleZh']}",
        "",
        f"[![Academic Homepage](https://img.shields.io/badge/Homepage-yuze--li2026.github.io-0f766e?style=for-the-badge)]({portal}) "
        f"[![Flagship Studio](https://img.shields.io/badge/Launch-Machine%20Learning%20Dojo-1b3b6f?style=for-the-badge)](https://yuze-li2026.github.io/machine-learning-dojo/) "
        f"[![Profile CI](https://img.shields.io/github/actions/workflow/status/{owner}/{owner}/ci.yml?label=Roadmap%20Sync&style=for-the-badge)](https://github.com/{owner}/{owner}/actions)",
        "",
        '<p align="center">',
        f'  <a href="{portal}"><img src="assets/cs-ai-roadmap.svg" alt="CS &amp; AI Self-Study Curriculum Roadmap" width="100%" /></a>',
        "</p>",
        "",
        "---",
        "",
        "## Live Interactive Ecosystem / 开源项目与在线站点总览",
        "",
        "| Stage | Repository | Live Web App | CI | Core Coverage |",
        "| --- | --- | --- | --- | --- |",
    ]

    for r in repos:
        repo_url = f"https://github.com/{owner}/{r['name']}"
        ci_badge = f"[![CI](https://github.com/{owner}/{r['name']}/actions/workflows/{r['ciWorkflow']}/badge.svg)]({repo_url}/actions/workflows/{r['ciWorkflow']})"
        live_cell = f"[{r['liveLabel']} ↗]({r['liveUrl']})"
        lines.append(f"| **{r['stage']}** | [{r['name']}]({repo_url}) | {live_cell} | {ci_badge} | {r['coverage']} |")

    lines += [
        "",
        "---",
        "",
        "## Guiding Principles / 核心原则",
        "",
        "1. **Primary Sources First**: Every track anchors directly to MIT OCW lectures, classic textbooks (*CS229*, *ISLP*, *ESLII*, *PRML*, *MML*, *Goodfellow DL*, Li Hang), and original peer-reviewed papers.",
        "2. **From-Scratch Pure NumPy**: Core statistical, deep learning, and Transformer/Micro-GPT algorithms are implemented without black-box ML frameworks so every gradient, matrix factorization, and numerical boundary is transparent.",
        "3. **Zero-Install Interactive Tools & Automated CI**: Every repository deploys an interactive GitHub Pages web interface and enforces automated verification (math verifiers, DAG acyclicity, AST signature parity, mutation tests).",
    ]
    if cfg.get("honors"):
        lines += [
            "",
            "## Honors & Awards / 获奖经历",
            "",
        ]
        for h in cfg["honors"]:
            lines.append(f"- **{h.get('date', '')}** · {h.get('titleEn', '')} — {h.get('detailEn', '')}")

    lines += [
        "",
        "## Upcoming Expansion Tracks / 持续扩展方向",
        "",
    ]
    for tr in cfg.get("plannedTracks", []):
        lines.append(f"- {tr}")

    lines += [
        "",
        "## Contact / 联系方式",
        "",
        f"- **Homepage**: {portal}",
        f"- **Email**: `{c.get('emailPrimary', '')}` · `{c.get('emailSecondary', '')}`",
        f"- **WeChat**: `{c.get('wechat', '')}` · **QQ**: `{c.get('qq', '')}`",
        "",
        "---",
        "",
        f"<sub>Auto-generated from <a href=\"curriculum.json\"><code>curriculum.json</code></a> (syncable from <a href=\"https://github.com/{owner}/{owner}.github.io/blob/main/data/projects.json\"><code>{owner}.github.io/data/projects.json</code></a> via <code>python scripts/sync_profile.py --from-portal</code>).</sub>",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate or verify Yuze-Li2026 profile README & SVG")
    parser.add_argument("--check", action="store_true", help="Verify generated files match committed files")
    parser.add_argument("--from-portal", default="", help="Sync curriculum.json from Yuze-Li2026.github.io/data/projects.json (path or URL)")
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
            print("[ERROR] assets/cs-ai-roadmap.svg is out of sync with curriculum.json", file=sys.stderr)
            return 1
        if not readme_path.exists() or readme_path.read_text(encoding="utf-8").replace("\r\n", "\n") != readme_out:
            print("[ERROR] README.md is out of sync with curriculum.json", file=sys.stderr)
            return 1
        print(f"[OK] Profile README & roadmap SVG are cleanly synced ({len(cfg['repositories'])} repos)")
        return 0

    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(svg_out, encoding="utf-8", newline="\n")
    readme_path.write_text(readme_out, encoding="utf-8", newline="\n")
    print(f"[sync] Updated README.md & assets/cs-ai-roadmap.svg ({len(cfg['repositories'])} repos)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

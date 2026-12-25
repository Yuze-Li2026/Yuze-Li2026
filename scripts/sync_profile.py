#!/usr/bin/env python3
"""Editorial generator for Yuze-Li2026 GitHub Profile README & light/dark banner SVGs.

Usage:
  python scripts/sync_profile.py                       # Regenerate from local curriculum.json
  python scripts/sync_profile.py --check               # CI drift & asset integrity check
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

# Cache-busted filenames to bypass GitHub Camo CDN's stale asset cache
BANNER_LIGHT = "assets/profile-banner-light.svg"
BANNER_DARK = "assets/profile-banner-dark.svg"

SHORT_FOCUS = {
    "discrete-mathematics": "MIT 6.042J (Fall 2010) — 25 lectures, 77 exercises, cheatsheet & Python verifiers.",
    "linear-algebra-map": "MIT 18.06 (Gilbert Strang) — 30 concepts, 66-edge prerequisite DAG & 35 OCW lectures.",
    "algorithm-atlas": "DivCon — 12 branches, 135 DSA topics, Markdown notes & spaced repetition.",
    "stat-learning-numpy": "Li Hang's <i>Statistical Learning Method</i> (2nd Ed.) — 19 pure-NumPy models, 59 plots & tests.",
    "machine-learning-dojo": "15 pure-NumPy units from Linear Regression to Micro-GPT, backed by 39 primary sources and an in-browser Pyodide studio.",
}

DISPLAY_TITLES = {
    "discrete-mathematics": "MIT 6.042J · Discrete Mathematics",
    "linear-algebra-map": "MIT 18.06 · Linear Algebra",
    "algorithm-atlas": "DivCon · Algorithm Atlas",
    "stat-learning-numpy": "Li Hang · Statistical Learning",
    "machine-learning-dojo": "Machine Learning Dojo",
}

LIVE_LABELS = {
    "discrete-mathematics": "Reader",
    "linear-algebra-map": "Workbench",
    "algorithm-atlas": "Web App",
    "stat-learning-numpy": "Atlas",
    "machine-learning-dojo": "Studio",
}

CARD_METRICS = {
    "discrete-mathematics": "25 Lectures",
    "linear-algebra-map": "30 Concepts",
    "algorithm-atlas": "135 Topics",
    "stat-learning-numpy": "19 Models",
    "machine-learning-dojo": "15 Units",
}

CARD_TITLES = {
    "stat-learning-numpy": "Li Hang",
}


def sync_from_portal(source: str, local_cfg_path: Path) -> dict:
    if source.startswith("http://") or source.startswith("https://"):
        with urllib.request.urlopen(source, timeout=20) as resp:
            portal = json.loads(resp.read().decode("utf-8"))
    else:
        portal = json.loads(Path(source).read_text(encoding="utf-8"))

    prof = portal["profile"]
    contacts = prof.get("contacts", {})
    combined = list(portal.get("studyBase", [])) + list(portal.get("projects", []))
    ordered_projects = sorted(combined, key=lambda x: x.get("order", 99))
    cur = {
        "owner": prof["handle"],
        "portalUrl": prof["portalUrl"],
        "email": contacts.get("emailPrimary", "frederigjwilkinsegv104@gmail.com"),
        "emailSecondary": contacts.get("emailSecondary", "2156219087@qq.com"),
        "repositories": [
            {
                "name": p["id"],
                "displayTitle": DISPLAY_TITLES.get(p["id"], p["titleEn"]),
                "symbol": p["symbol"],
                "shortTitle": CARD_TITLES.get(p["id"], p.get("shortTitle", p["titleEn"])),
                "subTitle": p.get("subTitle", p["category"]),
                "metric": CARD_METRICS.get(p["id"], p.get("metricShort", "")),
                "liveUrl": p["live"],
                "liveLabel": LIVE_LABELS.get(p["id"], p.get("liveLabelEn", "Live")),
                "accent": p.get("accent", "#1b3b6f"),
                "preview": p.get("preview", f"assets/previews/{p['id']}.jpg").lstrip("./"),
                "focus": SHORT_FOCUS.get(p["id"], p["summaryEn"]),
            }
            for p in ordered_projects
        ],
    }
    local_cfg_path.write_text(json.dumps(cur, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return cur


def generate_banner_svg(cfg: dict, dark: bool = False) -> str:
    repos = cfg["repositories"]
    n = len(repos)
    cols = min(5, max(1, n))
    rows = math.ceil(n / cols)

    if dark:
        card_top = "#161b22"
        card_bot = "#10141a"
        card_stroke = "#2b323d"
        top_glow = "#7ea8e8"
        accent = "#7ea8e8"
        glyph_bg = "rgba(126, 168, 232, 0.10)"
        glyph_stroke = "rgba(126, 168, 232, 0.26)"
        ink = "#f0f3f6"
        ink2 = "#9da5b4"
        ink3 = "#737d8c"
        rule_c = "#262d38"
        arrow_c = "#4c586b"
    else:
        card_top = "#ffffff"
        card_bot = "#f8f7f3"
        card_stroke = "#dfd9ce"
        top_glow = "#1b3b6f"
        accent = "#1b3b6f"
        glyph_bg = "rgba(27, 59, 111, 0.06)"
        glyph_stroke = "rgba(27, 59, 111, 0.18)"
        ink = "#18181b"
        ink2 = "#57534e"
        ink3 = "#78716c"
        rule_c = "#e5e0d5"
        arrow_c = "#a39e93"

    width = 880
    pad_x = 2
    gap_x = 18
    header_h = 38
    card_h = 132
    gap_y = 18
    pad_bottom = 6
    card_w = (width - 2 * pad_x - (cols - 1) * gap_x) / cols
    height = int(header_h + rows * card_h + (rows - 1) * gap_y + pad_bottom)

    portal_host = cfg["portalUrl"].replace("https://", "").rstrip("/")

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="CS and Machine Learning Foundations">',
        "  <defs>",
        '    <linearGradient id="cardBg" x1="0%" y1="0%" x2="0%" y2="100%">',
        f'      <stop offset="0%" stop-color="{card_top}"/>',
        f'      <stop offset="100%" stop-color="{card_bot}"/>',
        "    </linearGradient>",
        '    <linearGradient id="topHighlight" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{top_glow}" stop-opacity="0"/>',
        f'      <stop offset="50%" stop-color="{top_glow}" stop-opacity="0.65"/>',
        f'      <stop offset="100%" stop-color="{top_glow}" stop-opacity="0"/>',
        "    </linearGradient>",
        '    <linearGradient id="hairline" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{rule_c}" stop-opacity="0.25"/>',
        f'      <stop offset="15%" stop-color="{rule_c}" stop-opacity="1"/>',
        f'      <stop offset="85%" stop-color="{rule_c}" stop-opacity="1"/>',
        f'      <stop offset="100%" stop-color="{rule_c}" stop-opacity="0.25"/>',
        "    </linearGradient>",
        '    <marker id="chev" viewBox="0 0 8 8" refX="6.5" refY="4" markerWidth="6" markerHeight="6" orient="auto">',
        f'      <path d="M 1 1.2 L 6.2 4 L 1 6.8" fill="none" stroke="{arrow_c}" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/>',
        "    </marker>",
        "  </defs>",
        "",
        "  <!-- Editorial Header -->",
        f'  <text x="{pad_x}" y="16" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="600" letter-spacing="1.5" fill="{ink3}">FOUNDATIONS  ·  MATHEMATICS → ALGORITHMS → MACHINE LEARNING</text>',
        f'  <text x="{width - pad_x}" y="16" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" fill="{accent}">{html.escape(portal_host)}</text>',
        f'  <line x1="{pad_x}" y1="26" x2="{width - pad_x}" y2="26" stroke="url(#hairline)" stroke-width="1"/>',
    ]

    for idx, r in enumerate(repos):
        row = idx // cols
        col = idx % cols
        x = pad_x + col * (card_w + gap_x)
        y = header_h + row * (card_h + gap_y)
        num = f"{idx + 1:02d}"
        title = CARD_TITLES.get(r["name"], r["shortTitle"])
        metric = CARD_METRICS.get(r["name"], r.get("metric", ""))

        parts.append(f'  <g transform="translate({x:.1f}, {y:.1f})">')
        parts.append(
            f'    <rect x="0.5" y="0.5" width="{card_w - 1:.1f}" height="{card_h - 1}" rx="10" fill="url(#cardBg)" stroke="{card_stroke}" stroke-width="1"/>'
        )
        parts.append(
            f'    <line x1="16" y1="1" x2="{card_w - 16:.1f}" y2="1" stroke="url(#topHighlight)" stroke-width="1.5" stroke-linecap="round"/>'
        )
        parts.append(
            f'    <rect x="14" y="13" width="30" height="30" rx="7" fill="{glyph_bg}" stroke="{glyph_stroke}" stroke-width="1"/>'
        )
        parts.append(
            f'    <text x="29" y="34" text-anchor="middle" font-family="Georgia, \'Times New Roman\', serif" font-size="17" font-weight="700" fill="{accent}">{html.escape(r["symbol"])}</text>'
        )
        parts.append(
            f'    <text x="{card_w - 14:.1f}" y="32" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11" fill="{ink3}">{num}</text>'
        )
        parts.append(
            f'    <text x="14" y="68" font-family="Georgia, \'Times New Roman\', serif" font-size="15.5" font-weight="700" fill="{ink}">{html.escape(title)}</text>'
        )
        parts.append(
            f'    <text x="14" y="88" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', sans-serif" font-size="12" fill="{ink2}">{html.escape(r["subTitle"])}</text>'
        )
        parts.append(
            f'    <line x1="14" y1="103" x2="{card_w - 14:.1f}" y2="103" stroke="{rule_c}" stroke-width="0.9"/>'
        )
        parts.append(
            f'    <text x="14" y="119" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11" fill="{ink3}">{html.escape(metric)}</text>'
        )
        parts.append("  </g>")

        if col < cols - 1 and idx < n - 1:
            ax1 = x + card_w + 3
            ax2 = x + card_w + gap_x - 3
            ay = y + card_h / 2
            parts.append(
                f'  <line x1="{ax1:.1f}" y1="{ay:.1f}" x2="{ax2:.1f}" y2="{ay:.1f}" stroke="{arrow_c}" stroke-width="1.2" marker-end="url(#chev)"/>'
            )

    parts.append("</svg>\n")
    svg = "\n".join(parts)
    ET.fromstring(svg)
    return svg


def _card_cell(owner: str, r: dict) -> list[str]:
    repo_url = f"https://github.com/{owner}/{r['name']}"
    live_url = r["liveUrl"]
    label = LIVE_LABELS.get(r["name"], r.get("liveLabel", "Live"))
    title = r.get("displayTitle") or DISPLAY_TITLES.get(r["name"], r["shortTitle"])
    focus = r.get("focus") or SHORT_FOCUS.get(r["name"], "")
    preview = r.get("preview", f"assets/previews/{r['name']}.jpg").lstrip("./")
    alt = html.escape(f"{title} preview")

    return [
        '    <td width="50%" valign="top">',
        f'      <a href="{live_url}"><img src="{preview}" alt="{alt}" width="100%" /></a>',
        '      <br /><br />',
        f'      <strong><a href="{repo_url}">{html.escape(title)}</a></strong>',
        '      <br />',
        f'      <sub>{focus}</sub>',
        '      <br /><br />',
        f'      <sub><a href="{live_url}">{html.escape(label)} ↗</a> &nbsp;·&nbsp; <a href="{repo_url}">Repository</a></sub>',
        "    </td>",
    ]


def _feature_row(owner: str, r: dict) -> list[str]:
    """Full-width 50/50 split row for an odd trailing repository (scales automatically)."""
    repo_url = f"https://github.com/{owner}/{r['name']}"
    live_url = r["liveUrl"]
    label = LIVE_LABELS.get(r["name"], r.get("liveLabel", "Live"))
    title = r.get("displayTitle") or DISPLAY_TITLES.get(r["name"], r["shortTitle"])
    focus = r.get("focus") or SHORT_FOCUS.get(r["name"], "")
    metric = CARD_METRICS.get(r["name"], r.get("metric", ""))
    sub = r.get("subTitle", "")
    preview = r.get("preview", f"assets/previews/{r['name']}.jpg").lstrip("./")
    alt = html.escape(f"{title} preview")

    return [
        "  <tr>",
        '    <td width="50%" valign="middle">',
        f'      <a href="{live_url}"><img src="{preview}" alt="{alt}" width="100%" /></a>',
        "    </td>",
        '    <td width="50%" valign="middle">',
        f'      <code>{html.escape(sub)} · {html.escape(metric)}</code>',
        '      <br /><br />',
        f'      <strong><a href="{repo_url}">{html.escape(title)}</a></strong>',
        '      <br /><br />',
        f'      <sub>{focus}</sub>',
        '      <br /><br />',
        f'      <sub><a href="{live_url}">{html.escape(label)} ↗</a> &nbsp;·&nbsp; <a href="{repo_url}">Repository</a></sub>',
        "    </td>",
        "  </tr>",
    ]


def generate_readme(cfg: dict) -> str:
    owner = cfg["owner"]
    portal = cfg["portalUrl"]
    portal_host = portal.replace("https://", "").rstrip("/")
    email_primary = cfg.get("email", "frederigjwilkinsegv104@gmail.com")
    email_secondary = cfg.get("emailSecondary", "2156219087@qq.com")
    repos = cfg["repositories"]

    lines = [
        '<p align="center">',
        f'  <a href="{portal}">',
        "    <picture>",
        f'      <source media="(prefers-color-scheme: dark)" srcset="{BANNER_DARK}" />',
        f'      <img src="{BANNER_LIGHT}" alt="CS and Machine Learning Foundations" width="100%" />',
        "    </picture>",
        "  </a>",
        "</p>",
        "",
        "<table>",
    ]

    i = 0
    n = len(repos)
    while i < n:
        if i + 1 < n:
            lines.append("  <tr>")
            lines.extend(_card_cell(owner, repos[i]))
            lines.extend(_card_cell(owner, repos[i + 1]))
            lines.append("  </tr>")
            i += 2
        else:
            lines.extend(_feature_row(owner, repos[i]))
            i += 1

    lines += [
        "</table>",
        "",
        '<p align="right">',
        f'  <sub><a href="{portal}">{portal_host}</a> &nbsp;·&nbsp; <a href="mailto:{email_primary}">Gmail</a> &nbsp;·&nbsp; <a href="mailto:{email_secondary}">QQ Mail</a></sub>',
        "</p>",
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

    # Verify all referenced preview images exist
    for r in cfg["repositories"]:
        rel = r.get("preview", f"assets/previews/{r['name']}.jpg").lstrip("./")
        if not (ROOT / rel).is_file():
            print(f"[ERROR] Missing preview image: {rel}", file=sys.stderr)
            return 1

    svg_light = generate_banner_svg(cfg, dark=False)
    svg_dark = generate_banner_svg(cfg, dark=True)
    readme_out = generate_readme(cfg)

    targets = [
        (ROOT / BANNER_LIGHT, svg_light),
        (ROOT / BANNER_DARK, svg_dark),
        (ROOT / "README.md", readme_out),
    ]

    if args.check:
        for path, expected in targets:
            if not path.exists() or path.read_text(encoding="utf-8").replace("\r\n", "\n") != expected:
                print(f"[ERROR] {path.relative_to(ROOT)} out of sync", file=sys.stderr)
                return 1
        print(f"[OK] Profile README, preview assets & light/dark banner SVGs synced ({len(cfg['repositories'])} repos)")
        return 0

    for path, content in targets:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
    print(f"[sync] Updated README.md & light/dark banner SVGs ({len(cfg['repositories'])} repos)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

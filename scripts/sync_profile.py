#!/usr/bin/env python3
"""Editorial generator for Yuze-Li2026 GitHub Profile README & bespoke CS & AI hero artwork SVGs.

Design philosophy (intentionally distinct from Yuze-Li2026.github.io):
  1. Mathematical & algorithmic editorial masthead artwork (CS & AI) computed from real quadratic
     loss contours, exact gradient-descent iterates, and a geometric concept graph.
  2. GitHub-native 3-column provenance table highlighting primary courses & textbooks
     (MIT 6.042J, MIT 18.06 Gilbert Strang, Algorithms & DS, Li Hang 2nd Ed., 39 primary papers).
  3. Complete, auto-balanced Bento preview gallery showcasing ALL repositories (e.g. 5 -> 3 + 2,
     6 -> 3 + 3, 7 -> 3 + 2 + 2) with zero orphan cards and no email clutter in the footer.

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
HERO_LIGHT = "assets/hero-art-light-v3.svg"
HERO_DARK = "assets/hero-art-dark-v3.svg"

AREA_LABELS = {
    "discrete-mathematics": "Discrete Math",
    "linear-algebra-map": "Linear Algebra",
    "algorithm-atlas": "Algorithms & DS",
    "stat-learning-numpy": "Statistical ML",
    "machine-learning-dojo": "ML → Micro-GPT",
}

PROVENANCE_ROWS = {
    "discrete-mathematics": "**MIT 6.042J (Fall 2010)** — 25 lectures, 77 exercises, cheatsheet & Python verifiers",
    "linear-algebra-map": "**MIT 18.06 (Gilbert Strang)** — 30 concepts, 66-edge prerequisite DAG & 35 OCW lectures",
    "algorithm-atlas": "**Algorithms & Data Structures** — 12 branches, 135 topics, offline notes & spaced repetition",
    "stat-learning-numpy": "**Li Hang (*Statistical Learning Method*, 2nd Ed.)** — 19 pure-NumPy models, 59 plots & tests",
    "machine-learning-dojo": "**39 primary papers & textbooks** — 15 pure-NumPy units & in-browser Pyodide studio",
}

LIVE_LABELS = {
    "discrete-mathematics": "Reader",
    "linear-algebra-map": "Workbench",
    "algorithm-atlas": "Web App",
    "stat-learning-numpy": "Atlas",
    "machine-learning-dojo": "Studio",
}

GALLERY_CAPTIONS = {
    "discrete-mathematics": "MIT 6.042J · Discrete Math",
    "linear-algebra-map": "MIT 18.06 · Linear Algebra DAG",
    "algorithm-atlas": "Algorithm Atlas · 12-Branch Map",
    "stat-learning-numpy": "Li Hang · Statistical Learning (59 Plots)",
    "machine-learning-dojo": "Machine Learning Dojo · Pyodide Studio",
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
                "area": AREA_LABELS.get(p["id"], p.get("subTitle", p["category"])),
                "symbol": p["symbol"],
                "caption": GALLERY_CAPTIONS.get(p["id"], p["titleEn"]),
                "liveUrl": p["live"],
                "liveLabel": LIVE_LABELS.get(p["id"], p.get("liveLabelEn", "Live")),
                "preview": p.get("preview", f"assets/previews/{p['id']}.jpg").lstrip("./"),
                "provenance": PROVENANCE_ROWS.get(p["id"], p["summaryEn"]),
            }
            for p in ordered_projects
        ],
    }
    local_cfg_path.write_text(json.dumps(cur, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    return cur


def _contour_path(cx: float, cy: float, rx: float, ry: float, angle_deg: float, steps: int = 72) -> str:
    """Rotated ellipse path for an exact quadratic loss level set."""
    th = math.radians(angle_deg)
    ct, st = math.cos(th), math.sin(th)
    pts = []
    for i in range(steps + 1):
        t = 2.0 * math.pi * i / steps
        lx = rx * math.cos(t)
        ly = ry * math.sin(t)
        x = cx + lx * ct - ly * st
        y = cy + lx * st + ly * ct
        pts.append(f"{'M' if i == 0 else 'L'} {x:.1f} {y:.1f}")
    return " ".join(pts) + " Z"


def _gradient_descent_path(cx: float, cy: float, angle_deg: float) -> list[tuple[float, float]]:
    """Compute genuine anisotropic gradient-descent iterates converging to (cx, cy)."""
    a, b = 0.24, 1.35
    u, v = -132.0, -56.0
    eta = 1.06
    th = math.radians(angle_deg)
    ct, st = math.cos(th), math.sin(th)
    pts = []
    for _ in range(14):
        x = cx + u * ct - v * st
        y = cy + u * st + v * ct
        pts.append((x, y))
        u = u - eta * a * u
        v = v - eta * b * v
    pts.append((cx, cy))
    return pts


def generate_hero_art_svg(cfg: dict, dark: bool = False) -> str:
    """Bespoke Distill/MIT-Press inspired CS & AI editorial hero plate."""
    width, height = 880, 196

    if dark:
        bg_l = "#131720"
        bg_r = "#0f131b"
        border = "#28303e"
        grid = "#1d2432"
        ink = "#f0f3f7"
        ink2 = "#9da7b8"
        ink3 = "#6d788b"
        accent = "#7ea8e8"
        accent_soft = "rgba(126, 168, 232, 0.14)"
        gold = "#e5b869"
        gold_soft = "rgba(229, 184, 105, 0.20)"
        contour_base = "#7ea8e8"
        graph_edge = "#3d4d68"
        node_fill = "#131720"
        rule_c = "#262e3d"
        glow_c = "#7ea8e8"
    else:
        bg_l = "#fdfcf9"
        bg_r = "#f5f3ec"
        border = "#e0dbd0"
        grid = "#eae6dc"
        ink = "#18181b"
        ink2 = "#52525b"
        ink3 = "#78716c"
        accent = "#1b3b6f"
        accent_soft = "rgba(27, 59, 111, 0.09)"
        gold = "#b45309"
        gold_soft = "rgba(180, 83, 9, 0.14)"
        contour_base = "#1b3b6f"
        graph_edge = "#a9b7cd"
        node_fill = "#ffffff"
        rule_c = "#e4dfd4"
        glow_c = "#1b3b6f"

    cx, cy = 702.0, 104.0
    rot = -20.0
    gd_pts = _gradient_descent_path(cx, cy, rot)
    gd_poly = " ".join(f"{'M' if i == 0 else 'L'} {x:.1f} {y:.1f}" for i, (x, y) in enumerate(gd_pts))

    nodes = [
        (526, 44, "∀", False),
        (586, 30, "λ", True),
        (542, 116, "Ω", False),
        (606, 158, "Σ", False),
        (658, 42, "", False),
        (782, 46, "", False),
        (832, 92, "", False),
        (774, 158, "", False),
        (828, 152, "∂", True),
    ]
    edges = [
        (0, 1), (0, 2), (1, 2), (1, 4), (2, 3), (4, 5), (5, 6), (6, 8), (3, 7), (7, 8), (4, 7),
    ]

    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="Yuze Li — CS &amp; AI Foundations in Code">',
        "  <defs>",
        '    <linearGradient id="plateBg" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{bg_l}"/>',
        f'      <stop offset="100%" stop-color="{bg_r}"/>',
        "    </linearGradient>",
        '    <radialGradient id="minGlow" cx="50%" cy="50%" r="50%">',
        f'      <stop offset="0%" stop-color="{glow_c}" stop-opacity="0.22"/>',
        f'      <stop offset="65%" stop-color="{glow_c}" stop-opacity="0.05"/>',
        f'      <stop offset="100%" stop-color="{glow_c}" stop-opacity="0"/>',
        "    </radialGradient>",
        '    <linearGradient id="fadeGrid" x1="0%" y1="0%" x2="100%" y2="0%">',
        '      <stop offset="0%" stop-color="white" stop-opacity="0"/>',
        '      <stop offset="32%" stop-color="white" stop-opacity="0.22"/>',
        '      <stop offset="60%" stop-color="white" stop-opacity="1"/>',
        '      <stop offset="100%" stop-color="white" stop-opacity="0.95"/>',
        "    </linearGradient>",
        '    <mask id="rightMask">',
        f'      <rect x="0" y="0" width="{width}" height="{height}" fill="url(#fadeGrid)"/>',
        "    </mask>",
        '    <clipPath id="plateClip">',
        f'      <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="10"/>',
        "    </clipPath>",
        "  </defs>",
        "",
        '  <g clip-path="url(#plateClip)">',
        f'    <rect x="0" y="0" width="{width}" height="{height}" fill="url(#plateBg)"/>',
        "",
        '    <g mask="url(#rightMask)">',
    ]

    for gx in range(320, width, 24):
        parts.append(f'      <line x1="{gx}" y1="0" x2="{gx}" y2="{height}" stroke="{grid}" stroke-width="0.8"/>')
    for gy in range(20, height, 24):
        parts.append(f'      <line x1="320" y1="{gy}" x2="{width}" y2="{gy}" stroke="{grid}" stroke-width="0.8"/>')

    parts.append(f'      <ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="180" ry="110" fill="url(#minGlow)"/>')

    contour_radii = [
        (28, 13, 0.45, 1.15),
        (56, 26, 0.36, 1.05),
        (88, 41, 0.27, 0.95),
        (124, 58, 0.20, 0.9),
        (164, 77, 0.14, 0.85),
        (208, 98, 0.09, 0.8),
    ]
    for rx, ry, op, sw in contour_radii:
        d = _contour_path(cx, cy, rx, ry, rot)
        parts.append(f'      <path d="{d}" fill="none" stroke="{contour_base}" stroke-opacity="{op}" stroke-width="{sw}"/>')

    th = math.radians(rot)
    ct, st = math.cos(th), math.sin(th)
    parts.append(
        f'      <line x1="{cx - 195 * ct:.1f}" y1="{cy - 195 * st:.1f}" x2="{cx + 165 * ct:.1f}" y2="{cy + 165 * st:.1f}" stroke="{contour_base}" stroke-opacity="0.16" stroke-width="0.85" stroke-dasharray="3 4"/>'
    )
    parts.append(
        f'      <line x1="{cx + 95 * st:.1f}" y1="{cy - 95 * ct:.1f}" x2="{cx - 95 * st:.1f}" y2="{cy + 95 * ct:.1f}" stroke="{contour_base}" stroke-opacity="0.16" stroke-width="0.85" stroke-dasharray="3 4"/>'
    )

    for i, j in edges:
        x1, y1, _, _ = nodes[i]
        x2, y2, _, _ = nodes[j]
        parts.append(f'      <line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{graph_edge}" stroke-opacity="0.52" stroke-width="0.95"/>')

    for x, y, sym, hi in nodes:
        if sym:
            r_out = 12 if hi else 10.5
            sc = accent if hi else graph_edge
            fc = accent_soft if hi else node_fill
            parts.append(f'      <circle cx="{x}" cy="{y}" r="{r_out}" fill="{node_fill}" stroke="{sc}" stroke-width="1.1"/>')
            parts.append(f'      <circle cx="{x}" cy="{y}" r="{r_out}" fill="{fc}"/>')
            parts.append(
                f'      <text x="{x}" y="{y + 4.2}" text-anchor="middle" font-family="Georgia, \'Times New Roman\', serif" font-size="11.5" font-weight="700" fill="{accent if hi else ink2}">{html.escape(sym)}</text>'
            )
        else:
            parts.append(f'      <circle cx="{x}" cy="{y}" r="3.2" fill="{node_fill}" stroke="{graph_edge}" stroke-width="1.1"/>')

    parts.append(f'      <path d="{gd_poly}" fill="none" stroke="{gold}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
    for idx_pt, (px, py) in enumerate(gd_pts[:-1]):
        if idx_pt < 7:
            r_dot = 3.0 if idx_pt == 0 else 2.2
            parts.append(f'      <circle cx="{px:.1f}" cy="{py:.1f}" r="{r_dot}" fill="{gold}"/>')

    parts.append(f'      <circle cx="{cx:.1f}" cy="{cy:.1f}" r="9" fill="{gold_soft}"/>')
    parts.append(f'      <circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.6" fill="{gold}" stroke="{node_fill}" stroke-width="1.3"/>')

    parts.append(
        f'      <text x="{cx + 12:.1f}" y="{cy + 4:.1f}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" font-weight="600" fill="{gold}">w*</text>'
    )
    parts.append(
        f'      <text x="{gd_pts[0][0] - 12:.1f}" y="{gd_pts[0][1] - 10:.1f}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="9.5" fill="{ink3}">w₀ − η∇L(w)</text>'
    )
    parts.append(
        f'      <text x="854" y="181" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="9" fill="{ink3}">Ax = λx  ·  O(V + E)</text>'
    )
    parts.append("    </g>")

    parts += [
        "",
        "    <!-- Editorial Masthead Copy -->",
        f'    <text x="34" y="42" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="600" letter-spacing="1.8" fill="{accent}">YUZE LI  ·  CS &amp; AI</text>',
        f'    <text x="34" y="84" font-family="Georgia, \'Times New Roman\', serif" font-size="29" font-weight="700" letter-spacing="-0.4" fill="{ink}">Foundations in Code</text>',
        f'    <text x="34" y="110" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', sans-serif" font-size="13.2" fill="{ink2}">First-principles study notes, interactive graphs &amp; pure-NumPy</text>',
        f'    <text x="34" y="129" font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', sans-serif" font-size="13.2" fill="{ink2}">implementations grounded in primary textbooks and courses.</text>',
        f'    <line x1="34" y1="149" x2="438" y2="149" stroke="{rule_c}" stroke-width="1"/>',
        f'    <text x="34" y="169" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.2" fill="{ink3}">MIT 6.042J  ·  MIT 18.06  ·  DSA Atlas  ·  Li Hang  ·  39 Papers</text>',
        "  </g>",
        f'  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="10" fill="none" stroke="{border}" stroke-width="1"/>',
        "</svg>\n",
    ]
    svg = "\n".join(parts)
    ET.fromstring(svg)
    return svg


def _partition_rows(n: int) -> list[int]:
    """Partition n items into balanced rows of 3 and 2 (never leaving a lonely 1-item row)."""
    if n <= 3:
        return [n] if n > 0 else []
    if n == 4:
        return [2, 2]
    rem = n % 3
    if rem == 0:
        return [3] * (n // 3)
    if rem == 2:
        return [3] * (n // 3) + [2]
    # rem == 1 (e.g. 7 -> [3, 2, 2], 10 -> [3, 3, 2, 2])
    return [3] * (n // 3 - 1) + [2, 2]


def generate_readme(cfg: dict) -> str:
    owner = cfg["owner"]
    portal = cfg["portalUrl"]
    portal_host = portal.replace("https://", "").rstrip("/")
    repos = cfg["repositories"]

    lines = [
        '<p align="center">',
        f'  <a href="{portal}">',
        "    <picture>",
        f'      <source media="(prefers-color-scheme: dark)" srcset="{HERO_DARK}" />',
        f'      <img src="{HERO_LIGHT}" alt="Yuze Li — CS & AI Foundations in Code" width="100%" />',
        "    </picture>",
        "  </a>",
        "</p>",
        "",
        "| Repository | Primary Source & Scope | Live |",
        "| :--- | :--- | :---: |",
    ]

    for r in repos:
        repo_url = f"https://github.com/{owner}/{r['name']}"
        prov = r.get("provenance") or PROVENANCE_ROWS.get(r["name"], "")
        label = LIVE_LABELS.get(r["name"], r.get("liveLabel", "Live")).replace(" ", "&nbsp;")
        lines.append(
            f"| [`{r['name']}`]({repo_url}) | {prov} | [{label}&nbsp;↗]({r['liveUrl']}) |"
        )

    # Complete, balanced Bento visual gallery covering ALL repositories (e.g., 5 -> 3-up + 2-up)
    idx = 0
    for row_size in _partition_rows(len(repos)):
        row_items = repos[idx : idx + row_size]
        idx += row_size
        col_w = "430" if row_size == 2 else ("33%" if row_size == 3 else "860")
        lines += [
            "",
            "<table>",
            "  <tr>",
        ]
        for r in row_items:
            preview = r.get("preview", f"assets/previews/{r['name']}.jpg").lstrip("./")
            caption = r.get("caption") or GALLERY_CAPTIONS.get(r["name"], r["name"])
            alt = html.escape(caption)
            # Keep thumbnail scale visually balanced across 3-up (255px) and 2-up (292px) rows while staying 846px flush
            img_w = "292" if row_size == 2 else "100%"
            lines += [
                f'    <td width="{col_w}" align="center" valign="top">',
                f'      <a href="{r["liveUrl"]}"><img src="{preview}" alt="{alt}" width="{img_w}" /></a>',
                "      <br />",
                f'      <sub><a href="{r["liveUrl"]}"><strong>{html.escape(caption)}</strong>&nbsp;↗</a></sub>',
                "    </td>",
            ]
        lines += [
            "  </tr>",
            "</table>",
        ]

    lines += [
        "",
        '<p align="right">',
        f'  <sub><a href="{portal}">{portal_host}&nbsp;↗</a></sub>',
        "</p>",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate or verify Yuze-Li2026 profile README & hero SVGs")
    parser.add_argument("--check", action="store_true", help="Verify generated files match committed files")
    parser.add_argument("--from-portal", default="", help="Sync curriculum.json from Yuze-Li2026.github.io/data/projects.json")
    args = parser.parse_args()

    cfg_path = ROOT / "curriculum.json"
    if args.from_portal:
        cfg = sync_from_portal(args.from_portal, cfg_path)
    else:
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))

    for r in cfg["repositories"]:
        rel = r.get("preview", f"assets/previews/{r['name']}.jpg").lstrip("./")
        if not (ROOT / rel).is_file():
            print(f"[ERROR] Missing preview image: {rel}", file=sys.stderr)
            return 1

    svg_light = generate_hero_art_svg(cfg, dark=False)
    svg_dark = generate_hero_art_svg(cfg, dark=True)
    readme_out = generate_readme(cfg)

    targets = [
        (ROOT / HERO_LIGHT, svg_light),
        (ROOT / HERO_DARK, svg_dark),
        (ROOT / "README.md", readme_out),
    ]

    if args.check:
        for path, expected in targets:
            if not path.exists() or path.read_text(encoding="utf-8").replace("\r\n", "\n") != expected:
                print(f"[ERROR] {path.relative_to(ROOT)} out of sync", file=sys.stderr)
                return 1
        print(f"[OK] Profile README, preview assets & CS & AI hero SVGs synced ({len(cfg['repositories'])} repos)")
        return 0

    for path, content in targets:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")
    print(f"[sync] Updated README.md & CS & AI hero SVGs ({len(cfg['repositories'])} repos)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

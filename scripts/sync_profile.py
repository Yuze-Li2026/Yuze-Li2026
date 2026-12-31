#!/usr/bin/env python3
"""Generate the evidence-focused profile README from curriculum.json."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent


def safe_url(url):
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.hostname or parts.username or parts.password:
        raise ValueError(f"Invalid public URL: {url}")
    return url


def md_text(text):
    return str(text).replace("|", "\\|").replace("[", "\\[").replace("]", "\\]").replace("\n", " ")


def validate(cfg):
    if not re.fullmatch(r"[A-Za-z0-9-]+", cfg["owner"]):
        raise ValueError("Invalid GitHub owner")
    safe_url(cfg["portalUrl"])
    names = set()
    for repo in cfg["repositories"]:
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", repo["name"]) or repo["name"] in names:
            raise ValueError("Invalid or duplicate repository name")
        names.add(repo["name"])
        if not repo["title"].strip() or not repo["focus"].strip():
            raise ValueError("Missing resource description")
        safe_url(repo["liveUrl"])


def sync_from_portal(path):
    """Read a locally supplied public manifest, never import projects or private fields."""
    portal = json.loads(Path(path).read_text(encoding="utf-8"))
    p = portal["profile"]
    return {
        "owner": p["handle"],
        "name": p["name"],
        "nameZh": p["nameZh"],
        "portalUrl": p["portalUrl"],
        "repositories": [{
            "name": x["id"],
            "title": x["titleEn"],
            "focus": x["summaryEn"].rstrip("."),
            "liveUrl": x["live"],
        } for x in sorted(portal["studyBase"], key=lambda x: x.get("order", 0))]
    }


def generate_readme(cfg):
    owner = cfg["owner"]
    portal = safe_url(cfg["portalUrl"])
    labels = {"discrete-mathematics": "Reader", "linear-algebra-map": "Workbench", "algorithm-atlas": "Web App", "stat-learning-numpy": "Atlas", "machine-learning-dojo": "Studio"}
    previews = {"discrete-mathematics": "discrete-mathematics.jpg", "linear-algebra-map": "linear-algebra-map.jpg", "algorithm-atlas": "algorithm-atlas-v2.jpg", "stat-learning-numpy": "stat-learning-numpy.jpg", "machine-learning-dojo": "machine-learning-dojo.jpg"}
    scopes = {"discrete-mathematics": "MIT 6.042J (Fall 2010)", "linear-algebra-map": "MIT 18.06", "algorithm-atlas": "Algorithms & Data Structures", "stat-learning-numpy": "Statistical Learning (NumPy)", "machine-learning-dojo": "Machine Learning & LLMs"}
    lines = [
        '<p align="center">',
        f'  <a href="{portal}">',
        '    <picture>',
        '      <source media="(prefers-color-scheme: dark)" srcset="assets/hero-art-dark-v3.svg" />',
        '      <img src="assets/hero-art-light-v3.svg" alt="Yuze Li — CS &amp; AI Foundations in Code" width="100%" />',
        '    </picture>',
        '  </a>',
        '</p>', '',
        '<p align="center">Software Engineering · Nanchang University · 2025 cohort<br />',
        f'<a href="{portal}">Personal website</a> · <a href="{portal}zh.html">中文</a> · <a href="LEARNING_PATH.md">Learning path</a></p>', '',
        '| Repository | Primary Source & Scope | Live |',
        '| :--- | :--- | :---: |',
    ]
    repos = cfg["repositories"]
    for repo in repos:
        name = repo["name"]
        source = f"https://github.com/{owner}/{name}"
        lines.append(f"| [`{name}`]({source}) | **{scopes.get(name, md_text(repo['title']))}** — {md_text(repo['focus'])} | [{labels.get(name, 'Read')}&nbsp;↗]({safe_url(repo['liveUrl'])}) |")
    groups = [repos[:3], repos[3:]] if len(repos) == 5 else [repos[i:i+3] for i in range(0, len(repos), 3)]
    import html
    for row in groups:
        if not row:
            continue
        lines += ['', '<table>', '  <tr>']
        width, image_width = ('33%', '100%') if len(row)==3 else ('430', '292')
        for repo in row:
            name = repo["name"]
            caption = html.escape(scopes.get(name, repo["title"]))
            img = previews.get(name, f"{name}.jpg")
            url = safe_url(repo["liveUrl"])
            lines += [
                f'    <td width="{width}" align="center" valign="top">',
                f'      <a href="{url}"><img src="assets/previews/{img}" alt="{caption}" width="{image_width}" /></a>',
                '      <br />',
                f'      <sub><a href="{url}"><strong>{caption}</strong>&nbsp;↗</a></sub>',
                '    </td>',
            ]
        lines += ['  </tr>', '</table>']
    lines += [
        '', '<sub>AI-assisted study resources with source references and validation notes. Independent projects and research will be documented separately when completed.</sub>',
        '', '<p align="right">', f'  <sub><a href="{portal}">yuze-li2026.github.io&nbsp;↗</a></sub>', '</p>', '',
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--from-portal", help="Local path to the public website data/projects.json")
    args = parser.parse_args()
    if args.check and args.from_portal:
        parser.error("--check does not write; use --from-portal separately")
    manifest = ROOT / "curriculum.json"
    cfg = sync_from_portal(args.from_portal) if args.from_portal else json.loads(manifest.read_text(encoding="utf-8"))
    validate(cfg)
    path_doc = ROOT / "LEARNING_PATH.md"
    if not path_doc.is_file():
        print("[ERROR] Missing learning path", file=sys.stderr)
        return 1
    curriculum = path_doc.read_text(encoding="utf-8")
    for repo in cfg["repositories"]:
        if f"https://github.com/{cfg['owner']}/{repo['name']}" not in curriculum:
            print(f"[ERROR] Learning path missing {repo['name']}", file=sys.stderr)
            return 1
    readme = ROOT / "README.md"
    expected = generate_readme(cfg)
    if args.check:
        if readme.read_text(encoding="utf-8") != expected:
            print("[ERROR] README.md out of sync", file=sys.stderr)
            return 1
    else:
        if args.from_portal:
            manifest.write_text(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        readme.write_text(expected, encoding="utf-8", newline="\n")
    print(f"[OK] Profile README and learning path synced ({len(cfg['repositories'])} learning resources)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

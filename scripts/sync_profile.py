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
    lines = [
        f"# {md_text(cfg['name'])} · {md_text(cfg['nameZh'])}", "",
        "**Software Engineering · Nanchang University**  ",
        "Undergraduate, 2025 cohort", "",
        "I am developing foundations in mathematics, algorithms and software systems, with an interest in machine learning systems.", "",
        f"[Personal website]({portal}) · [中文]({portal}zh.html) · [Learning path](LEARNING_PATH.md)", "",
        "## Open learning resources", "",
        "A study collection spanning mathematical foundations, algorithms, statistical learning and model implementation.", "",
        "| Resource | Focus | Access |", "| --- | --- | --- |",
    ]
    for repo in cfg["repositories"]:
        source = f"https://github.com/{owner}/{repo['name']}"
        lines.append(f"| [{md_text(repo['title'])}]({source}) | {md_text(repo['focus'])} | [Read online]({safe_url(repo['liveUrl'])}) |")
    lines += [
        "", "**Provenance.** AI-assisted educational materials, not independently completed projects or original research. See the repositories for sources, verification status and limitations.", "",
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

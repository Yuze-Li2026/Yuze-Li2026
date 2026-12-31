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
        "Undergraduate student in software engineering at Nanchang University (2025 cohort).  ",
        "Interests: machine learning systems, algorithms and the mathematical foundations of computing.", "",
        f"[Personal website]({portal})", "",
        "## Open learning resources", "",
        "[Structured learning path and exit gates](LEARNING_PATH.md)", "",
        "These repositories are educational materials, not a portfolio of original research or independently completed projects. They are intended to support study, worked examples and reproducible practice.", "",
        "| Resource | Focus |", "| --- | --- |",
    ]
    for repo in cfg["repositories"]:
        source = f"https://github.com/{owner}/{repo['name']}"
        lines.append(f"| [{md_text(repo['title'])}]({source}) · [Reader]({safe_url(repo['liveUrl'])}) | {md_text(repo['focus'])} |")
    lines += [
        "", "AI tools assist with the preparation, organization, code and review of these learning resources. Consult each repository for its primary references, validation status and known limitations. The presence of a topic, exercise or implementation does not establish personal mastery or original authorship.",
        "", "## Personal profile", "",
        "This profile separates open educational resources from individual work. Personal projects and research outputs will be listed only when they have verifiable results and an accurate description of the author's contribution.",
        "", f"[中文个人主页]({portal}#zh)", "",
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

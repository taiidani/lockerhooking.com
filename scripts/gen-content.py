#!/usr/bin/env python3
"""One-time generator: converts archive/wix-scrape/content/*.json image lists
into Hugo front-matter YAML `images:` blocks for content/_index.md and the
content/galleries/*.md pages, so the ~65 scraped image entries don't need to
be hand-transcribed (and hand-transcription mistakes avoided).

Prints YAML snippets to stdout; paste into the relevant content file's front
matter. Does not write content files directly (front matter also contains
hand-written prose that this script shouldn't clobber).
"""
import json
from pathlib import Path

SRC = Path("archive/wix-scrape/content")


def yaml_str(s):
    if s is None:
        return None
    s = s.replace('"', '\\"')
    return f'"{s}"'


def emit(slug):
    data = json.loads((SRC / f"{slug}.json").read_text())
    lines = ["images:"]
    for img in data["images"]:
        lines.append(f"  - file: {yaml_str(img['localFile'])}")
        title = yaml_str(img.get("title"))
        lines.append(f"    title: {title if title else '\"\"'}")
        if img.get("description"):
            lines.append(f"    description: {yaml_str(img['description'])}")
    print(f"--- {slug} ---")
    print("\n".join(lines))
    print()


for slug in ["home", "locker-hooking", "felted-bowls", "fiber-art", "alaskan-stuffies"]:
    emit(slug)

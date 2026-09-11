#!/usr/bin/env python3
"""Resize scraped Wix originals from archive/wix-scrape/images into
static/images for the Hugo site. Caps the long edge at MAX_DIM and
re-encodes as quality-85 JPEG (PNG stays PNG if the source was PNG with
transparency) to keep the repo and page weight reasonable.
"""
from pathlib import Path
from PIL import Image

SRC = Path("archive/wix-scrape/images")
DST = Path("static/images")
MAX_DIM = 1200

GALLERIES = ["home", "about-me", "locker-hooking", "felted-bowls", "fiber-art", "alaskan-stuffies"]

def process(src: Path, dst: Path):
    dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        w, h = im.size
        scale = min(1.0, MAX_DIM / max(w, h))
        if dst.suffix.lower() == ".png" and im.mode == "RGBA":
            if scale < 1.0:
                im = im.resize((round(w * scale), round(h * scale)), Image.LANCZOS)
            im.save(dst, optimize=True)
        else:
            im = im.convert("RGB")
            if scale < 1.0:
                im = im.resize((round(w * scale), round(h * scale)), Image.LANCZOS)
            dst = dst.with_suffix(".jpg")
            im.save(dst, "JPEG", quality=85, optimize=True)

def main():
    for gallery in GALLERIES:
        src_dir = SRC / gallery
        if not src_dir.exists():
            continue
        for f in sorted(src_dir.iterdir()):
            dst = DST / gallery / f.name
            process(f, dst)
            print(f"{f} -> {dst.with_suffix('.jpg') if dst.suffix.lower() not in ('.png',) else dst}")

    # Site chrome: header banner + favicon source (kept as Donna's own custom
    # graphics, not the Wix stock background texture -- see archive SUMMARY notes).
    process(SRC / "_site-assets/header-logo-alaska-locker-hooking.jpg", DST / "site/header-banner.jpg")
    process(SRC / "_site-assets/favicon-source.jpg", DST / "site/favicon.jpg")

    # Home page hero photo + CZT badge graphic (also Donna's own photos/graphics).
    process(SRC / "_site-assets/home-hero-photo.jpg", DST / "home/hero-donna-crocheting.jpg")
    process(SRC / "_site-assets/czt-logo-badge.jpg", DST / "home/czt-logo-badge.jpg")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Make smaller WebP copies of blog photos.

Usage:
  python3 tools/optimize-images.py                      # everything in assets/img/posts
  python3 tools/optimize-images.py assets/img/posts/2026/12
  python3 tools/optimize-images.py --update-posts       # also point posts at the WebP copies

Photos are scaled down to fit --size and stripped of EXIF data (camera, GPS).
PNGs stay lossless, so text in screenshots stays sharp. Originals are kept.
Needs ImageMagick: brew install imagemagick
"""

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
TYPES = {".jpg", ".jpeg", ".png"}


def find_images(paths):
    found = set()
    for path in paths:
        path = Path(path).resolve()
        if not path.exists():
            sys.exit(f"Not found: {path}")
        if not path.is_relative_to(ROOT):
            sys.exit(f"Outside the blog folder: {path}")
        files = path.rglob("*") if path.is_dir() else [path]
        found.update(
            f for f in files
            if f.suffix.lower() in TYPES and not f.name.startswith(".")
        )
    return sorted(found)


def convert(src, dst, size, quality):
    tmp = dst.with_name(f".{dst.name}.tmp")
    options = (
        ["-define", "webp:lossless=true"]
        if src.suffix.lower() == ".png"
        else ["-quality", str(quality)]
    )
    try:
        subprocess.run(
            ["magick", str(src), "-auto-orient", "-resize", f"{size}x{size}>",
             # drop all metadata except the color profile
             "+profile", "!icc,*", *options, f"webp:{tmp}"],
            check=True,
        )
        if tmp.stat().st_size >= src.stat().st_size:
            return False
        tmp.replace(dst)
        return True
    finally:
        tmp.unlink(missing_ok=True)


def update_posts(converted):
    pages = [
        *ROOT.glob("_posts/**/*.md"), *ROOT.glob("_drafts/**/*.md"),
        *ROOT.glob("_tabs/*.md"), *ROOT.glob("*.md"),
    ]
    for page in pages:
        # newline="" keeps the file's own line endings
        with page.open(encoding="utf-8", newline="") as f:
            text = f.read()
        new, count = text, 0
        for src, dst in converted:
            old, webp = (p.relative_to(ROOT).as_posix() for p in (src, dst))
            for a, b in {(old, webp), (quote(old), quote(webp))}:
                new, n = re.subn(re.escape(a) + r"(?!\w)", lambda _: b, new)
                count += n
        if count:
            with page.open("w", encoding="utf-8", newline="") as f:
                f.write(new)
            print(f"updated {count} link(s) in {page.relative_to(ROOT)}")


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="*", default=[ROOT / "assets/img/posts"],
                        help="image files or folders")
    parser.add_argument("--size", type=int, default=1400,
                        help="longest side in pixels (default: 1400)")
    parser.add_argument("--quality", type=int, default=80,
                        help="WebP quality for JPEGs, 1-100 (default: 80)")
    parser.add_argument("--force", action="store_true",
                        help="redo images that already have a WebP copy")
    parser.add_argument("--update-posts", action="store_true",
                        help="change image links in posts and pages to the WebP copies")
    args = parser.parse_args()

    if not shutil.which("magick"):
        sys.exit("ImageMagick is missing. Install it with: brew install imagemagick")

    ready, taken, failed = [], {}, 0
    before = after = 0
    for src in find_images(args.paths):
        name = src.relative_to(ROOT)
        dst = src.with_suffix(".webp")
        if dst in taken:
            print(f"skipped {name}: {dst.name} is already used by {taken[dst].name}")
            continue
        taken[dst] = src

        fresh = dst.exists() and dst.stat().st_mtime >= src.stat().st_mtime
        if fresh and not args.force:
            ready.append((src, dst))
            continue
        try:
            smaller = convert(src, dst, args.size, args.quality)
        except subprocess.CalledProcessError:
            print(f"FAILED  {name}")
            failed += 1
            continue
        if not smaller:
            print(f"skipped {name}: WebP would not be smaller")
            continue
        old, new = src.stat().st_size, dst.stat().st_size
        before, after = before + old, after + new
        ready.append((src, dst))
        print(f"{old / 1000:6.0f} KB -> {new / 1000:4.0f} KB  {name}")

    if before:
        print(f"\nTotal: {before / 1e6:.1f} MB -> {after / 1e6:.1f} MB "
              f"({100 - 100 * after / before:.0f}% smaller)")
    else:
        print("Nothing new to convert.")
    if args.update_posts:
        update_posts(ready)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

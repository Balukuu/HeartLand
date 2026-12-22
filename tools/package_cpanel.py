#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds, checks, and packages the Heartland Advocates site for cPanel (public_html/).

    python3 tools/package_cpanel.py

Creates heartland-cpanel.zip at the repository root with deployable files at the zip root,
ready to upload and extract directly inside cPanel's public_html/ directory.
Stdlib only.
"""
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_ZIP = ROOT / "heartland-cpanel.zip"
REQUIRED_ROOT_FILES = [".htaccess", "index.html", "404.html", "robots.txt", "sitemap.xml"]
DEPLOY_DIRS = ["about", "book", "capabilities", "careers", "contact", "insights", "people", "sectors", "assets", "images", "articles"]
SKIP_NAMES = {".DS_Store", "__MACOSX", "__pycache__"}


def run_step(script_name):
    script = ROOT / "tools" / script_name
    subprocess.run([sys.executable, str(script)], cwd=ROOT, check=True)


def should_skip(path):
    return any(part in SKIP_NAMES for part in path.parts)


def collect_files():
    files = []
    for name in REQUIRED_ROOT_FILES:
        p = ROOT / name
        if not p.is_file():
            raise FileNotFoundError(f"Missing required deploy file: {name}")
    seen = set()
    for p in sorted(list(ROOT.glob("*.html")) + [ROOT / ".htaccess", ROOT / "robots.txt", ROOT / "sitemap.xml"]):
        if p.is_file() and p not in seen:
            files.append(p)
            seen.add(p)
    for d in DEPLOY_DIRS:
        base = ROOT / d
        if not base.is_dir():
            raise FileNotFoundError(f"Missing required deploy directory: {d}/")
        for p in sorted(base.rglob("*")):
            if p.is_file() and not should_skip(p.relative_to(ROOT)) and p not in seen:
                files.append(p)
                seen.add(p)
    return files


def main():
    run_step("build.py")
    run_step("check.py")

    files = collect_files()
    if OUT_ZIP.exists():
        OUT_ZIP.unlink()

    with zipfile.ZipFile(OUT_ZIP, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for p in files:
            zf.write(p, arcname=p.relative_to(ROOT).as_posix())

    size_mb = OUT_ZIP.stat().st_size / (1024 * 1024)
    print(f"\nPackaged {len(files)} files into {OUT_ZIP.name} ({size_mb:.2f} MB)")


if __name__ == "__main__":
    main()

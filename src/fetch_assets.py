#!/usr/bin/env python3
"""Download vendor assets (original lbdl.pdf and static Noto Sans KR fonts)."""

from __future__ import annotations

import argparse
import shutil
import sys
import urllib.request
from pathlib import Path

ASSETS: dict[str, tuple[str, str]] = {
    "lbdl.pdf": (
        "https://fleuret.org/public/lbdl.pdf",
        "Original PDF (The Little Book of Deep Learning)",
    ),
    "NotoSansKR-Regular.ttf": (
        "https://fonts.gstatic.com/s/notosanskr/v40/PbyxFmXiEBPT4ITbgNA5Cgms3VYcOA-vvnIzzuoyeLQ.ttf",
        "Static Noto Sans KR Regular TTF",
    ),
    "NotoSansKR-Bold.ttf": (
        "https://fonts.gstatic.com/s/notosanskr/v40/PbyxFmXiEBPT4ITbgNA5Cgms3VYcOA-vvnIzzg01eLQ.ttf",
        "Static Noto Sans KR Bold TTF",
    ),
}


def download_file(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": "lbdl-ko-asset-fetcher/0.1"})
    with urllib.request.urlopen(req, timeout=60) as resp, tmp.open("wb") as out:
        shutil.copyfileobj(resp, out)
    tmp.replace(dest)


def main() -> int:
    parser = argparse.ArgumentParser(description="Fetch vendor PDF and static Korean fonts.")
    parser.add_argument("--vendor-dir", default="vendor", help="Target directory (default: vendor)")
    parser.add_argument("--force", action="store_true", help="Re-download even if file exists")
    args = parser.parse_args()

    vendor_dir = Path(args.vendor_dir)
    for filename, (url, label) in ASSETS.items():
        dest = vendor_dir / filename
        if dest.exists() and dest.stat().st_size > 0 and not args.force:
            print(f"[skip] {dest} already exists ({dest.stat().st_size:,} bytes)")
            continue
        print(f"[fetch] {label} -> {dest}")
        try:
            download_file(url, dest)
        except Exception as exc:
            print(f"[error] failed to download {url}: {exc}", file=sys.stderr)
            return 1
        print(f"[ok] {dest} ({dest.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Automated QA checks and visual regression PNG rendering for lbdl-ko."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pymupdf


def parse_pages(spec: str) -> list[int]:
    if not spec:
        return []
    out: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            s, e = part.split("-", 1)
            out.extend(range(int(s), int(e) + 1))
        else:
            out.append(int(part))
    return sorted(set(out))


def main() -> int:
    parser = argparse.ArgumentParser(description="Run QA checks on built Korean PDF.")
    parser.add_argument("--orig", required=True, help="Original English PDF")
    parser.add_argument("--built", required=True, help="Built Korean PDF")
    parser.add_argument("--report", required=True, help="Build report JSON")
    parser.add_argument("--trans", nargs="+", required=True, help="Translation JSON files")
    parser.add_argument("--render-pages", default="", help="Pages to render as 150 DPI PNGs")
    parser.add_argument("--render-dir", default="dist/qa", help="Directory for QA PNGs")
    args = parser.parse_args()

    errors: list[str] = []

    orig_doc = pymupdf.open(args.orig)
    built_doc = pymupdf.open(args.built)

    # 1. Page count match
    if len(orig_doc) != len(built_doc):
        errors.append(f"Page count mismatch: orig={len(orig_doc)}, built={len(built_doc)}")

    # 2. Build report overflow check
    report = json.loads(Path(args.report).read_text(encoding="utf-8"))
    if report.get("overflow_count", 0) > 0:
        errors.append(
            f"Text box overflows detected: {report['overflow_count']} "
            f"({[o['id'] for o in report.get('overflows', [])]})"
        )

    if report.get("unmapped_link_count", 0) > 0:
        errors.append(
            f"Unmapped links detected: {report['unmapped_link_count']} "
            f"({report.get('unmapped_links', [])[:10]})"
        )

    # 3. Missing target check in translation JSONs
    missing_targets: list[str] = []
    for tpath in args.trans:
        data = json.loads(Path(tpath).read_text(encoding="utf-8"))
        for rec in data:
            if rec.get("allow_replace") and not rec.get("target", "").strip():
                missing_targets.append(f"{Path(tpath).name}:{rec['id']}")
    if missing_targets:
        errors.append(f"Missing targets for allow_replace=true: {missing_targets}")

    # 4. Unicode replacement char (\ufffd) & internal link preservation
    orig_links = sum(len(p.get_links()) for p in orig_doc)
    built_links = sum(len(p.get_links()) for p in built_doc)
    if built_links < orig_links:
        errors.append(f"PDF internal links lost: orig={orig_links}, built={built_links}")

    bad_unicode_pages: list[int] = []
    for idx, page in enumerate(built_doc, start=1):
        if "\ufffd" in page.get_text("text"):
            bad_unicode_pages.append(idx)
    if bad_unicode_pages:
        errors.append(f"Unicode replacement char (\\ufffd) found on pages: {bad_unicode_pages}")

    # 5. Render side-by-side QA comparison PNGs (orig left | built right) at 150 DPI
    rendered: list[str] = []
    render_pages = parse_pages(args.render_pages)
    if render_pages:
        render_dir = Path(args.render_dir)
        render_dir.mkdir(parents=True, exist_ok=True)
        for pno in render_pages:
            if 1 <= pno <= len(built_doc):
                orig_page = orig_doc[pno - 1]
                built_page = built_doc[pno - 1]
                w = orig_page.rect.width
                h = orig_page.rect.height
                gap = 8.0
                comp_doc = pymupdf.open()
                comp_page = comp_doc.new_page(width=w * 2 + gap, height=h)
                comp_page.show_pdf_page(pymupdf.Rect(0, 0, w, h), orig_doc, pno - 1)
                comp_page.show_pdf_page(pymupdf.Rect(w + gap, 0, w * 2 + gap, h), built_doc, pno - 1)
                comp_page.draw_line(
                    pymupdf.Point(w + gap / 2, 0),
                    pymupdf.Point(w + gap / 2, h),
                    color=(0.75, 0.75, 0.75),
                    width=1.0,
                )
                pix = comp_page.get_pixmap(dpi=150)
                out_png = render_dir / f"compare_p{pno:03d}.png"
                pix.save(out_png)
                comp_doc.close()
                rendered.append(str(out_png))

    orig_doc.close()
    built_doc.close()

    print(
        f"QA summary: pages={report.get('pages')}, replaced={report.get('replaced_count')}, "
        f"overflows={report.get('overflow_count')}, low_scale(<0.62)={report.get('low_scale_count')}, "
        f"unmapped_links={report.get('unmapped_link_count', 0)}, "
        f"links={built_links}/{orig_links}, rendered_pngs={len(rendered)}"
    )
    if report.get("low_scale"):
        print("Low scale (<0.62) items:", report["low_scale"])

    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1

    print("[PASS] All QA checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

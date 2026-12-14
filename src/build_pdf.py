#!/usr/bin/env python3
"""Build Korean-translated PDF using PyMuPDF insert_htmlbox for rich typography (<u>, <sub>, <sup>)."""

from __future__ import annotations

import argparse
import html
import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

import pymupdf

ALLOWED_TAGS_RE = re.compile(r"<(/?)(u|b|i|sub|sup|br)(\s*/?)>", re.IGNORECASE)
CITATION_RE = re.compile(r"\[([^\]]+)\]")
REF_RE = re.compile(r"(§\s*\d+(?:\.\d+)?|(?:그림|표|식)\s*\d+\.\d+)(?!\d|\s*:)")
NUM_REF_RE = re.compile(r"^\d+(?:\.\d+)?$")


def build_link_search_queries(lk_text: str, prefix_text: str) -> list[str]:
    """Build prioritized Korean/citation search strings for remapping a redacted PDF link."""
    raw = " ".join(lk_text.split())
    clean = raw.strip(" .,;:()[]")
    if not clean:
        return []
    queries: list[str] = []
    if NUM_REF_RE.match(clean):
        pref = prefix_text.lower()
        if "figure" in pref or "fig." in pref:
            queries.extend([f"그림 {clean}", clean])
        elif "table" in pref:
            queries.extend([f"표 {clean}", clean])
        elif "equation" in pref or "eq." in pref:
            queries.extend([f"식 {clean}", clean])
        elif "chapter" in pref:
            queries.extend([f"{clean}장", f"제{clean}장", f"§ {clean}", clean])
        elif "§" in prefix_text:
            queries.extend([f"§ {clean}", clean])
        else:
            queries.extend([f"그림 {clean}", f"표 {clean}", f"식 {clean}", f"§ {clean}", f"{clean}장", clean])
    else:
        queries.append(clean)
        if raw != clean:
            queries.append(raw)
        # Fallback for multi-word citations that wrap across lines in Korean
        words = [w.strip(" .,;:()[]") for w in clean.split() if len(w.strip(" .,;:()[]")) >= 3]
        if len(words) >= 2:
            queries.append(words[0])
            queries.append(words[-1])
    # Deduplicate preserving order
    return list(dict.fromkeys(queries))


def style_references(escaped_text: str) -> str:
    """Color citation contents inside [...] and in-text section/figure/table/equation refs in hyperref blue."""
    def _color_citation(m: re.Match[str]) -> str:
        inner = m.group(1)
        parts = [f'<span class="ref">{p.strip()}</span>' for p in inner.split(";")]
        return "[" + "; ".join(parts) + "]"

    out = CITATION_RE.sub(_color_citation, escaped_text)
    out = REF_RE.sub(r'<span class="ref">\1</span>', out)
    return out


def sanitize_html_fragment(text: str) -> str:
    """Escape raw text while preserving allowed inline formatting tags (<u>, <b>, <i>, <sub>, <sup>)."""
    tokens: list[str] = []
    pos = 0
    for m in ALLOWED_TAGS_RE.finditer(text):
        tokens.append(style_references(html.escape(text[pos : m.start()])))
        tokens.append(f"<{m.group(1)}{m.group(2).lower()}>")
        pos = m.end()
    tokens.append(style_references(html.escape(text[pos:])))
    return "".join(tokens)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Korean PDF from translation JSON shards.")
    parser.add_argument("--pdf", required=True, help="Source English PDF")
    parser.add_argument("--in", dest="inputs", nargs="+", required=True, help="Translation JSON files")
    parser.add_argument("--font", required=True, help="Regular Korean font (TTF/OTF)")
    parser.add_argument("--font-bold", default=None, help="Bold Korean font (TTF/OTF)")
    parser.add_argument("--report", default="dist/build_report.json", help="Build report JSON path")
    parser.add_argument("--out", required=True, help="Output PDF path")
    args = parser.parse_args()

    font_regular_path = Path(args.font).resolve()
    font_bold_path = Path(args.font_bold).resolve() if args.font_bold else font_regular_path
    archive = pymupdf.Archive(str(font_regular_path.parent))

    by_page: dict[int, list[dict[str, Any]]] = defaultdict(list)
    total_entries = 0
    for inp in args.inputs:
        data = json.loads(Path(inp).read_text(encoding="utf-8"))
        for rec in data:
            total_entries += 1
            if rec.get("allow_replace") and rec.get("target", "").strip():
                by_page[int(rec["page"])].append(rec)

    doc = pymupdf.open(args.pdf)
    overflows: list[dict[str, Any]] = []
    low_scale: list[dict[str, Any]] = []
    unmapped_links: list[dict[str, Any]] = []
    replaced = 0

    base_font_css = f"""
    @font-face {{
        font-family: "NotoKR";
        src: url("{font_regular_path.name}");
        font-weight: normal;
    }}
    @font-face {{
        font-family: "NotoKR";
        src: url("{font_bold_path.name}");
        font-weight: bold;
    }}
    u {{
        text-decoration: underline;
    }}
    .ref {{
        color: #1a45b0;
    }}
    """

    for page_num, items in sorted(by_page.items()):
        page = doc[page_num - 1]
        item_rects = [pymupdf.Rect(rec["bbox"]) for rec in items]
        saved_links = []
        for lk in page.get_links():
            lk_rect = pymupdf.Rect(lk["from"])
            lk_text = page.get_text("text", clip=lk_rect).strip()
            prefix_rect = pymupdf.Rect(
                max(0.0, lk_rect.x0 - 48.0),
                lk_rect.y0 - 1.0,
                lk_rect.x0 + 2.0,
                lk_rect.y1 + 1.0,
            )
            prefix_text = page.get_text("text", clip=prefix_rect).strip()
            saved_links.append((lk, lk_text, prefix_text))

        # Pass 1: redact target bboxes with transparent fill; remove underlines covered by text bbox
        for rec in items:
            rect = pymupdf.Rect(rec["bbox"])
            redact_rect = pymupdf.Rect(rect.x0 - 1.0, rect.y0, rect.x1 + 2.0, rect.y1 + 2.5)
            page.add_redact_annot(redact_rect, fill=False)

        page.apply_redactions(
            images=pymupdf.PDF_REDACT_IMAGE_NONE,
            graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED,
        )

        # Also remove any surviving links that overlap a replaced block so they get remapped
        for lk in list(page.get_links()):
            lk_rect = pymupdf.Rect(lk["from"])
            if any(lk_rect.intersects(r) for r in item_rects):
                page.delete_link(lk)

        remaining_links = page.get_links()
        remaining_rects = {tuple(round(v, 1) for v in lk["from"]) for lk in remaining_links}
        removed_links = [
            (lk, lk_text, prefix_text)
            for lk, lk_text, prefix_text in saved_links
            if tuple(round(v, 1) for v in lk["from"]) not in remaining_rects
        ]

        # Pass 2: insert Korean HTML text with automatic scaling
        for rec in items:
            rect = pymupdf.Rect(rec["bbox"])
            insert_rect = pymupdf.Rect(rect.x0, rect.y0, rect.x1, rect.y1 + 2.0)
            is_bold = bool(rec.get("is_bold", False))
            base_size = float(rec.get("font_size", 9.0))
            min_scale = float(rec.get("min_font_scale", 0.58))
            line_height = rec.get("line_height", 1.28)
            align = str(rec.get("align", "left")).lower()

            css = (
                base_font_css
                + f"""
                body {{
                    font-family: "NotoKR", sans-serif;
                    font-size: {base_size}pt;
                    font-weight: {"bold" if is_bold else "normal"};
                    line-height: {line_height};
                    text-align: {align};
                    margin: 0;
                    padding: 0;
                    color: #000000;
                }}
                """
            )
            html_body = sanitize_html_fragment(rec["target"])
            spare_height, used_scale = page.insert_htmlbox(
                insert_rect,
                html_body,
                css=css,
                archive=archive,
                scale_low=min_scale,
            )
            replaced += 1
            if spare_height < 0:
                overflows.append(
                    {
                        "id": rec["id"],
                        "page": page_num,
                        "rem": round(float(spare_height), 2),
                        "scale": round(float(used_scale), 3),
                        "bbox": rec["bbox"],
                    }
                )
            if used_scale < 0.62:
                low_scale.append(
                    {
                        "id": rec["id"],
                        "page": page_num,
                        "scale": round(float(used_scale), 3),
                        "base_size": base_size,
                    }
                )

        # Pass 3: restore & remap removed links to their new Korean text positions
        used_rects: list[pymupdf.Rect] = []
        for lk, lk_text, prefix_text in removed_links:
            new_rect = None
            orig_y = lk["from"].y0
            for query in build_link_search_queries(lk_text, prefix_text):
                candidates = page.search_for(query)
                candidates = [
                    c for c in candidates
                    if not any(abs(c.x0 - u.x0) < 2 and abs(c.y0 - u.y0) < 2 for u in used_rects)
                ]
                if candidates:
                    new_rect = min(candidates, key=lambda c: abs(c.y0 - orig_y))
                    used_rects.append(new_rect)
                    break
            if new_rect is not None:
                lk = dict(lk)
                lk["from"] = new_rect
            else:
                unmapped_links.append(
                    {
                        "page": page_num,
                        "orig_text": lk_text,
                        "prefix": prefix_text,
                        "dest_page": lk.get("page"),
                    }
                )
            page.insert_link(lk)

    if font_regular_path.suffix.lower() == ".ttf" and font_bold_path.suffix.lower() == ".ttf":
        doc.subset_fonts()
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(out_path, garbage=3, deflate=True)
    page_count = len(doc)
    doc.close()

    report = {
        "output_pdf": str(out_path),
        "pages": page_count,
        "total_entries": total_entries,
        "replaced_count": replaced,
        "overflow_count": len(overflows),
        "overflows": overflows,
        "low_scale_count": len(low_scale),
        "low_scale": low_scale,
        "unmapped_link_count": len(unmapped_links),
        "unmapped_links": unmapped_links,
    }
    report_path = Path(args.report)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(
        f"Built {out_path} ({page_count} pages): replaced={replaced}, "
        f"overflows={len(overflows)}, low_scale(<0.62)={len(low_scale)}, "
        f"unmapped_links={len(unmapped_links)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

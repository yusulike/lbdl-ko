#!/usr/bin/env python3
"""Extract text blocks from lbdl.pdf into chapter translation JSON shards."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

import pymupdf

MATH_FONT_PREFIXES = (
    "CMMI",
    "CMR",
    "CMSY",
    "CMEX",
    "CMSS",
    "MSBM",
    "STIX",
    "dsrom",
)

COMPOUND_HYPHEN_WORDS = {
    "hyper-parameter",
    "hyper-parameters",
    "self-attention",
    "self-supervised",
    "pre-trained",
    "pre-training",
    "non-parametric",
    "non-linear",
    "multi-layer",
    "multi-head",
    "cross-validation",
    "cross-entropy",
    "mini-batch",
    "mini-batches",
    "end-to-end",
    "state-of-the-art",
    "real-time",
    "fine-tuning",
    "fine-tuned",
    "auto-encoder",
    "auto-regressive",
    "semi-supervised",
    "one-hot",
    "high-dimensional",
    "low-dimensional",
    "real-valued",
    "hand-crafted",
    "ground-truth",
    "feed-forward",
    "skip-connection",
}


def strip_subset_prefix(font_name: str) -> str:
    if "+" in font_name:
        return font_name.split("+", 1)[1]
    return font_name


def is_math_font(font_name: str) -> bool:
    base = strip_subset_prefix(font_name)
    return base.startswith(MATH_FONT_PREFIXES) or "Math" in base


def is_bold_font(font_name: str) -> bool:
    base = strip_subset_prefix(font_name)
    return base.endswith("TB") or base.endswith("TBI") or "Bold" in base


def normalize_text(lines: list[str]) -> str:
    """Join lines and de-hyphenate line breaks while preserving compound words."""
    merged = ""
    for raw in lines:
        line = re.sub(r"\s+", " ", raw).strip()
        if not line:
            continue
        if not merged:
            merged = line
            continue
        if merged.endswith("-"):
            # Check if the hyphenated token is a known compound word
            last_word = merged.rsplit(" ", 1)[-1]
            first_word = line.split(" ", 1)[0]
            candidate = (last_word + first_word).lower().rstrip(".,;:?!)")
            if candidate in COMPOUND_HYPHEN_WORDS:
                merged = merged + line
            else:
                merged = merged[:-1] + line
        else:
            merged = merged + " " + line
    return re.sub(r"\s+", " ", merged).strip()


def is_short_protected_token(text: str) -> bool:
    """Protect page numbers, bare numbers, single variables, and short diagram tokens."""
    t = text.strip()
    if not t:
        return True
    # Pure digits / page numbers / section numbers like "1.1" or "11"
    if re.fullmatch(r"[\d.\-–—§\s]+", t):
        return True
    # Short variable/equation-like tokens (e.g., "x", "p=2", "Q, K, V")
    if len(t) <= 3:
        return True
    # Short single-word technical/diagram label without sentence punctuation
    words = t.split()
    if len(words) == 1 and len(t) <= 10 and not t.endswith("."):
        return True
    return False


def parse_page_range(spec: str, total_pages: int) -> list[int]:
    pages: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if "-" in part:
            start_s, end_s = part.split("-", 1)
            start, end = int(start_s), int(end_s)
            pages.extend(range(max(1, start), min(total_pages, end) + 1))
        else:
            p = int(part)
            if 1 <= p <= total_pages:
                pages.append(p)
    return sorted(set(pages))


def rects_overlap(a: list[float], b: list[float], margin: float = 0.5) -> bool:
    return not (
        a[2] <= b[0] + margin
        or b[2] <= a[0] + margin
        or a[3] <= b[1] + margin
        or b[3] <= a[1] + margin
    )


def extract_pages(pdf_path: Path, page_numbers: list[int]) -> list[dict[str, Any]]:
    doc = pymupdf.open(pdf_path)
    records: list[dict[str, Any]] = []

    for page_num in page_numbers:
        page = doc[page_num - 1]
        page_dict = page.get_text("dict")
        page_blocks: list[dict[str, Any]] = []

        for bi, block in enumerate(page_dict.get("blocks", [])):
            if block.get("type") != 0:
                continue

            lines_text: list[str] = []
            span_sizes: list[tuple[float, int]] = []
            bold_chars = 0
            total_chars = 0
            has_math = False

            seen_spans: list[tuple[str, float, float]] = []
            for line in block.get("lines", []):
                line_parts: list[str] = []
                for span in line.get("spans", []):
                    txt = span.get("text", "")
                    stripped = txt.strip()
                    if not stripped:
                        line_parts.append(txt)
                        continue
                    sbbox = span.get("bbox", [0.0, 0.0, 0.0, 0.0])
                    sx0, sy0 = float(sbbox[0]), float(sbbox[1])
                    # Deduplicate LaTeX contour/faux-bold repeated spans across lines in the block
                    if any(
                        s_txt == stripped and abs(s_x - sx0) <= 3.0 and abs(s_y - sy0) <= 3.0
                        for s_txt, s_x, s_y in seen_spans
                    ):
                        continue
                    seen_spans.append((stripped, sx0, sy0))
                    font = span.get("font", "")
                    size = float(span.get("size", 9.0))
                    n_chars = len(stripped)
                    total_chars += n_chars
                    span_sizes.append((size, n_chars))
                    if is_math_font(font):
                        has_math = True
                    if is_bold_font(font):
                        bold_chars += n_chars
                    line_parts.append(txt)
                joined = "".join(line_parts)
                if joined.strip():
                    lines_text.append(joined)

            source = normalize_text(lines_text)
            if not source:
                continue

            # Weighted dominant font size
            if span_sizes:
                dominant_size = round(
                    sum(s * c for s, c in span_sizes) / max(1, sum(c for _, c in span_sizes)), 2
                )
            else:
                dominant_size = 9.0

            is_bold = (bold_chars / max(1, total_chars)) >= 0.6 or dominant_size >= 11.5
            bbox = [round(float(v), 2) for v in block["bbox"]]

            # Stage 1 conservative protection: protect math-font blocks and short tokens
            allow_replace = (not has_math) and (not is_short_protected_token(source))

            page_blocks.append(
                {
                    "id": f"p{page_num}-b{bi}",
                    "page": page_num,
                    "bbox": bbox,
                    "font_size": dominant_size,
                    "is_bold": is_bold,
                    "has_inline_math": has_math,
                    "allow_replace": allow_replace,
                    "source": source,
                    "target": "",
                }
            )

        # Check bbox overlap between replaceable blocks and protected blocks on the same page
        protected_bboxes = [b["bbox"] for b in page_blocks if not b["allow_replace"]]
        for b in page_blocks:
            if b["allow_replace"]:
                if any(rects_overlap(b["bbox"], pb) for pb in protected_bboxes):
                    b["allow_replace"] = False
                    b["protected_reason"] = "bbox_overlap_with_protected"

        records.extend(page_blocks)

    return records


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract text blocks from PDF to JSON.")
    parser.add_argument("--pdf", required=True, help="Path to source PDF")
    parser.add_argument("--pages", required=True, help="Page range, e.g. 11-19 or 1,2,11-19")
    parser.add_argument("--out", required=True, help="Output JSON path")
    args = parser.parse_args()

    pdf_path = Path(args.pdf)
    doc = pymupdf.open(pdf_path)
    page_numbers = parse_page_range(args.pages, len(doc))
    doc.close()

    records = extract_pages(pdf_path, page_numbers)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    replaceable = sum(1 for r in records if r["allow_replace"])
    math_blocks = sum(1 for r in records if r["has_inline_math"])
    print(
        f"Extracted {len(records)} blocks from pp. {args.pages} -> {out_path} "
        f"(replaceable={replaceable}, math_protected={math_blocks}, other_protected={len(records) - replaceable - math_blocks})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

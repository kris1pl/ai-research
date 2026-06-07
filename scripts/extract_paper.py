#!/usr/bin/env python3
"""Extract text from a research paper PDF into markdown files."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import fitz
import yaml

APPENDIX_C_MARKERS = ("C. Algorithms", "Appendix C Algorithms", "Appendix C")
APPENDIX_C_END_MARKERS = ("D. Benchmark", "Appendix D", "APPENDIX D")
APPENDIX_L_MARKERS = ("L. Prompts for DS-STAR", "L. Prompts", "Appendix L")
APPENDIX_L_END_MARKERS = ("M. Prompts for DS-STAR+", "M. Prompts", "Appendix M")
APPENDIX_M_MARKERS = ("M. Prompts for DS-STAR+", "M. Prompts", "Appendix M")
APPENDIX_M_END_MARKERS = ("References", "REFERENCES", "N. ")


def extract_text(pdf_path: Path) -> str:
    doc = fitz.open(pdf_path)
    pages = [page.get_text() for page in doc]
    doc.close()
    return "\n\n".join(pages)


def extract_section(full_text: str, start_markers: tuple[str, ...], end_markers: tuple[str, ...] | None = None) -> str:
    start_idx = -1
    for marker in start_markers:
        idx = full_text.find(marker)
        if idx != -1:
            start_idx = idx
            break
    if start_idx == -1:
        return ""

    if end_markers:
        end_idx = len(full_text)
        search_from = start_idx + len(start_markers[0])
        for marker in end_markers:
            idx = full_text.find(marker, search_from)
            if idx != -1:
                end_idx = min(end_idx, idx)
        return full_text[start_idx:end_idx].strip()
    return full_text[start_idx:].strip()


def guess_metadata(full_text: str, slug: str) -> dict:
    title_match = re.search(
        r"^DS-STAR: Data Science Agent[^\n]+",
        full_text,
        re.MULTILINE,
    )
    if not title_match:
        title_match = re.search(r"^#\s+(.+)$", full_text, re.MULTILINE)
    title = title_match.group(0).strip() if title_match else slug
    arxiv_match = re.search(r"arXiv:(\d+\.\d+)", full_text)
    return {
        "slug": slug,
        "title": title,
        "arxiv": arxiv_match.group(1) if arxiv_match else None,
        "source_pdf": f"{slug}.pdf",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract paper PDF to markdown")
    parser.add_argument("pdf", type=Path, help="Path to PDF file")
    parser.add_argument("--slug", help="Paper slug (default: parent dir name)")
    parser.add_argument(
        "--out",
        type=Path,
        help="Output extracted/ directory (default: pdf parent / extracted)",
    )
    args = parser.parse_args()

    pdf_path = args.pdf.resolve()
    slug = args.slug or pdf_path.parent.name
    out_dir = args.out or pdf_path.parent / "extracted"
    out_dir.mkdir(parents=True, exist_ok=True)

    full_text = extract_text(pdf_path)
    (out_dir / "full.md").write_text(full_text, encoding="utf-8")

    appendix_c = extract_section(full_text, APPENDIX_C_MARKERS, APPENDIX_C_END_MARKERS)
    if appendix_c:
        (out_dir / "appendix-c.md").write_text(appendix_c, encoding="utf-8")

    appendix_l = extract_section(full_text, APPENDIX_L_MARKERS, APPENDIX_L_END_MARKERS)
    if appendix_l:
        (out_dir / "appendix-l.md").write_text(appendix_l, encoding="utf-8")

    appendix_m = extract_section(full_text, APPENDIX_M_MARKERS, APPENDIX_M_END_MARKERS)
    if appendix_m:
        (out_dir / "appendix-m.md").write_text(appendix_m, encoding="utf-8")

    metadata = guess_metadata(full_text, slug)
    metadata["pdf_path"] = str(pdf_path.relative_to(pdf_path.parent.parent.parent))
    with open(out_dir / "metadata.yaml", "w") as f:
        yaml.dump(metadata, f, allow_unicode=True, default_flow_style=False)

    print(f"Extracted to {out_dir}")
    print(f"  full.md: {len(full_text)} chars")
    if appendix_c:
        print(f"  appendix-c.md: {len(appendix_c)} chars")


if __name__ == "__main__":
    main()

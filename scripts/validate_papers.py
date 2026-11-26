#!/usr/bin/env python3
"""Validate GEO & AEO paper catalog CSV, BibTeX entries, SVG banner, CITATION.cff, and local Markdown links."""

from __future__ import annotations

import csv
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def strip_fenced_code(md: str) -> str:
    return re.sub(r"```[\s\S]*?```", "", md)


def validate_csv(errors: list[str]) -> int:
    csv_path = ROOT / "papers" / "geo-aeo-papers-2023-2026.csv"
    if not csv_path.is_file():
        errors.append("Missing papers/geo-aeo-papers-2023-2026.csv")
        return 0
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    if len(rows) < 25:
        errors.append(f"Expected at least 25 rows in CSV, got {len(rows)}")
    width = len(rows[0])
    seen_urls: set[str] = set()
    for idx, row in enumerate(rows, start=1):
        if len(row) != width:
            errors.append(f"CSV row {idx}: expected {width} cols, got {len(row)}")
        if any(cell.strip() == "" for cell in row):
            errors.append(f"CSV row {idx}: contains empty cell")
        if idx > 1:
            url = row[5].strip()
            if not url.startswith("https://"):
                errors.append(f"CSV row {idx}: invalid canonical URL '{url}'")
            if url in seen_urls:
                errors.append(f"CSV row {idx}: duplicate canonical URL '{url}'")
            seen_urls.add(url)
    return len(rows) - 1


def validate_bibtex(errors: list[str]) -> int:
    bib_path = ROOT / "papers" / "references.bib"
    if not bib_path.is_file():
        errors.append("Missing papers/references.bib")
        return 0
    text = bib_path.read_text(encoding="utf-8")
    entries = re.findall(r"^@\w+\{([^,\s]+),", text, flags=re.MULTILINE)
    if len(entries) < 24:
        errors.append(f"Expected >= 24 BibTeX entries, found {len(entries)}")
    if len(entries) != len(set(entries)):
        errors.append("Duplicate BibTeX citation keys detected in papers/references.bib")
    if text.count("{") != text.count("}"):
        errors.append(
            f"Unbalanced braces in papers/references.bib: '{{'={text.count('{')} vs '}}'={text.count('}')}"
        )
    return len(entries)


def validate_svgs(errors: list[str]) -> int:
    svgs = sorted((ROOT / "assets").glob("*.svg"))
    if not svgs:
        errors.append("No SVG files found in assets/")
        return 0
    for svg in svgs:
        try:
            ET.fromstring(svg.read_text(encoding="utf-8"))
        except ET.ParseError as exc:
            errors.append(f"{svg.relative_to(ROOT)}: invalid SVG XML ({exc})")
    return len(svgs)


def validate_citation(errors: list[str]) -> None:
    cff = ROOT / "CITATION.cff"
    if not cff.is_file():
        errors.append("Missing CITATION.cff")
        return
    txt = cff.read_text(encoding="utf-8")
    for key in ("cff-version:", "title:", "repository-code:", "license:"):
        if key not in txt:
            errors.append(f"CITATION.cff missing '{key}'")


def validate_markdown_links(errors: list[str]) -> int:
    md_files = sorted(ROOT.rglob("*.md"))
    md_link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    html_attr_re = re.compile(r'\b(?:href|src)="([^"]+)"')
    checked = 0
    for md_path in md_files:
        clean = strip_fenced_code(md_path.read_text(encoding="utf-8"))
        for raw in md_link_re.findall(clean) + html_attr_re.findall(clean):
            target = raw.strip().split()[0]
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel = target.split("#", 1)[0]
            if not rel:
                continue
            checked += 1
            if not (md_path.parent / rel).resolve().exists():
                errors.append(f"{md_path.relative_to(ROOT)}: broken relative path '{raw}'")
    return checked


def main() -> int:
    errors: list[str] = []
    n_papers = validate_csv(errors)
    n_bib = validate_bibtex(errors)
    n_svg = validate_svgs(errors)
    validate_citation(errors)
    n_links = validate_markdown_links(errors)

    if errors:
        print("Validation failed:", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    print(
        f"OK: validated {n_papers} CSV paper records, {n_bib} BibTeX entries, "
        f"{n_svg} SVG assets, CITATION.cff, and {n_links} local links."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

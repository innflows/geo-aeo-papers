#!/usr/bin/env python3
"""Discover newly published GEO, AEO, and Conversational SEO papers from arXiv & OpenAlex.

Queries both:
  1. arXiv API (preprints in CS.IR / CS.CL / CS.AI / CS.CY)
  2. OpenAlex API (peer-reviewed ACM, ACL, OpenReview, IEEE, Crossref & preprints)

Automatically deduplicates against papers/geo-aeo-papers-2023-2026.csv, filters out
non-IR 'geo-*' false positives (geoscience, satellite geo-localization, LIGO-GEO),
and emits a ready-to-review Markdown + BibTeX digest.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "papers" / "geo-aeo-papers-2023-2026.csv"
UA = "innflows-geo-aeo-papers-radar/1.0 (mailto:support@innflows.com)"

ARXIV_QUERY = (
    'all:"Generative Engine Optimization" '
    'OR all:"Answer Engine Optimization" '
    'OR all:"AI crawlers" '
    'OR all:"AI Overviews" '
    'OR all:"llms.txt"'
)
OPENALEX_QUERIES = [
    '"Generative Engine Optimization"',
    '"Answer Engine Optimization"',
    '"Conversational SEO"',
]

POSITIVE_TERMS = (
    "generative engine",
    "answer engine",
    "conversational seo",
    "conversational search engine",
    "generative search",
    "citation",
    "ai search",
    "ai crawler",
    "ai overviews",
    "llms.txt",
    "llm-enhanced search",
    "search-augmented",
)

NEGATIVE_TERMS = (
    "geo-localization",
    "geolocalization",
    "satellite imagery",
    "gravitational-wave",
    "ligo",
    "geodesic",
    "hydrocarbon",
    "seismic",
    "inverse kinematics",
    "partial differential",
    "uav",
)

NS = {
    "a": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
}


def norm_title(title: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", title.lower())


def load_existing() -> tuple[set[str], set[str]]:
    known_ids: set[str] = set()
    known_titles: set[str] = set()
    if not CSV_PATH.is_file():
        return known_ids, known_titles
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            known_ids.add(row["paper_id"].strip().lower())
            known_titles.add(norm_title(row["title"]))
            url = row["canonical_url"].strip()
            if "arxiv.org/abs/" in url:
                known_ids.add(url.split("arxiv.org/abs/")[-1].split("v")[0].lower())
    return known_ids, known_titles


def is_relevant(title: str, abstract: str) -> bool:
    blob = f"{title} {abstract}".lower()
    if any(neg in blob for neg in NEGATIVE_TERMS):
        return False
    return any(pos in blob for pos in POSITIVE_TERMS)


def http_get(url: str, timeout: int = 20, retries: int = 2) -> bytes | None:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError):
            if attempt + 1 < retries:
                time.sleep(3 * (attempt + 1))
                continue
            return None
    return None


def reconstruct_abstract(inv_index: dict[str, list[int]] | None) -> str:
    if not inv_index:
        return ""
    pos_map: dict[int, str] = {}
    for word, positions in inv_index.items():
        for p in positions:
            pos_map[p] = word
    return " ".join(pos_map[i] for i in sorted(pos_map))


def fetch_candidates(days: int, max_results: int) -> list[dict[str, object]]:
    known_ids, known_titles = load_existing()
    cutoff = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=days)).strftime("%Y-%m-%d")
    found: dict[str, dict[str, object]] = {}

    # 1. arXiv API (fast 2-clause query)
    arxiv_url = (
        "https://export.arxiv.org/api/query?"
        f"search_query={urllib.parse.quote(ARXIV_QUERY)}&start=0&max_results={max_results}"
        "&sortBy=submittedDate&sortOrder=descending"
    )
    xml_bytes = http_get(arxiv_url, timeout=20, retries=2)
    if xml_bytes:
        root = ET.fromstring(xml_bytes)
        for entry in root.findall("a:entry", NS):
            raw_id = entry.find("a:id", NS).text.strip()
            short_id = raw_id.split("/abs/")[-1].split("v")[0]
            title = " ".join(entry.find("a:title", NS).text.split())
            nt = norm_title(title)
            if short_id.lower() in known_ids or nt in known_titles or nt in found:
                continue
            published = entry.find("a:published", NS).text[:10]
            if published < cutoff:
                continue
            abstract = " ".join(entry.find("a:summary", NS).text.split())
            if not is_relevant(title, abstract):
                continue
            authors = [au.find("a:name", NS).text for au in entry.findall("a:author", NS)]
            comment_el = entry.find("arxiv:comment", NS)
            comment = (
                " ".join(comment_el.text.split())
                if (comment_el is not None and comment_el.text)
                else "arXiv preprint"
            )
            first_last = re.sub(r"[^a-z0-9]", "", authors[0].split()[-1].lower()) if authors else "paper"
            found[nt] = {
                "paper_id": short_id,
                "published": published,
                "title": title,
                "authors": authors,
                "venue_note": comment,
                "url": f"https://arxiv.org/abs/{short_id}",
                "pdf_url": f"https://arxiv.org/pdf/{short_id}",
                "abstract": abstract,
                "cite_key": f"{first_last}{published[:4]}_{short_id.replace('.', '_')}",
            }

    # 2. OpenAlex API (catches ACM, ACL, OpenReview, IEEE, Crossref & arXiv)
    for oaq in OPENALEX_QUERIES:
        oa_url = (
            "https://api.openalex.org/works?"
            f"search={urllib.parse.quote(oaq)}"
            f"&filter=from_publication_date:{cutoff}"
            "&sort=publication_date:desc&per-page=25"
        )
        raw_json = http_get(oa_url, timeout=15, retries=2)
        if not raw_json:
            continue
        data = json.loads(raw_json)
        for work in data.get("results", []):
            title = " ".join((work.get("title") or "").split())
            if not title:
                continue
            nt = norm_title(title)
            if nt in known_titles or nt in found:
                continue
            published = (work.get("publication_date") or "")[:10]
            if not published or published < cutoff:
                continue
            abstract = reconstruct_abstract(work.get("abstract_inverted_index"))
            if not is_relevant(title, abstract):
                continue
            doi = work.get("doi") or ""
            loc = work.get("primary_location") or {}
            landing = loc.get("landing_page_url") or doi or work.get("id") or ""
            if not str(landing).startswith("https://"):
                continue
            if "arxiv.org/abs/" in str(landing):
                aid = str(landing).split("arxiv.org/abs/")[-1].split("v")[0].lower()
                if aid in known_ids:
                    continue
            authors = [
                a.get("author", {}).get("display_name", "")
                for a in work.get("authorships", [])
                if a.get("author", {}).get("display_name")
            ]
            src = (loc.get("source") or {}).get("display_name") or "Preprint / Conference"
            first_last = re.sub(r"[^a-z0-9]", "", authors[0].split()[-1].lower()) if authors else "paper"
            short_hash = nt[:10]
            found[nt] = {
                "paper_id": doi.replace("https://doi.org/", "") if doi else short_hash,
                "published": published,
                "title": title,
                "authors": authors or ["Unknown Authors"],
                "venue_note": src,
                "url": str(landing),
                "pdf_url": str(loc.get("pdf_url") or landing),
                "abstract": abstract or "(See landing page for full abstract.)",
                "cite_key": f"{first_last}{published[:4]}_{short_hash}",
            }

    return sorted(found.values(), key=lambda r: str(r["published"]), reverse=True)


MAX_ABSTRACT_CHARS = 420
MAX_ISSUE_BODY_CHARS = 60000


def truncate_text(text: str, limit: int) -> str:
    clean = " ".join(text.split())
    if len(clean) <= limit:
        return clean
    cut = clean[: limit - 1].rsplit(" ", 1)[0]
    return (cut if len(cut) >= limit // 2 else clean[: limit - 1]).rstrip(".,;:") + "…"


def format_authors(authors: list[str], max_authors: int = 8) -> str:
    if len(authors) <= max_authors:
        return ", ".join(authors)
    return f"{', '.join(authors[:max_authors])}, et al. (+{len(authors) - max_authors})"


def render_markdown(
    candidates: list[dict[str, object]],
    days: int,
    max_body_chars: int = MAX_ISSUE_BODY_CHARS,
) -> str:
    _, known_titles = load_existing()
    today = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    header_lines = [
        f"# Paper Radar — Unindexed GEO & AEO Papers (Last {days} Days)",
        "",
        f"- **Scan Date (UTC)**: `{today}` (`arXiv` + `OpenAlex` cross-index)",
        f"- **Already Analyzed in Catalog**: `{len(known_titles)}` papers",
        f"- **New Unindexed Candidates Found**: **`{len(candidates)}`**",
        "",
    ]
    if not candidates:
        header_lines.append("No new unindexed GEO/AEO papers detected in this window.")
        return "\n".join(header_lines) + "\n"

    rendered_parts = ["\n".join(header_lines)]
    current_len = len(rendered_parts[0])
    reserve_chars = 1200  # room for overflow list / truncation footer
    overflow_start: int | None = None

    for idx, c in enumerate(candidates, start=1):
        authors = c["authors"]  # type: ignore[assignment]
        authors_str = format_authors(authors)  # type: ignore[arg-type]
        bibtex_authors = " and ".join(authors[:12]) + (" and others" if len(authors) > 12 else "")  # type: ignore[index]
        abstract_str = truncate_text(str(c["abstract"]), MAX_ABSTRACT_CHARS)
        block = "\n".join([
            f"## {idx}. [{c['title']}]({c['url']})",
            f"- **Published**: `{c['published']}` · *{c['venue_note']}*",
            f"- **Authors**: {authors_str}",
            f"- **Links**: [Primary Source]({c['url']}) · [PDF / Full Text]({c['pdf_url']})",
            f"- **Abstract**: {abstract_str}",
            "",
            "<details><summary>BibTeX</summary>",
            "",
            "```bibtex",
            f"@misc{{{c['cite_key']},",
            f"  title        = {{{c['title']}}},",
            f"  author       = {{{bibtex_authors}}},",
            f"  year         = {{{str(c['published'])[:4]}}},",
            f"  howpublished = {{\\url{{{c['url']}}}}}",
            "}",
            "```",
            "</details>",
            "",
        ])
        if current_len + len(block) + reserve_chars > max_body_chars:
            overflow_start = idx
            break
        rendered_parts.append(block)
        current_len += len(block)

    if overflow_start is not None:
        remaining = candidates[overflow_start - 1 :]
        overflow_lines = [
            "---",
            "",
            f"## Additional Candidates ({overflow_start}–{len(candidates)}, compact list to stay within GitHub's 65,536-char issue limit)",
            "",
        ]
        omitted = 0
        for offset, c in enumerate(remaining):
            num = overflow_start + offset
            line = f"- **{num}.** [{c['title']}]({c['url']}) (`{c['published']}` · *{c['venue_note']}*)"
            if current_len + sum(len(x) + 1 for x in overflow_lines) + len(line) + 200 > max_body_chars:
                omitted = len(remaining) - offset
                break
            overflow_lines.append(line)
        if omitted > 0:
            overflow_lines.extend([
                "",
                f"> … plus **{omitted}** additional candidates omitted to stay below GitHub's 65,536-character issue body limit (inspect workflow run logs or `candidates.json`).",
            ])
        rendered_parts.append("\n".join(overflow_lines) + "\n")

    output = "\n".join(rendered_parts)
    if len(output) > max_body_chars:
        output = output[: max_body_chars - 80].rstrip() + "\n\n> (Truncated to stay within GitHub issue body limit.)\n"
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--days", type=int, default=30, help="Lookback window in days (default: 30)")
    parser.add_argument("--max-results", type=int, default=35, help="Max results from arXiv query")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--output", type=Path, help="Optional file path to write output")
    parser.add_argument("--json-output", type=Path, help="Optional secondary path to also save JSON")
    args = parser.parse_args()

    candidates = fetch_candidates(days=args.days, max_results=args.max_results)
    if args.json_output:
        args.json_output.write_text(json.dumps(candidates, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.format == "json":
        rendered = json.dumps(candidates, ensure_ascii=False, indent=2) + "\n"
    else:
        rendered = render_markdown(candidates, days=args.days)

    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

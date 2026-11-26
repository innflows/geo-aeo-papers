# Contributing to GEO & AEO Research Papers

Thank you for helping maintain an accurate, primary-source bibliography on **Generative Engine Optimization (GEO)**, **Answer Engine Optimization (AEO)**, and **Conversational Search Optimization (C-SEO)**!

## Inclusion Criteria

1. **Primary Academic Sources Only**: Submissions must link directly to a verifiable primary publication or preprint (`arxiv.org`, `openreview.net`, `aclanthology.org`, `dl.acm.org`, `proceedings.neurips.cc`, `proceedings.mlr.press`, or `ieee.org`).
2. **Structured Analysis Required**: Every added paper must include:
   - Exact title, authors, institution/venue, and publication date (`YYYY-MM`)
   - Canonical paper URL (and PDF / code link if public)
   - **Core Research Question & Benchmark Scale**
   - **Key Quantitative / Empirical Findings** (citing faithful numbers from the paper without exaggeration)
   - **Practical Takeaway & Limitations** (distinguishing sandbox RAG findings from live web-search retrieval gates)
3. **Bilingual Parity**: Please add entries to [`papers/geo-aeo-papers-2023-2026.csv`](./papers/geo-aeo-papers-2023-2026.csv), [`papers/references.bib`](./papers/references.bib), [`README.md`](./README.md), and [`README_CN.md`](./README_CN.md) (or flag in your PR if you would like maintainer translation assistance).

## Local Validation

Run the integrity script before opening a pull request:

```bash
python3 scripts/validate_papers.py
```

Please also review our [Code of Conduct](./CODE_OF_CONDUCT.md).

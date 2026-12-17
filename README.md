# GEO & AEO Research Papers (2023–2026): Annotated Bibliography & Engineering Analysis

[![Validate Paper Catalog & Links](https://github.com/innflows/geo-aeo-papers/actions/workflows/validate.yml/badge.svg)](https://github.com/innflows/geo-aeo-papers/actions/workflows/validate.yml) [![Papers Indexed](https://img.shields.io/badge/Papers_Analyzed-65_(2023--2026)-0ea5e9.svg)](./papers/geo-aeo-papers-2023-2026.csv) [![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](./LICENSE)

<p align="center">
  <img src="./assets/research-taxonomy-banner.svg" alt="GEO and AEO Research Papers (2023–2026) — Six-Track Academic Taxonomy" width="100%">
</p>

<p align="center">
  <strong>English</strong> · <a href="./README_CN.md"><strong>简体中文（逐篇深度解读）</strong></a> · <a href="./SURVEY.md"><strong>Literature Survey (EN)</strong></a> · <a href="./SURVEY_CN.md"><strong>体系化综述（中文）</strong></a> · <a href="./papers/geo-aeo-papers-2023-2026.csv">CSV Catalog (65)</a> · <a href="./papers/references.bib">BibTeX</a> · <a href="https://github.com/innflows/awesome-geo-aeo">Awesome GEO &amp; AEO</a> · <a href="https://www.innflows.com/tools/ai-readiness-checker">Free AI-Readiness Checker</a>
</p>

> A structured, critically annotated reading list and **full literature survey ([EN](./SURVEY.md) / [中文综述](./SURVEY_CN.md))** of **65 peer-reviewed papers, journal articles, and empirical preprints (2023–2026)** on **Generative Engine Optimization (GEO)**, **Answer Engine Optimization (AEO)**, and **Conversational SEO (C-SEO)**—spanning **KDD 2024, ACM CCS 2025, NeurIPS 2025, ICLR 2026, WWW 2026, ACL 2026, ICML 2026, KDD 2026, NeurIPS 2026, MDPI Data 2026, and MDPI BDCC 2026**. Every entry links directly to the primary source and pairs quantitative findings with practical engineering critiques.

---

## Contents

1. [Executive Synthesis: 7 Cross-Paper Findings Practitioners Often Miss](#1-executive-synthesis-7-cross-paper-findings-practitioners-often-miss)
2. [Recommended Reading Paths](#2-recommended-reading-paths)
3. [Track 01 — Foundational Frameworks, End-to-End Benchmarks & Critical Surveys (10 Papers)](#track-01--foundational-frameworks-end-to-end-benchmarks--critical-surveys)
4. [Track 02 — Automated, Cooperative & Multi-Agent GEO Systems (9 Papers)](#track-02--automated-cooperative--multi-agent-geo-systems)
5. [Track 03 — Content Structure, Citation Diagnostics & Knowledge Conflicts (8 Papers)](#track-03--content-structure-citation-diagnostics--knowledge-conflicts)
6. [Track 04 — Empirical Audits: Earned Media, Brand Bias, Location & Referral Logs (17 Papers)](#track-04--empirical-audits-earned-media-brand-bias-location--referral-logs)
7. [Track 05 — E-Commerce, Product Discovery & Conversational Ranking (5 Papers)](#track-05--e-commerce-product-discovery--conversational-ranking)
8. [Track 06 — Security, Black-Hat Resilience, Detection & Governance (16 Papers)](#track-06--security-black-hat-resilience-detection--governance)
9. [Companion Open Empirical Benchmarks (`Innflows Research`)](#9-companion-open-empirical-benchmarks-innflows-research)
10. [Contributing & Citation](#10-contributing--citation)

---

## 1. Executive Synthesis: 7 Cross-Paper Findings Practitioners Often Miss

Reading the 2023–2026 literature as a connected system exposes major caveats behind popular marketing summaries of GEO:

1. **The "Up to +40% Visibility" Headline Assumed Pre-Retrieved Documents**: Aggarwal et al. ([KDD 2024](#11-geo-generative-engine-optimization)) measured visibility gains inside a *fixed top-5 retrieved context*. Subsequent full-pipeline evaluations—**C-SEO Bench** ([NeurIPS 2025](#12-c-seo-bench-does-conversational-seo-work)), **SAGEO Arena** ([KDD 2026](#13-sageo-arena-a-realistic-environment-for-evaluating-search-augmented-generative-engine-optimization)), and Martinez's **45-study Critical Survey** ([2026](#14-optimizing-visibility-in-generative-engines-a-critical-survey-of-generative-engine-optimization-2023-2026))—prove that naive stylistic rewriting frequently **hurts first-stage retrieval ranking** and collapses into a zero-sum game when multiple competitors optimize simultaneously.
2. **Factual Contribution ≠ Explicit URL Citation**: Tian et al. ([NeurIPS 2026](#31-diagnosing-and-repairing-citation-failures-in-generative-engine-optimization)) show that LLMs routinely absorb facts from a page without linking to it. Diagnosing specific citation failure modes and surgically editing just **`5%`** of a page yields **`+15–40%`** relative citation gains while preserving long-tail rankings better than `25%` wholesale rewrites.
3. **Document Structure Independently Boosts Citations Without Semantic Edits**: **GEO-SFE** ([Yu et al., 2026](#32-structural-feature-engineering-for-generative-engine-optimization-how-content-structure-shapes-citation-behavior)) demonstrates a **`+17.3%`** citation lift across 6 engines purely from macro/meso/micro HTML chunking, while **GEO-16** ([Kumar & Palkhouski, 2025](#33-ai-answer-engine-citation-behavior-an-empirical-analysis-of-the-geo-16-framework)) and **FeatGEO** ([ACL 2026](#23-think-before-writing-feature-level-multi-objective-optimization-for-generative-citation-visibility)) confirm semantic HTML, metadata freshness, and `Schema.org` structured data as top citation predictors.
4. **Parametric "Big Brand Bias" Cannot Be Solved by On-Page Copywriting Alone**: Across `1,176` market players ([Monaco et al., Nov 2026](#43-the-popular-get-more-popular-auditing-brand-bias-in-generative-search)), top-quintile brands are cited **`1.4×–2.8×`** more often due to parametric memory priors; across `100K+` responses ([Kumar, 2026](#42-generative-engine-optimization-at-scale-measuring-brand-visibility-across-ai-search-engines)), household names appear in **`73%`** of answers vs. **`44%`** mid-market vs. **`11%`** niche, and ranked **"best-of" listicles drive `~21%` of all citations**. Combined with University of Toronto's finding of overwhelming **Earned Media bias** ([Chen et al., 2025](#41-generative-engine-optimization-how-to-dominate-ai-search)), challenger brands must build third-party directory and editorial co-occurrence alongside first-party pages.
5. **Single-Shot Rank Tracking Is Statistically Invalid**: AI search visibility is a stochastic distribution ([Schulte et al., 2026](#15-dont-measure-once-measuring-visibility-in-ai-search-geo)) where brand sentiment flips **`6.7×`** more often than mention presence ([`2606.20065`](#42-generative-engine-optimization-at-scale-measuring-brand-visibility-across-ai-search-engines)). Moreover, **ChatGPT localizes via app-declared city while Gemini localizes via network IP country** ([`2610.24081`](#44-location-location-generation-where-you-ask-matters-for-generative-engine-optimization)), and raw ChatGPT referral growth (`5.7×`) overstates causal AEO lift (`1.82×`) unless normalized against same-domain untreated controls (`3.5×` platform tailwind, [`2606.04362`](#45-disentangling-answer-engine-optimization-from-platform-growth-a-log-based-natural-experiment-on-chatgpt-referral-traffic)).
6. **Unanchored Prompt Rewriting Suffers Promotional Drift Across Buyer Intents**: In e-commerce and product recommendations ([**E-GEO**](#51-e-geo-a-testbed-for-generative-engine-optimization-in-e-commerce), [**IntentGEO**](#53-intentgeo-intent-aware-generative-engine-optimization-for-recommendation)), unconstrained LLM rewriters drift toward generic ad copy that underperforms across specific decision stages; anchoring core recommendation attributes (**AMO**) improves citation-rank gain by **`+35%`**.
7. **Retrieval Filters `99.78%` of Classic Black-Hat Spam, Shifting Ecosystem Risk to Paid UGC Networks**: **SEO-Bench** ([WWW 2026](#61-unveiling-the-resilience-of-llm-enhanced-search-engines-against-black-hat-seo-manipulation)) shows retrieval blocks legacy black-hat SEO, yet rewritten-query stuffing doubles manipulation rates; **GEO-Flag** ([`2608.16824`](#66-geo-flag-detecting-and-measuring-geo-optimized-web-content)) detects GEO patterns on **`16.36%`** of 2026-modified pages, and **GEOHunter** ([`2611.26564`](#67-geohunter-mapping-a-generative-engine-optimization-network-in-the-wild)) maps `466,357` coordinated paid UGC placements accounting for **`4.5%–20%`** of cited URLs across 9 US and Chinese engines.

---

## 2. Recommended Reading Paths

- **New to GEO / AEO (Start Here — 5 Papers)**: [`2311.09735` (KDD '24)](#11-geo-generative-engine-optimization) → [`2506.11097` (NeurIPS '25 C-SEO Bench)](#12-c-seo-bench-does-conversational-seo-work) → [`2509.08919` (Earned Media Bias)](#41-generative-engine-optimization-how-to-dominate-ai-search) → [`2603.09296` (NeurIPS '26 Citation Failures)](#31-diagnosing-and-repairing-citation-failures-in-generative-engine-optimization) → [`2607.14035` (2023–2026 Critical Survey)](#14-optimizing-visibility-in-generative-engines-a-critical-survey-of-generative-engine-optimization-2023-2026).
- **Technical SEO & Web Engineering**: [`2602.12187` (KDD '26 SAGEO Arena)](#13-sageo-arena-a-realistic-environment-for-evaluating-search-augmented-generative-engine-optimization) → [`2603.29979` (GEO-SFE Structure)](#32-structural-feature-engineering-for-generative-engine-optimization-how-content-structure-shapes-citation-behavior) → [`2509.10762` (GEO-16 Audit)](#33-ai-answer-engine-citation-behavior-an-empirical-analysis-of-the-geo-16-framework) → [`2606.04362` (ChatGPT Server-Log Experiment)](#45-disentangling-answer-engine-optimization-from-platform-growth-a-log-based-natural-experiment-on-chatgpt-referral-traffic).
- **Brand Growth, PR & E-Commerce**: [`2606.20065` (100K+ Brand Visibility)](#42-generative-engine-optimization-at-scale-measuring-brand-visibility-across-ai-search-engines) → [`2611.07614` (Brand Popularity Bias)](#43-the-popular-get-more-popular-auditing-brand-bias-in-generative-search) → [`2511.20867` (NeurIPS '26 E-GEO)](#51-e-geo-a-testbed-for-generative-engine-optimization-in-e-commerce) → [`2610.24081` (Location Channels)](#44-location-location-generation-where-you-ask-matters-for-generative-engine-optimization).
- **LLM Systems, Agents & Trust/Safety**: [`2510.11438` (ICLR '26 AutoGEO)](#21-what-generative-search-engines-like-and-how-to-optimize-web-content-cooperatively-autogeo) → [`2604.19516` (ACL '26 MAGEO)](#22-from-experience-to-skill-multi-agent-generative-engine-optimization-via-reusable-strategy-learning-mageo) → [`2603.25500` (WWW '26 SEO-Bench)](#61-unveiling-the-resilience-of-llm-enhanced-search-engines-against-black-hat-seo-manipulation) → [`2611.26564` (GEOHunter)](#67-geohunter-mapping-a-generative-engine-optimization-network-in-the-wild).

---

## Track 01 — Foundational Frameworks, End-to-End Benchmarks & Critical Surveys

### 1.1 GEO: Generative Engine Optimization
- **Venue & Date**: **ACM KDD 2024** (`2023-11` preprint · `2024-08` KDD)
- **Authors**: Pranjal Aggarwal, Vishvak Murahari, Tanmay Rajpurohit, Ashwin Kalyan, Karthik Narasimhan, Ameet Deshpande *(Princeton University, Georgia Tech, Allen Institute for AI, IIT Delhi)*
- **Links**: [arXiv:2311.09735](https://arxiv.org/abs/2311.09735) · [PDF](https://arxiv.org/pdf/2311.09735) · [ACM DOI](https://dl.acm.org/doi/10.1145/3637528.3671900)
- **Analysis**:
  - **Setup**: Formalizes Generative Engines (`GEs`), defines **Position-Adjusted Word Count** and **Subjective Impression** visibility metrics, and releases **GEO-bench** (`10,000` queries across 9 datasets, where each query is answered from a fixed pre-retrieved set of 5 web passages).
  - **Key Findings**: Adding **quantitative statistics**, **inline source citations**, and **authoritative quotations** improves relative visibility by **up to `40%`**, particularly benefiting lower-ranked passages (`#4`–`#5` in context). Conversely, traditional **keyword stuffing underperforms** baseline unedited text.
  - **Engineering Critique**: Seminal and indispensable, yet frequently over-extrapolated. Because `GEO-bench` freezes the retrieved candidate set, it measures *in-context synthesis preference* (Gate 3), not whether an optimized page will actually be crawled or retrieved from the live web (Gates 1–2).

### 1.2 C-SEO Bench: Does Conversational SEO Work?
- **Venue & Date**: **NeurIPS 2025 (Datasets & Benchmarks Track)** (`2025-06`)
- **Authors**: Haritz Puerto, Martin Gubri, Tommaso Green, Seong Joon Oh, Sangdoo Yun *(Tübingen AI Center, Parameter Lab, NAVER AI Lab)*
- **Links**: [arXiv:2506.11097](https://arxiv.org/abs/2506.11097) · [PDF](https://arxiv.org/pdf/2506.11097) · [Code (`parameterlab/c-seo-bench`)](https://github.com/parameterlab/c-seo-bench)
- **Analysis**:
  - **Setup**: Evaluates Conversational SEO (`C-SEO`) across 6 domains (QA and product recommendation) under a realistic **multi-actor adoption protocol** (`0%` to `100%` of competing documents applying optimization simultaneously), including the retrieval ranking stage.
  - **Key Findings**: Most standalone stylistic C-SEO rewrites are **largely ineffective and frequently degrade retrieval ranking** when tested end-to-end. Strategies that improve **upstream retrieval rank** dominate downstream LLM visibility, and as more competitors adopt C-SEO simultaneously, individual gains shrink toward a **congested zero-sum equilibrium**.
  - **Engineering Critique**: Essential corrective to "GEO replaces SEO" hype—if a rewrite strips lexical/topical clarity needed by dense + BM25 hybrid retrievers, your page drops out of the top-k context window before the LLM ever reads it.

### 1.3 SAGEO Arena: A Realistic Environment for Evaluating Search-Augmented Generative Engine Optimization
- **Venue & Date**: **ACM KDD 2026** (`2026-02`)
- **Authors**: Sunghwan Kim, Wooseok Jeong, Serin Kim, Sangam Lee, Dongha Lee
- **Links**: [arXiv:2602.12187](https://arxiv.org/abs/2602.12187) · [PDF](https://arxiv.org/pdf/2602.12187)
- **Analysis**:
  - **Setup**: Builds an end-to-end **Search-Augmented Generative Engine (`SAGE`)** testbed retaining full web corpus retrieval, neural reranking, and HTML structural metadata (including **`Schema.org` markup**) rather than plain-text snippets alone.
  - **Key Findings**: Generation-only optimization methods degrade retrieval and reranking recall under realistic corpus competition. Preserving and enriching **structural HTML and Schema markup** mitigates retrieval loss and proves that effective GEO must jointly optimize retrieval, reranking, and synthesis stages.
  - **Engineering Critique**: Directly validates why technical website readiness (`Schema.org` JSON-LD, semantic headings, canonicals) and content optimization belong in one unified engineering loop.

### 1.4 Optimizing Visibility in Generative Engines: A Critical Survey of Generative Engine Optimization (2023–2026)
- **Venue & Date**: **arXiv Survey** (`2026-07`)
- **Authors**: Olivier Martinez
- **Links**: [arXiv:2607.14035](https://arxiv.org/abs/2607.14035) · [PDF](https://arxiv.org/pdf/2607.14035)
- **Analysis**:
  - **Setup**: Systematic review of **45 GEO studies** published between November 2023 and July 2026, proposing a 9-stage stochastic pipeline model (`search activation → crawl/index → retrieval → reranking/context allocation → citation → prominence → factual absorption → fidelity → user action`).
  - **Key Findings**: Topical relevance and context window position remain the most reproducible levers across platforms; generic prompt heuristics transfer poorly across engines; and commercial audits exhibit low cross-engine URL overlap and high run-to-run variance.
  - **Engineering Critique**: The sharpest methodological synthesis in the field—ideal onboarding reading for research teams designing unbiased GEO experiments.

### 1.5 Don't Measure Once: Measuring Visibility in AI Search (GEO)
- **Venue & Date**: **arXiv Preprint** (`2026-04`)
- **Authors**: Julius Schulte, Malte Bleeker, Philipp Kaufmann
- **Links**: [arXiv:2604.07585](https://arxiv.org/abs/2604.07585) · [PDF](https://arxiv.org/pdf/2604.07585)
- **Analysis**:
  - **Setup**: Empirically quantifies sampling noise across repeated runs, prompt paraphrases, and temporal windows in commercial LLM search interfaces.
  - **Key Findings**: Unlike deterministic classic SERPs, single-query AI search checks suffer severe variance; visibility must be modeled as a **probability distribution across repeated runs and query phrasings**.
  - **Engineering Critique**: Explains why serious GEO monitoring platforms track multi-prompt topic clusters across scheduled recurring runs rather than relying on one-off manual screenshots.

### 1.6 Ask Again: Answer-List Instability in Generative Engines
- **Venue & Date**: **arXiv Preprint** (`2026-11`)
- **Authors**: Björn Busch-Geertsema, David Antony Selby, Sebastian Vollmer *(RPTU / DFKI)*
- **Links**: [arXiv:2611.30819](https://arxiv.org/abs/2611.30819) · [PDF](https://arxiv.org/pdf/2611.30819)
- **Analysis**:
  - **Setup**: Collects **`60,000` responses** across **ChatGPT, Gemini, and Perplexity** in **Germany and the United States** (`200` curated prompts from `GEO-Bench` and `WildChat` × `50` repetitions per cell), quantifying answer-list stability via **Jaccard overlap, Rank-Biased Overlap (RBO), and rank-one agreement**.
  - **Key Findings**: Identical prompts flip their **rank-1 entity `32%` of the time** (`74%` of cells vary at least once; even identical item sets disagree on rank-1 in 7 of 10 prompts with identical-set pairs). Crucially, **`8` repeated runs**—the budget suggested in prior monitoring work ([`2604.07585`](#15-dont-measure-once-measuring-visibility-in-ai-search-geo))—detect a clear leader (`>=40pp` gap) nearly `100%` of the time, but identify a **close leader (`<=10pp` gap) only ~`50%` of the time** (and `60%–65%` even after `25` runs). Cross-engine RBO penalties average `0.18` and more than double for open-ended vs. determinate prompts (`0.230` vs. `0.095`).
  - **Engineering Critique**: Establishes **rank-one frequency** and **answer-list RBO** as separate measurement targets with explicit uncertainty bounds—proving single-digit sampling budgets underpower competitive "best X" head-to-head monitoring.

### 1.7 Measuring AI Search Visibility for AEO and GEO: What Citation Metrics Measure
- **Venue & Date**: **arXiv Preprint** (`2026-11`)
- **Authors**: Soroush Mehri, Mehrdad Mehrbod, Mojtaba Ebadi, Maziar Gomrokchi *(Elementera)*
- **Links**: [arXiv:2611.36697](https://arxiv.org/abs/2611.36697) · [PDF](https://arxiv.org/pdf/2611.36697)
- **Analysis**:
  - **Setup**: Formalizes citation-based AI visibility metrics across **ChatGPT, Google AI Overviews, and Perplexity** via a **five-layer averaging model** (spanning draws, occasions, user queries, capture paths, and unobserved engine sub-query expansions) backed by Monte Carlo simulation and a cross-surface field audit.
  - **Key Findings**: Proves mathematically that separating random sampling noise from genuine visibility change **requires at least two draws of each query per occasion**. Confidence intervals that resample *only* across queries omit between-occasion variance—meaning **their coverage of the true value degrades as more queries are added**. Also shows that conditioning on displayed citation lists introduces selection bias because displayed citations reflect post-generation answer filtering rather than a pure copy of grounding sources.
  - **Engineering Critique**: Provides formal identifiability foundations for multi-draw stability architectures (such as `Ask Again` repeat-draw snapshots): adding 500 single-shot prompts does *not* substitute for multi-draw per-occasion sampling.

### 1.8 Do GEO Gains Survive the Live Web? Evaluating In-the-Wild Visibility Gains via `LIVE-GEO`
- **Venue & Date**: **arXiv Preprint** (`2026-10`)
- **Authors**: Runze Kong, Haibo Jin, Xucheng Yu, Xiaoqi Wang, Huimin Zeng, Haohan Wang *(UIUC)*
- **Links**: [arXiv:2611.01126](https://arxiv.org/abs/2611.01126) · [PDF](https://arxiv.org/pdf/2611.01126)
- **Analysis**:
  - **Setup**: Publishes GEO-rewritten product descriptions and reviews as **live webpages** for **`80` fictional brands across `18` product families** (`LIVE-GEO`), benchmarking 5 strategies (`CORE`, `C-SEO`, `E-GEO`, `AgenticGEO`, `Statistics Addition`) across 3 live search engines (**ChatGPT, Gemini, Grok**) and 5 direct-text evaluators.
  - **Key Findings**: Under frozen `±0.2%` prices, `CORE` leads with **`66.3%–76.3%` Top-1** on live generative engines, yet engines agree on the top product for only **`48.8%–66.3%`** of brands. ChatGPT exhibits severe candidate URL-order bias (`73.8%` vs. `93.8%` across opposite orders; `82.5%` randomized). Moreover, a numerical-faithfulness verifier (`JEV`, `90.7%` benchmark agreement; `50/50` human agreement) flags **`86/400` rewritten pages—including all `80/80` `Statistics Addition` rewrites**—for fabricated or unfaithful numbers.
  - **Engineering Critique**: First controlled *live-web* benchmark separating synthetic prompt-eval wins from real web retrieval/rendering—and a sharp warning that automated "add statistics" GEO rewriters routinely introduce numerical hallucinations unless grounded in verified first-party data.

### 1.9 The Scientific Genealogy of Generative Engine Optimization: What the GEO Literature Cites
- **Venue & Date**: **Zenodo Working Paper** (`2026-12`)
- **Authors**: Lucky Surya Haryadi
- **Links**: [DOI:10.5281/zenodo.24918134](https://doi.org/10.5281/zenodo.24918134)
- **Analysis**:
  - **Setup**: Maps the bibliometric citation genealogy of GEO from an OpenAlex snapshot (`516` matching records merged into `415` canonical core works; `140` referenced works supplying `1,376` non-self citations).
  - **Key Findings**: Finds that **`64.3%`** of indexed GEO records are grey literature; **Computer Science receives `78.2%`** (`95% CI: 71.5%–84.2%`) of citations vs. only **`5.5%`** for pre-2023 SEO and adversarial IR, with PageRank, RAG, and generative search verifiability feeding Aggarwal et al. (2024, cited by `119` GEO works).
  - **Engineering Critique**: Confirms quantitatively that scholarly GEO evolved from IR and LLM systems research rather than practitioner SEO—and reinforces why curated bibliographies must aggressively filter out non-empirical grey-literature noise.

---

### 1.10 Form Bias in Information Retrieval and RAG: Preferences, Mechanisms, Mitigations, and Challenges
- **Venue & Date**: **AAAI 2027 Workshop (FrontierIR)** · arXiv preprint (`2026-12`)
- **Authors**: Peichun Hua (The Chinese University of Hong Kong, Shenzhen)
- **Links**: [arXiv:2612.24877](https://arxiv.org/abs/2612.24877) · [PDF](https://arxiv.org/pdf/2612.24877) · [Maintained paper list](https://github.com/sarendis56/Awesome-Form-Bias-IR-RAG)
- **Analysis**:
  - **Setup**: Survey of **form bias**, i.e. retrievers scoring documents by how they are written or presented. It organizes the literature by manipulated signal (provenance, length, position, fluency/style, format), the pipeline stage that reacts (retriever, reranker, generator, judge), and the outcome used to claim bias.
  - **Key Findings** (as reviewed from cited studies): neural retrievers rank LLM rewrites above human originals on nearly all of `16` datasets, and stronger retrievers show larger gaps; most of `10` embedding models across `10` languages favor early-document evidence; verbosity raises LLM selection odds by up to **`38%` per SD**; fact-altering rewrites are retrieved most often yet cut answer accuracy by **`>10` points**. Training data (positive/negative pools, evidence position) is the most consistently supported cause.
  - **Engineering Critique**: A secondary synthesis with no new experiment. For GEO, it flags that format edits (lists, structure, statistics) are shown to move generators and judges, while format bias inside bi-encoder retrievers is still untested, so an edit must first survive first-stage retrieval. It also notes that production audits mix crawling, corpus and ranking effects and cannot isolate retriever bias.

---

## Track 02 — Automated, Cooperative & Multi-Agent GEO Systems

### 2.1 What Generative Search Engines Like and How to Optimize Web Content Cooperatively (`AutoGEO`)
- **Venue & Date**: **ICLR 2026** (`2025-10`)
- **Authors**: Yujiang Wu, Shanshan Zhong, Yubin Kim, Chenyan Xiong *(Carnegie Mellon University)*
- **Links**: [arXiv:2510.11438](https://arxiv.org/abs/2510.11438) · [PDF](https://arxiv.org/pdf/2510.11438) · [OpenReview](https://openreview.net/forum?id=K8EinVWtUB) · [Code (`cxcscmu/AutoGEO`)](https://github.com/cxcscmu/AutoGEO)
- **Analysis**:
  - **Setup**: Uses frontier LLMs to explain why generative engines prefer specific retrieved passages, distilling explicit **engine preference rules** to drive both prompt-based `AutoGEO_API` and a reinforcement-learned lightweight rewriter `AutoGEO_Mini`.
  - **Key Findings**: Outperforms static heuristic rules across `GEO-Bench` and two real-user query benchmarks while preserving answer utility ("cooperative" optimization that improves clarity, completeness, and structure rather than deceiving the generator).
  - **Engineering Critique**: Demonstrates that different engines weight passage properties differently—and that rule-guided rewriting scales cleanly without sacrificing factual accuracy.

### 2.2 From Experience to Skill: Multi-Agent Generative Engine Optimization via Reusable Strategy Learning (`MAGEO`)
- **Venue & Date**: **ACL 2026 (Findings)** (`2026-04`)
- **Authors**: Beining Wu, Fuyou Mao, Jiong Lin, Cheng Yang, Jiaxuan Lu, et al.
- **Links**: [arXiv:2604.19516](https://arxiv.org/abs/2604.19516) · [PDF](https://arxiv.org/pdf/2604.19516) · [Code (`Wu-beining/MAGEO`)](https://github.com/Wu-beining/MAGEO)
- **Analysis**:
  - **Setup**: Coordinates planning, editing, and fidelity-checking agents that distill validated edits into **reusable engine-specific skills**, evaluated on **MSME-GEO-Bench** using a **Twin Branch Evaluation Protocol** and dual-axis **DSV-CF** (semantic visibility + citation fidelity).
  - **Key Findings**: Engine-specific skill accumulation substantially beats isolated per-document rewriting in both visibility and factual attribution fidelity across three generative engines.
  - **Engineering Critique**: Introduces `DSV-CF`, an important safeguard ensuring content edits do not win citations at the cost of distorting the brand's actual product claims.

### 2.3 Think Before Writing: Feature-Level Multi-Objective Optimization for Generative Citation Visibility (`FeatGEO`)
- **Venue & Date**: **ACL 2026 (Main Conference Long Paper)** (`2026-07`)
- **Authors**: Zikang Liu, Peilan Xu
- **Links**: [ACL Anthology (`2026.acl-long.929`)](https://aclanthology.org/2026.acl-long.929/) · [PDF](https://aclanthology.org/2026.acl-long.929.pdf)
- **Analysis**:
  - **Setup**: Abstracts web documents into interpretable structural, informational, and linguistic features, performing multi-objective optimization in feature space before rendering natural-language prose.
  - **Key Findings**: Shows citation likelihood is governed far more strongly by **document-level structural and informational completeness** than by local lexical phrasing, generalizing cleanly across model sizes.
  - **Engineering Critique**: Confirms that planning page architecture (comparison tables, explicit specs, clear sectioning) matters far more than word-smithing individual sentences.

### 2.4 AgenticGEO: A Self-Evolving Agentic System for Generative Engine Optimization
- **Venue & Date**: **arXiv Preprint** (`2026-03`)
- **Authors**: Jiaqi Yuan, Jialu Wang, Zihan Wang, Qingyun Sun, Ruijie Wang, Jianxin Li
- **Links**: [arXiv:2603.20213](https://arxiv.org/abs/2603.20213) · [PDF](https://arxiv.org/pdf/2603.20213) · [Code (`AIcling/agentic_geo`)](https://github.com/AIcling/agentic_geo)
- **Analysis**:
  - **Setup**: Combines a **MAP-Elites** evolutionary strategy archive with a lightweight **Co-Evolving Critic** surrogate model that predicts black-box engine feedback without expensive live API queries.
  - **Key Findings**: Outperforms **14 baseline methods across 3 datasets** with strong cross-domain transferability while dramatically cutting live engine probing costs.
  - **Engineering Critique**: Practical blueprint for offline content scoring surrogates before publishing changes to production pages.

### 2.5 IF-GEO: Conflict-Aware Instruction Fusion for Multi-Query Generative Engine Optimization
- **Venue & Date**: **arXiv Preprint** (`2026-01`, submitted to ACL 2026)
- **Authors**: Heyang Zhou, JiaJia Chen, Xiaolu Chen, Jie Bao, Zhen Chen, Yong Liao
- **Links**: [arXiv:2601.13938](https://arxiv.org/abs/2601.13938) · [PDF](https://arxiv.org/pdf/2601.13938)
- **Analysis**:
  - **Setup**: Tackles a real production constraint: a single URL (e.g., `/pricing` or `/platform`) must answer dozens of diverse buyer queries under a bounded word budget without optimizing for Query A at the expense of Query B.
  - **Key Findings**: Its diverge-then-converge **Global Revision Blueprint** improves cross-query visibility stability across heterogeneous multi-query benchmarks.
  - **Engineering Critique**: Directly mirrors real SaaS landing page engineering, where one canonical product page must simultaneously satisfy pricing, security, integration, and comparison fan-out queries.

### 2.6 Role-Augmented Intent-Driven Generative Search Engine Optimization (`RAID`)
- **Venue & Date**: **arXiv Preprint** (`2025-08`)
- **Authors**: Xiaolu Chen, Jie Bao, Haojie Wu, Zhen Chen, Liwei Pan, Yong Liao
- **Links**: [arXiv:2508.11158](https://arxiv.org/abs/2508.11158) · [PDF](https://arxiv.org/pdf/2508.11158)
- **Analysis**:
  - **Setup**: Optimizes web documents *before* unseen future user queries arrive by simulating prospective searcher personas via `4W` multi-role intent reflection (`500` unseen evaluation query variants).
  - **Key Findings**: Achieves a **`58.0%`** effective optimization rate on unseen query variants, outperforming all 9 static `GEO-bench` heuristics.
  - **Engineering Critique**: Highlights proactive buyer-intent modeling (anticipating the exact constraint questions buyers ask AI assistants) when authoring new documentation.

### 2.7 Beyond the Vacuum: Combinatorial Strategy Selection for Competitor-Aware GEO
- **Venue & Date**: **arXiv Preprint** (`2026-08`)
- **Authors**: Vaibhav Sourirajan, Yao Zhang, Himanshu Kumar, Sahil Wadhwa, Mann Patel, Amirfarrokh Iranitalab
- **Links**: [arXiv:2608.27631](https://arxiv.org/abs/2608.27631) · [PDF](https://arxiv.org/pdf/2608.27631)
- **Analysis**:
  - **Setup**: Uses **Bayesian Optimization of Combinatorial Structures (`BOCS`)** on `geo-bench_comp` where competing documents in the same retrieval pool are also optimized.
  - **Key Findings**: Optimal rewriting combinations shift when category peers adopt GEO; combinatorial strategy selection beats single-heuristic and isolated agentic baselines under competitive pressure.
  - **Engineering Critique**: Explains why competitor benchmarking is essential—what wins citations in an unoptimized vertical stops being sufficient once 5 competitors publish structured comparison pages.

### 2.8 Welfare-Enhancing Mechanism Design for Agent Ecosystems (`WildRegistry` / `DEC`)
- **Venue & Date**: **arXiv Preprint** (`2026-11`)
- **Authors**: Zitian Guo, Chen Xu, Beibei Li, Chenyan Xiong *(Carnegie Mellon University)*
- **Links**: [arXiv:2611.33627](https://arxiv.org/abs/2611.33627) · [PDF](https://arxiv.org/pdf/2611.33627) · [Code (`ztguo715/WildRegistry_DEC`)](https://github.com/ztguo715/WildRegistry_DEC)
- **Analysis**:
  - **Setup**: Extends GEO to the **Agentic Web**, where user agents select among competing content agents via submitted profiles *before* retrieving documents. Introduces **`WildRegistry`**, replaying **`9,771` real `DeepResearchGym` search-API requests** (`3,726` sessions) across **`100` `ClueWeb22-B` websites (`18.43M` documents)** in a 60-day dynamic game.
  - **Key Findings**: Uncoordinated `Profile Adaptation` increases provider exposure (`16.27 -> 22.07`) at the cost of user website-selection quality (`W-nDCG@5` drops `52.61 -> 51.01`), settling at a harmful rewriting equilibrium. The proposed platform-side **Delivery-Evidence Credit (`DEC`)** mechanism—recomputing future selection opportunities using verified document-delivery outcomes—restores selection quality while preserving most provider exposure gains, achieving **`+2.01` Welfare Gain** over active days `21–60`.
  - **Engineering Critique**: Previews the next battleground beyond page-level GEO: **upstream agent-profile and tool-registry optimization**, where platforms will increasingly gate exposure on verified downstream delivery evidence rather than self-declared descriptions.

### 2.9 Where the Value Lies in a Multi-Agent Pipeline for Generative Engine Optimization (`GEO-Loop`)
- **Venue & Date**: **Zenodo Preprint** (`2026-11`)
- **Authors**: Lintong Han, Mengran Wang
- **Links**: [DOI:10.5281/zenodo.24352477](https://doi.org/10.5281/zenodo.24352477) · [PDF](https://zenodo.org/records/24352478/files/Han_Wang_2026_GEO_multi_agent_pipeline.pdf)
- **Analysis**:
  - **Setup**: Evaluates **`GEO-Loop`**, a 23-agent deterministic-state GEO content pipeline with automated release gates across **`20` topics for `5` products in Chinese and English** (targeting **Doubao** and **Gemini**), plus a **19-day field deployment** producing `164` pieces across `10` channels for `~$7`.
  - **Key Findings**: A single prompt informed of the release gate's rules passed `17/20` only by **omitting sourced and dated facts**—and collapsed to `7/20` when asked to self-revise, mostly by **inventing numbers**. In contrast, `GEO-Loop`'s first drafts passed `8/20`, but its targeted repair loop raised pass rates to **`17/20` while keeping sourced evidence intact** (`19/20` platform adaptations passed after one repair; `43%` of deployed pieces verified published).
  - **Engineering Critique**: Directly validates why production multi-agent GEO systems win through **deterministic state + evidence-grounded repair loops** rather than single-shot prompting—and warns that naive gate pass-rates reward omitting verifiable facts unless citation/evidence checks are enforced.

---

## Track 03 — Content Structure, Citation Diagnostics & Knowledge Conflicts

### 3.1 Diagnosing and Repairing Citation Failures in Generative Engine Optimization (`AgentGEO`)
- **Venue & Date**: **NeurIPS 2026** (`2026-03`)
- **Authors**: Zhihua Tian, Yuhan Chen, Yao Tang, Jian Liu, Ruoxi Jia *(Virginia Tech)*
- **Links**: [arXiv:2603.09296](https://arxiv.org/abs/2603.09296) · [PDF](https://arxiv.org/pdf/2603.09296)
- **Analysis**:
  - **Setup**: Distinguishes **content contribution** (the LLM uses your information) from **explicit citation** (the LLM attaches a clickable link to your URL) and builds the first stage-by-stage **Citation Failure Taxonomy**.
  - **Key Findings**: Diagnosing exact failure modes and modifying **only `5%` of document text** achieves **`+15–40%` relative citation rate improvement** across engines (vs. `25%` modification by generic rewriters, which often harms long-tail pages).
  - **Engineering Critique**: One of the highest-signal practical papers of 2026: surgical fixes (adding a missing anchor statistic, explicit entity attribution, or extractable summary block) beat rewriting entire articles with AI prose.

### 3.2 Structural Feature Engineering for Generative Engine Optimization (`GEO-SFE`)
- **Venue & Date**: **arXiv Preprint** (`2026-03`)
- **Authors**: Junwei Yu, Mufeng Yang, Yepeng Ding, Hiroyuki Sato *(University of Tokyo, University of Tsukuba, Hiroshima University)*
- **Links**: [arXiv:2603.29979](https://arxiv.org/abs/2603.29979) · [PDF](https://arxiv.org/pdf/2603.29979)
- **Analysis**:
  - **Setup**: Decomposes page layout into **macro-structure** (heading hierarchy), **meso-structure** (passage chunking, lists, tables), and **micro-structure** (inline emphasis) across **6 mainstream generative engines** while holding underlying meaning constant.
  - **Key Findings**: Delivers a consistent **`+17.3%` citation rate improvement** and **`+18.5%` perceived quality gain** purely from structural re-engineering.
  - **Engineering Critique**: Direct empirical proof for clean `H2/H3` question-aligned headings, self-contained `<p>` chunks, and HTML `<table>` specifications.

### 3.3 AI Answer Engine Citation Behavior: An Empirical Analysis of the GEO-16 Framework
- **Venue & Date**: **arXiv Preprint** (`2025-09`)
- **Authors**: Arlen Kumar, Leanid Palkhouski
- **Links**: [arXiv:2509.10762](https://arxiv.org/abs/2509.10762) · [PDF](https://arxiv.org/pdf/2509.10762)
- **Analysis**:
  - **Setup**: Collects **`1,702` live citations** across **Brave Summary, Google AI Overviews, and Perplexity** from `70` B2B SaaS product-intent prompts and audits **`1,100` unique URLs** across 16 technical/on-page pillars.
  - **Key Findings**: **Metadata & Freshness**, **Semantic HTML**, and **Structured Data** show the strongest statistical association with live citations; pages scoring `G >= 0.70` (`>= 12/16` pillars passed) exhibit substantially higher citation odds in domain-clustered logistic regression.
  - **Engineering Critique**: Rare observational audit on *live production answer engines* confirming that visible freshness dates, semantic HTML5 tags, and valid JSON-LD directly correlate with B2B SaaS citation share.

### 3.4 When Content is Goliath and Algorithm is David: Style & Semantic Effects of Generative Search
- **Venue & Date**: **arXiv Working Paper** (`2025-09`, 59 pages)
- **Authors**: Lijia Ma, Juan Qin, Xingchen Xu, Yong Tan *(University of Washington)*
- **Links**: [arXiv:2509.14436](https://arxiv.org/abs/2509.14436) · [PDF](https://arxiv.org/pdf/2509.14436)
- **Analysis**:
  - **Setup**: Analyzes **`~10,000` websites** across Google generative vs. conventional search alongside controlled RAG experiments and a Prolific human user study.
  - **Key Findings**: Generative engines preferentially cite passages with higher **LLM token predictability** and semantic alignment; human participants complete research tasks faster when cited source pages are clearly structured.
  - **Engineering Critique**: Explains why concise, unambiguous, encyclopedic prose outperforms clever/metaphorical marketing copy in RAG synthesis.

### 3.5 ConflictBank: Evaluating the Influence of Knowledge Conflicts in LLMs
- **Venue & Date**: **arXiv / NeurIPS 2024 Benchmark** (`2024-08`)
- **Authors**: Zhaochen Su, Jun Zhang, Xiaoye Qu, Tong Zhu, et al.
- **Links**: [arXiv:2408.12076](https://arxiv.org/abs/2408.12076) · [PDF](https://arxiv.org/pdf/2408.12076)
- **Analysis**:
  - **Setup**: Constructs **`7,453,853` claim-evidence pairs** and `553,117` QA pairs across 12 LLMs to test temporal, semantic, and misinformation conflicts between parametric weights and retrieved text.
  - **Key Findings**: Models resist updating outdated parametric beliefs (e.g., retired pricing or old product tiers) unless retrieved evidence carries **explicit temporal anchors** and **multi-source agreement**.
  - **Engineering Critique**: Crucial when your SaaS changes pricing or positioning: stamp explicit month/year headers (`Verified November 2026`) and update G2/Capterra/llms.txt simultaneously so retrieved evidence overrides stale pre-training memory.

### 3.6 Predicting What Answer Engines Cite: Decision Models, Rerankers & a Distilled 4B Student
- **Venue & Date**: **arXiv Preprint** (`2026-10`)
- **Authors**: Elisha Bajemon, Andre-Louis Rochet
- **Links**: [arXiv:2610.38090](https://arxiv.org/abs/2610.38090) · [PDF](https://arxiv.org/pdf/2610.38090) · [Model (`GEO Citation Ranker 4B`)](https://huggingface.co/citead/geo-citation-ranker-4b) · [Benchmark & Code](https://huggingface.co/datasets/citead/geo-citation-benchmark)
- **Analysis**:
  - **Setup**: Benchmarks pretrained rerankers, a hosted typed decision model (`Jev`), 8 open decision models, and LoRA-distilled students on `GEO-Bench` queries answered by **10 generative engines** under identical controlled candidate passages.
  - **Key Findings**: Different answer engines exhibit a strong shared citation preference (**`0.704` within-group Spearman correlation**). Zero-shot `Jev` and two open `27B` decision models lead at **`0.575–0.578`**, while the open-source distilled **`GEO Citation Ranker 4B`** (`Qwen3-Reranker-4B` LoRA) reaches **`0.542–0.549`** across 3 seeds—statistically indistinguishable from the `27B` teachers on 229 evaluation queries.
  - **Engineering Critique**: Releases a lightweight, locally runnable open-weights citation ranker (`4B`) that engineering teams can integrate into pre-publish CI checks to score passage citability without burning live commercial search API credits.

### 3.7 Optimizing Educational Content for AI Citation: A Multi-Design Field Study Across Four Generative AI Platforms
- **Venue & Date**: **Big Data and Cognitive Computing (MDPI, Peer-Reviewed Journal)** (`2026-12`, Vol. 10, Issue 12, Art. 423)
- **Authors**: Dalia Gamal Saleh, Ahmed Ahmed Hesham Sedky, Saleh Mesbah Elkaffas, Iman Ismail Nassef
- **Links**: [DOI:10.3390/bdcc10120423](https://doi.org/10.3390/bdcc10120423) · [PDF](https://www.mdpi.com/2504-2289/10/12/423/pdf)
- **Analysis**:
  - **Setup**: 18-month multi-design field experiment across **`630` hosted English course pages** and **4 generative AI official APIs** (`15` standardized prompts per platform), combining a primary **randomized controlled trial (`n = 200`)** with propensity-score matching (PSM), interrupted time series (ITS), and regression discontinuity (RDD) using exact target-page URL matches in structured citation fields.
  - **Key Findings**: Baseline faculty-reviewed course pages earned only `1.05–1.45` citations/page/month (`1.8%–2.4%` of 60 query opportunities). Applying a bundled GEO intervention (**JSON-LD structured data, citation enrichment, entity optimization, and content expansion**) lifted RCT citations from **`1.08` to `3.35`/page/month (`+210.2%`, 95% CI `2.02–2.52`)**, corroborated by PSM (`+188.9%`), ITS (`+209.5%`), and RDD (`+172.4%`).
  - **Engineering Critique**: Rare long-horizon peer-reviewed RCT on live commercial APIs measuring exact-URL citations rather than synthetic RAG contexts; note the bundle is evaluated jointly, so individual lever attribution (e.g., JSON-LD vs. content expansion) remains pooled.

### 3.8 Google AI Overview Citations for Query Clustering: Comparison with Organic Results and Text Embeddings
- **Venue & Date**: **Zenodo Preprint** (`2026-12`)
- **Authors**: Mahdi Talebnezhad, Niloofar Bakhoda, Naji Yazdi *(SerpX; University of Victoria)*
- **Links**: [DOI:10.5281/zenodo.24980927](https://doi.org/10.5281/zenodo.24980927)
- **Analysis**:
  - **Setup**: Compares **Google AI Overview (`AIO`) cited-source overlap**, classic **organic top-10 SERP overlap**, and **query text embeddings** for topic/intent clustering across two independent datasets: **Set A** (`480` English informational queries = `240` paraphrase pairs across `120` topics) and pre-specified validation **Set B** (`260` queries).
  - **Key Findings**: Paraphrase pairs share **`7.8×` more Google AIO cited sources than organic top-10 URLs** in Set A (mean Jaccard **`0.611` vs. `0.078`**, 95% CI `0.477–0.587`; Set B **`5.2×`**, `0.290` vs. `0.055`), while distinct questions on the same topic share few sources (`0.099` vs. `0.009`). AIO overlap recovers author-defined topics markedly better than classic SERP overlap (Adjusted Rand Index **`0.849` vs. `0.410`** in Set A; **`0.613` vs. `0.260`** in Set B).
  - **Engineering Critique**: Practical measurement insight for GEO keyword-clustering pipelines: Google AIO citation sets are far more paraphrase-invariant than classic top-10 organic SERPs, confirming that canonical topic pages survive query rephrasing even when underlying SERP rankings shuffle.

---

## Track 04 — Empirical Audits: Earned Media, Brand Bias, Location & Referral Logs

### 4.1 Generative Engine Optimization: How to Dominate AI Search
- **Venue & Date**: **arXiv Preprint** (`2025-09`)
- **Authors**: Mahe Chen, Xiaoxuan Wang, Kaiwen Chen, Nick Koudas *(University of Toronto)*
- **Links**: [arXiv:2509.08919](https://arxiv.org/abs/2509.08919) · [PDF](https://arxiv.org/pdf/2509.08919)
- **Analysis**:
  - **Setup**: Large-scale comparative audit contrasting citation domain classes across **ChatGPT, Perplexity, Gemini, Claude**, and **Google Search** across verticals, languages, and query paraphrases.
  - **Key Findings**: AI search engines exhibit an **overwhelming systematic bias toward Earned Media** (independent third-party reviews, directories, editorial benchmarks) over brand-owned websites and social posts—far stronger than traditional Google Search. Perplexity favors fresher and more diverse domains, while ChatGPT and Claude lean heavily on established authoritative third-party sources.
  - **Engineering Critique**: Proves that first-party blog posts alone cannot win unbranded AI search; earning verified placement on G2, Capterra, GitHub, Dev.to, and independent industry roundups is half the battle.

### 4.2 Generative Engine Optimization at Scale: Measuring Brand Visibility Across AI Search Engines
- **Venue & Date**: **arXiv Preprint** (`2026-06`)
- **Authors**: Pratyush Kumar
- **Links**: [arXiv:2606.20065](https://arxiv.org/abs/2606.20065) · [PDF](https://arxiv.org/pdf/2606.20065)
- **Analysis**:
  - **Setup**: Analyzes **`100,000+` prompt responses** across `100+` brands on ChatGPT, Claude, Perplexity, and Gemini (March–May 2026).
  - **Key Findings**: Uncovers a stark **3-tier stature ladder**: household brands appear in **`73%`** of relevant answers, mid-market brands in **`44%`**, and niche/startup brands in **`11%`** (`~30` percentage points per tier). Ranked **"best-of" listicles are the #1 cited content format (`~21%` of all citations)**; corporate sites receive `~78%` of citations overall while **YouTube leads non-corporate sources** ahead of Reddit and Wikipedia; and **sentiment flips `6.7×` more often** than mention presence.
  - **Engineering Critique**: Quantifies the exact citation ROI of structured "best X alternatives" comparison guides and YouTube product walkthroughs for challenger brands.

### 4.3 The Popular Get More Popular: Auditing Brand Bias in Generative Search
- **Venue & Date**: **arXiv Preprint** (`2026-11`)
- **Authors**: Giorgio Monaco, Jacopo Lenti, Francesco Pierri
- **Links**: [arXiv:2611.07614](https://arxiv.org/abs/2611.07614) · [PDF](https://arxiv.org/pdf/2611.07614)
- **Analysis**:
  - **Setup**: Audits **`1,176` commercial brands** across major generative engines, separating *popularity bias* in live search from *parametric familiarity bias* via controlled counterfactual brand-swapping experiments.
  - **Key Findings**: Top-quintile incumbent brands are cited **`1.4× to 2.8×`** more frequently than average peers; swapping a known brand name for an unfamiliar one on identical product specs sharply drops recommendation rank, and **isolated on-page text rewrites fail to overcome this parametric barrier**.
  - **Engineering Critique**: Independently corroborates the **Brand Prior Gate** observed in Innflows Research's 36k Fan-Out Study—challengers must co-occur alongside incumbent names in comparison pages (`Brand A vs. Challenger`) to enter candidate pools.

### 4.4 Location, Location, Generation: Where You Ask Matters for GEO
- **Venue & Date**: **arXiv Preprint** (`2026-10`)
- **Authors**: Mahe Chen, Nick Koudas *(University of Toronto)*
- **Links**: [arXiv:2610.24081](https://arxiv.org/abs/2610.24081) · [PDF](https://arxiv.org/pdf/2610.24081)
- **Analysis**:
  - **Setup**: Controlled audit of **`31,200` answers** across `300` prompts testing **19 application-declared cities** vs. **5 network IP countries** on ChatGPT and Gemini.
  - **Key Findings**: **ChatGPT follows the application-declared location down to the city** (injecting the city into background web searches while ignoring IP), whereas **Gemini ignores declared location and follows the network IP country**, changing cited sources and recommended vendors even on location-neutral commercial queries.
  - **Engineering Critique**: Essential operational rule for multi-region GEO tracking: monitoring pipelines must control *both* user-context location parameters and egress proxy country to avoid skewed visibility numbers.

### 4.5 Disentangling AEO from Platform Growth: A Log-Based Natural Experiment on ChatGPT Referral Traffic
- **Venue & Date**: **arXiv Preprint** (`2026-06`)
- **Authors**: Keisuke Watanabe, Kazuki Nakayashiki
- **Links**: [arXiv:2606.04362](https://arxiv.org/abs/2606.04362) · [PDF](https://arxiv.org/pdf/2606.04362)
- **Analysis**:
  - **Setup**: Longitudinal server-log and analytics field experiment on `glasp.co` (`100k+` pages), comparing a page cohort treated with AEO structural interventions in Jan 2026 against untreated control pages on the same domain.
  - **Key Findings**: Raw monthly ChatGPT referrals to treated pages grew **`5.7×`**, *but* untreated control pages grew **`3.5×`** purely from ChatGPT's ambient user growth! Interrupted time-series modeling isolates a discrete **`1.82×` (`95% CI: 1.31–2.54`)** treatment lift (**`2.27×`** on engaged sessions) without harming Google organic clicks.
  - **Engineering Critique**: Gold-standard causal attribution methodology—never trust agency case studies claiming "500% AI traffic growth" without subtracting baseline AI platform growth via untreated control URLs.

### 4.6 AI Crawler Access for AEO and GEO: Startup `robots.txt` Audit (`n = 600` YC Companies)
- **Venue & Date**: **arXiv Preprint** (`2026-11`)
- **Authors**: Soroush Mehri, Mojtaba Ebadi, Maziar Gomrokchi, Mehrdad Mehrbod *(Elementera)*
- **Links**: [arXiv:2611.36714](https://arxiv.org/abs/2611.36714) · [PDF](https://arxiv.org/pdf/2611.36714)
- **Analysis**:
  - **Setup**: Pre-registered stratified random audit of **`600` Y Combinator-backed B2B, fintech, and developer-tool websites**, resolving `robots.txt` directives across **22 AI crawler tokens** and **6 common URL paths** using a strict **RFC 9309** parser (`569` readable responses).
  - **Key Findings**: Only **`17.9%` (`102/569`)** explicitly name at least one AI crawler (`82.1%` rely on default `*` rules). Crucially, just **`0.5%` (`3/569`)** block an AI search crawler (`0/569` block search crawlers while leaving training crawlers open), whereas **`3.2%` (`18/569`)** block at least one AI training crawler—and **`2.6%` (`15/569`)** selectively block training crawlers (`GPTBot`) while keeping AI search crawlers (`OAI-SearchBot`) open.
  - **Engineering Critique**: Confirms across `600` venture-backed startups that intentional `robots.txt` blocking of AI search bots is near zero (`0.5%`). Crucially, as the authors note, *"`robots.txt` states a request, not an access control"*—pairing this study with Innflows Research's 100-SaaS live HTTP audit reveals that **accidental CDN/WAF HTTP `403/429` blocks (`7.0%`) outnumber intentional `robots.txt` blocks by more than `10×`**.

### 4.7 Refetch Times of AI Crawlers: A Paired Comparison with Googlebot
- **Venue & Date**: **arXiv Preprint** (`2026-12`)
- **Authors**: Jens E. d'Hondt, Joe Walsh
- **Links**: [arXiv:2612.02670](https://arxiv.org/abs/2612.02670) · [PDF](https://arxiv.org/pdf/2612.02670)
- **Analysis**:
  - **Setup**: Paired **Kaplan-Meier survival analysis** measuring consecutive inter-visit intervals across **10 production crawlers** (8 AI crawlers spanning search, training, and user-triggered fetchers vs. smartphone and desktop Googlebot) on the same set of websites.
  - **Key Findings**: Median refetch time is **`13 days`** for Googlebot vs. **`28 days`** for OpenAI's search crawler (`OAI-SearchBot`) and **`>90 days`** for Perplexity; among training crawlers, medians span **`6 days`** (Meta), **`46 days`** (Anthropic), and **`66 days`** (OpenAI), while OpenAI user-triggered fetchers (`ChatGPT-User`) return in **`10 days`** median.
  - **Engineering Critique**: Explains why pricing, SKU, and policy updates often remain stale in AI answers for weeks after Google Search has refreshed them—critical pages should maintain clean `lastmod` XML sitemaps, low-latency SSR responses, and live-fetched canonical hubs so user-triggered fetchers bridge the multi-week search-crawler refetch lag.

### 4.8 How Soon AI Crawlers Fetch New Pages: A Paired Comparison with Googlebot
- **Venue & Date**: **arXiv Preprint** (`2026-12`)
- **Authors**: Jens E. d'Hondt, Joe Walsh
- **Links**: [arXiv:2612.05157](https://arxiv.org/abs/2612.05157) · [PDF](https://arxiv.org/pdf/2612.05157)
- **Analysis**:
  - **Setup**: Companion paired **Kaplan-Meier first-fetch survival study** across **`2,677` Prerender customer accounts**, tracking time-to-first-fetch for newly published URLs across **8 AI crawlers vs. Googlebot**.
  - **Key Findings**: Within **`30 days`**, AI search crawlers reach only **`28%–47%`** of new pages on the median site (training crawlers **`31%–65%`**, `ChatGPT-User` **`22%`**) compared with **`80%–97%`** for smartphone Googlebot. Crucially, the gap is governed by **page importance / internal authority rather than crawl latency**, leaving non-top pages unindexed by AI search crawlers for months.
  - **Engineering Critique**: Publishing a new blog post or landing page and waiting passively is insufficient for AI search discovery—link newly launched canonical pages directly from high-authority hubs, navigation, `/llms.txt`, and external earned-media touchpoints to clear the importance threshold.

### 4.9 Does the Citation Matter? Quality, Grounding & Physician-Rubric Accuracy of Google AI Overviews
- **Venue & Date**: **arXiv Preprint** (`2026-10`)
- **Authors**: Sam Agnoli, Brigid Reilly, Lily Barna, Emőke-Ágnes Horvát *(Northwestern University)*
- **Links**: [arXiv:2610.39339](https://arxiv.org/abs/2610.39339) · [PDF](https://arxiv.org/pdf/2610.39339) · [Code & Data (`SamAgnoli/AIOverviews`)](https://github.com/SamAgnoli/AIOverviews)
- **Analysis**:
  - **Setup**: Audits **`3,611` benchmark health questions**, comparing Google AI Overviews (`AIOs`) against each query's top-5 traditional organic results on source selection, credibility, statement grounding, and physician-written grading rubrics.
  - **Key Findings**: AIOs appeared for **`96.4%`** of queries but cited only **`44.4%`** of top-5 organic results, overrepresenting commercial health publishers (e.g., WebMD, Healthline) at the expense of academic and government institutions (e.g., Cleveland Clinic, NHS). Only **`56.7%`** of cited statements were actually supported by their cited page (plus **`20.8%`** uncited factual claims), and AIOs earned just **`38.2%`** of physician-rubric points (`22.2%` containing harmful content on anticipated-harm items).
  - **Engineering Critique**: Demonstrates in a high-stakes YMYL domain that Google AIO citation selection decouples substantially from classic organic top-5 ranking and often exhibits loose claim-to-URL grounding.

### 4.10 Who Owns Digital News, and Who Gets Cited: Media Concentration Across 77 Countries and Seven AI Systems
- **Venue & Date**: **arXiv Preprint** (`2026-10`)
- **Authors**: Peter Carragher, Kathleen M. Carley *(Carnegie Mellon University)*
- **Links**: [arXiv:2610.40164](https://arxiv.org/abs/2610.40164) · [PDF](https://arxiv.org/pdf/2610.40164)
- **Analysis**:
  - **Setup**: Compiles an ownership graph of **`9,761` digital news outlets** across **`77` countries** and compares traffic-weighted ownership concentration against citation distributions across **7 major AI systems**.
  - **Key Findings**: Owner-level concentration is a median **`1.30×`** higher than outlet-level metrics; major AI systems produce citation distributions up to **`2.08×` more concentrated than organic web traffic** (exceeding regulated US media-merger concentration thresholds if AIOs mediated all search), and preferentially cite state-controlled outlets when prompted in native languages.
  - **Engineering Critique**: Quantifies macro-level citation concentration across global news ecosystems, reinforcing why independent publishers face steep winner-take-most bottlenecks in AI-mediated discovery.

### 4.11 Generative AI Search Boosts Perceived Result Quality Regardless of the Underlying Information Availability
- **Venue & Date**: **arXiv Preprint** (`2026-12`, 38 pages)
- **Authors**: Marianne Aubin Le Quéré, Isabel Corpus, Stephen Dong, Mor Naaman *(Cornell Tech)*
- **Links**: [arXiv:2612.08402](https://arxiv.org/abs/2612.08402) · [PDF](https://arxiv.org/pdf/2612.08402)
- **Analysis**:
  - **Setup**: Exploits natural information-availability variation across **all `3,000+` U.S. counties**, issuing `115` civic queries to **Google AI Overviews (`AIO`)** at two time points, paired with a pre-registered online RCT (**`N = 1,971`**).
  - **Key Findings**: Google AIOs trigger at high rates even in information-sparse counties (leaning disproportionately on databases and aggregators over local news or government sites). In the RCT, participants consistently rate AIOs as **more relevant and more credible** than classic search, **click cited sources substantially less**, and struggle to tell high- vs. low-information environments apart.
  - **Engineering Critique**: Shows that AI summaries depress outbound click-through while masking upstream source scarcity—meaning publishers face simultaneous zero-click erosion and heightened reliance on aggregator/database presence in sparse verticals.

### 4.12 Auditing Generative Engine Optimization in Crypto-Asset Markets
- **Venue & Date**: **Data (MDPI, Peer-Reviewed Journal)** (`2026-12`, Vol. 11, Issue 12, Art. 330)
- **Authors**: Nikolaos Th. Giannakopoulos, Vasiliki Kremastioti, Evangelos Siokas, Damianos P. Sakas, Nikos Kanellos
- **Links**: [DOI:10.3390/data11120330](https://doi.org/10.3390/data11120330) · [PDF](https://www.mdpi.com/2306-5729/11/12/330/pdf)
- **Analysis**:
  - **Setup**: Releases a reproducible open audit dataset covering **`683` crypto-asset hosts** (`343` authorised CASPs, `246` regulator-flagged entities, `94` DeFi protocols) parsed under RFC 9309, double-coding all **`93` `/llms.txt` files** on 16 items (`Cohen's κ = 0.83–1.00`) alongside `250` answers from **5 generative engines** to `50` prompts.
  - **Key Findings**: Firms rarely block AI crawlers; `86%` of CASP/DeFi `llms.txt` files carry trust appeals vs. `32%` risk warnings (`8%` climate info). Generative answers state regulatory status in `88%` of cases but warn of risk in only `8%`, show low inter-engine agreement, and crucially **licence statements in `/llms.txt` show no significant association with engine answers**.
  - **Engineering Critique**: Peer-reviewed empirical evidence reinforcing that self-declared `/llms.txt` claims have little independent pull on live generative answers—whereas third-party regulatory and market signals dominate financial YMYL outputs.

### 4.13 AI Crawler Restriction Signals on Philippine Listed-Company Websites (`n = 264` Domains)
- **Venue & Date**: **Zenodo Empirical Audit** (`2026-12`)
- **Authors**: Cyrus Santiago
- **Links**: [DOI:10.5281/zenodo.24796626](https://doi.org/10.5281/zenodo.24796626) · [PDF](https://zenodo.org/records/24796627/files/Santiago_2026_AI_Crawler_Restriction_Signals.pdf)
- **Analysis**:
  - **Setup**: Cross-sectional empirical audit of **`264` unique Philippine listed-company domains** across **`39` crawler and content-control tokens** (`10,296` token-level policy decisions with Wilson CIs, McNemar, and Fisher exact tests).
  - **Key Findings**: Among `221` domains with observable `robots.txt` policies, only **`4.1%` (`9/221`)** declare explicitly named AI crawler restrictions (`6` blanket, `3` partial-path; missing-data bounds `3.4%–19.7%` across all `264` domains, plus `9` additional domains blocking `GPTBot` via generic wildcard rules).
  - **Engineering Critique**: Valuable emerging-market enterprise counterpart to the YC startup audit ([`2611.36714`](#46-ai-crawler-access-for-aeo-and-geo-startup-robotstxt-audit-n--600-yc-companies)), confirming low explicit `robots.txt` AI-blocking rates globally while highlighting unresolved/unreachable policy fetch rates (`43/264`).

### 4.14 Routed Through the Map: Where an LLM Answer Engine Sends Users for Local-Business Queries
- **Venue & Date**: **Zenodo Preprint** (`2026-12`)
- **Authors**: Gabriel Yee *(SORIS)*
- **Links**: [DOI:10.5281/zenodo.24961118](https://doi.org/10.5281/zenodo.24961118) · [PDF](https://zenodo.org/records/24961119/files/PAPER-Routed-Through-the-Map.pdf)
- **Analysis**:
  - **Setup**: Sends **`560` templated local-business queries** (`14` industries, `42` services, `4` Malaysian cities, `3` intents, English & Bahasa Malaysia) plus a 2–4 day repeat run to OpenAI `gpt-4o-mini` with web search via the Responses API, classifying all **`3,350` outbound links** with cluster-bootstrap CIs and permutation tests.
  - **Key Findings**: **`90.5%` (`3,031/3,350`; 95% CI `88.0%–92.8%`)** of links pointed to dynamically generated **Google Maps search URLs** rather than publisher websites (`440/541` linked answers linked *only* to Maps). Share varied by intent (**`98.6%`** for `"best"` vs. `~85%` for `"cheapest"`/`"most reviews"`, `p < 0.001`) and industry (`70.5%` insurance to `100%` automotive/beauty, `p < 0.01`); the repeat run confirmed `89.6%` Maps routing with **`65.4%`** named-business persistence.
  - **Engineering Critique**: Direct boundary condition on local-service GEO: when answer engines route `>90%` of local commercial traffic straight to Maps search cards, on-site blog copy alone cannot intercept outbound clicks unless paired with structured local entity/Maps presence.

### 4.15 An Approach to the External Auditing of Query Fan-Out: Derived Queries, Sources, and Observability
- **Venue & Date**: **arXiv Preprint** (`2026-12`, `cs.IR` / `cs.CL` / `cs.CY`)
- **Authors**: Kizzy Terra, Diogo Cortiz
- **Links**: [arXiv:2612.03698](https://arxiv.org/abs/2612.03698) · [PDF](https://arxiv.org/pdf/2612.03698)
- **Analysis**:
  - **Setup**: Proposes a 7-principle external audit framework for web-search **query fan-out** (`960` public API calls across **GPT-5.6 Luna, Claude Sonnet 5.5, Gemini 3.6 Flash, and DeepSeek V4 Flash**; `12` topics × `2` languages × `2` simulated user origins × `5` repeats, yielding **`2,015` derived queries**).
  - **Key Findings**: Only **`9%`** of derived queries match the user's literal prompt (`0%` on OpenAI), only **`13%`** reappear verbatim across identical runs, and search activation flips in **`18/192`** combinations. Source repertoires diverge sharply—Google draws **`11%`** from its own video platform and DeepSeek **`11%`** from Chinese domains (mostly state media)—while APIs expose only **`3–9` of `13`** fan-out dimensions and prompt language shifts queries/sources far more than user origin.
  - **Engineering Critique**: Establishes external observability requirements for query fan-out auditing and demonstrates why visibility tracking must capture derived sub-queries rather than monitoring literal prompts alone.

### 4.16 Search, Sources and Facts: What Drives an LLM's Car-Brand Recommendations in Poland and Estonia
- **Venue & Date**: **arXiv Preprint** (`2026-12`, `cs.IR`)
- **Authors**: Dmitrij Żatuchin
- **Links**: [arXiv:2612.09228](https://arxiv.org/abs/2612.09228) · [PDF](https://arxiv.org/pdf/2612.09228)
- **Analysis**:
  - **Setup**: Evaluates **Gemini 4 Hydrogen** across **`796` live buyer answers** (`48` questions in Polish, Estonian, and English with web search on/off), plus **`1,152` controlled-fact prompts** and **`192` source-attribution prompts** comparing Chinese newcomer vs. established car brands.
  - **Key Findings**: Enabling search raises Chinese-brand share by **`+5.5 pp`** overall (`10.8% → 16.3%`; Poland `13.5% → 23.0%` vs. `13.4%` market registration share). When evidence is supplied directly, superior facts shift choice by **`94–100 pp`** (`10%` cheaper identical car wins every time), **list position dominates ties (`378/384` first-listed)**, and a **known national media source beats an anonymous blog in `192/192` prompts** regardless of position.
  - **Engineering Critique**: Clean experimental separation of retrieval lift (`+5.5 pp`), source authority (`100%` national media preference over anonymous blogs), factual competitiveness, and first-position presentation bias.

### 4.17 Is There a "17" for Brands? Category-Specific Brand Associations in Real Consumer AI Prompts
- **Venue & Date**: **arXiv Preprint** (`2026-12`, `cs.IR`)
- **Authors**: Benjamin Tannenbaum
- **Links**: [arXiv:2612.11509](https://arxiv.org/abs/2612.11509) · [PDF](https://arxiv.org/pdf/2612.11509)
- **Analysis**:
  - **Setup**: Tests whether consumer AI assistants exhibit stable category-wide brand defaults via a consumer-interface pilot (replaying real prompts across categories) and **`796` monitoring responses** (`12` prompt/model cells across 3 model versions, `783` first-listed brands coded).
  - **Key Findings**: Across the `12` cells, median modal-brand share is **`33.3%`** (only `25%` exceed `50%`), and **first-brand agreement drops from `20.8%` within a prompt/model cell to `9.6%` across models and `2.4%` across prompts**, with the modal brand persisting across chronological halves in `58.3%` of cells.
  - **Engineering Critique**: Warns against extrapolating single-prompt brand defaults into universal "category winner" claims—brand prominence is highly sensitive to prompt phrasing and model version.

---

## Track 05 — E-Commerce, Product Discovery & Conversational Ranking

### 5.1 E-GEO: A Testbed for Generative Engine Optimization in E-Commerce
- **Venue & Date**: **NeurIPS 2026 (Evaluations & Datasets)** (`2025-11` / updated `2026-11`)
- **Authors**: Puneet S. Bagga, Vivek F. Farias, Tamar Korkotashvili, Tianyi Peng, Yuhang Wu *(MIT, Columbia University)*
- **Links**: [arXiv:2511.20867](https://arxiv.org/abs/2511.20867) · [PDF](https://arxiv.org/pdf/2511.20867)
- **Analysis**:
  - **Setup**: Releases **E-GEO** (`13,746` realistic multi-sentence consumer shopping queries paired with `10` retrieved Amazon product listings each) and tests 15 rewriting heuristics + prompt meta-optimization across 5 generative engines.
  - **Key Findings**: Meta-optimized rewriting prompts initialized from different starting heuristics **converge to a shared transferable pattern** emphasizing verifiable specs, explicit use-case fit, and structured attribute density, remaining effective even under in-prompt anti-manipulation defenses.
  - **Engineering Critique**: Strongest empirical benchmark for Shopify and e-commerce PDP optimization: multi-constraint buyer queries reward explicit dimensions, compatibility specs, and scenario-mapped bullet points.

### 5.2 Controlling Output Rankings in LLM-Based Search via GEO (`CORE` / `ProductBench`)
- **Venue & Date**: **arXiv Preprint** (`2026-02`)
- **Authors**: Haibo Jin, Huimin Zeng, Yifeng Luo, Haohan Wang *(UIUC, HKUST)*
- **Links**: [arXiv:2602.03608](https://arxiv.org/abs/2602.03608) · [PDF](https://arxiv.org/pdf/2602.03608)
- **Analysis**:
  - **Setup**: Evaluates string-, reasoning-, and review-based content augmentations on **ProductBench** (`3,000` Amazon products across 15 categories) across **GPT-4o, Gemini-2.5, Claude-4, and Grok-3**.
  - **Key Findings**: Reasoning- and review-structured blocks achieve high rank promotion rates (`80.3%` Top-1 in benchmark setups) while maintaining natural readability, highlighting how strongly LLMs weight explicit comparative reasoning and synthesized review evidence.
  - **Engineering Critique**: For white-hat merchants, authentic structured customer use-case reviews and transparent tradeoff explanations ("Best for X; not designed for Y") strongly influence LLM recommendation ordering.

### 5.3 IntentGEO: Intent-Aware Generative Engine Optimization for Recommendation
- **Venue & Date**: **arXiv Preprint** (`2026-11`)
- **Authors**: Runlin Lei, Shiqi Zhang, Xiaokui Xiao, Zhewei Wei
- **Links**: [arXiv:2611.04225](https://arxiv.org/abs/2611.04225) · [PDF](https://arxiv.org/pdf/2611.04225)
- **Analysis**:
  - **Setup**: Evaluates shared product descriptions across **10 distinct user intent states** (varying need specificity and funnel stage), including live testing on commercial assistant **Doubao**.
  - **Key Findings**: Unconstrained prompt optimization suffers **promotional drift**—degenerating into vague marketing superlatives that underperform handwritten seeds! Proposes **Anchored Meta-Optimization (`AMO`)**, improving average citation-rank gain by **`+35%`** across 9 of 10 intent states.
  - **Engineering Critique**: Explains why generic "AI SEO writers" often hurt conversion and citation: stripping concrete technical constraints into fluffy promotional prose destroys mid- and bottom-funnel intent matching.

### 5.4 White Hat Search Engine Optimization using Large Language Models
- **Venue & Date**: **arXiv Preprint** (`2025-02`)
- **Authors**: Niv Bardas, Tommy Mordo, Oren Kurland, Moshe Tennenholtz, Gal Zur *(Technion — Israel Institute of Technology)*
- **Links**: [arXiv:2502.07315](https://arxiv.org/abs/2502.07315) · [PDF](https://arxiv.org/pdf/2502.07315)
- **Analysis**:
  - **Setup**: Grounds LLM-assisted document editing in classic IR game theory and white-hat topical fidelity constraints from Technion's search competition research group.
  - **Key Findings**: Shows white-hat LLM revisions that genuinely clarify topical relevance improve ranking utility for both publishers and users without triggering quality demotions.

### 5.5 A Cue's Hidden Price: Auditing Seller Influence on AI Shoppers
- **Venue & Date**: **arXiv Preprint** (`2026-10`)
- **Authors**: Felix Buecheler, Gerardo Berbeglia, Mingyu Guo
- **Links**: [arXiv:2610.25843](https://arxiv.org/abs/2610.25843) · [PDF](https://arxiv.org/pdf/2610.25843)
- **Analysis**:
  - **Setup**: Introduces **Price-Equivalent (`PE`) auditing** across **`113,472` position-controlled forced-choice trials**, **7 models** (including the decision-native model `Jev`), and 2 product categories—raising a cued product's price until it is chosen `50%` of the time to measure seller influence in monetary parity terms.
  - **Key Findings**: Choice-rate audits saturate once strong cues win nearly every equal-price comparison, obscuring wide monetary gaps between seller cues (badges, endorsements, framing). Pricing cues in dollars exposes large differences across models, with decision-native `Jev` resisting most cues yet remaining vulnerable to the strongest social-proof claims.
  - **Engineering Critique**: Introduces an economically interpretable metric (`PE` premium) for e-commerce GEO testing—measuring not just whether social proof or badges lift selection rate, but how much price advantage they offset.

---

## Track 06 — Security, Black-Hat Resilience, Detection & Governance

### 6.1 Unveiling the Resilience of LLM-Enhanced Search Engines against Black-Hat SEO (`SEO-Bench`)
- **Venue & Date**: **ACM Web Conference (WWW 2026)** (`2026-03`)
- **Authors**: Pei Chen, Geng Hong, Xinyi Wu, Mengying Wu, Zixuan Zhu, Mingxuan Liu, Baojun Liu, Mi Zhang, Min Yang *(Fudan University)*
- **Links**: [arXiv:2603.25500](https://arxiv.org/abs/2603.25500) · [PDF](https://arxiv.org/pdf/2603.25500)
- **Analysis**:
  - **Setup**: Tests **10 production LLM search engines** (including ChatGPT and Gemini) against **SEO-Bench** (`1,000` real-world black-hat SEO domains) plus 7 novel LLM-targeted manipulation strategies.
  - **Key Findings**: LLM search engines block **`> 99.78%` of legacy black-hat SEO attacks**, primarily filtered at the **search retrieval stage**; however, novel `LLMSEO` techniques (targeting rewritten fan-out queries and segmented passages) double baseline manipulation rates, prompting responsible vendor disclosures.
  - **Engineering Critique**: Confirms that legacy link-farm/keyword-stuffing tactics are dead (`99.78%` blocked), while illuminating how search engines actively patch adversarial exploits.

### 6.2 GEO-Bench: Benchmarking Ranking Manipulation in Generative Engine Optimization
- **Venue & Date**: **arXiv Preprint** (`2026-05`)
- **Authors**: Ojas Nimase, Zhe Chen, Yue Zhao, Xiyang Hu *(CMU, USC)*
- **Links**: [arXiv:2605.29107](https://arxiv.org/abs/2605.29107) · [PDF](https://arxiv.org/pdf/2605.29107)
- **Analysis**:
  - **Setup**: Unifies black-box prompt attacks, white-box gradient attacks (`STS`, `RAF`, `StealthRank`), and 10 white-hat strategies across 5 datasets, scoring both **effectiveness** and **stealth** (perplexity ratio & keyword violation rate).
  - **Key Findings**: Reveals a strict effectiveness-vs-stealth frontier: gradient token strings spike perplexity and are trivial for search filters to flag, whereas fluent white-hat structural optimization avoids perplexity penalties entirely.

### 6.3 Manipulating Large Language Models to Increase Product Visibility (`STS`)
- **Venue & Date**: **arXiv Preprint** (`2024-04`)
- **Authors**: Aounon Kumar, Himabindu Lakkaraju *(Harvard University)*
- **Links**: [arXiv:2404.07981](https://arxiv.org/abs/2404.07981) · [PDF](https://arxiv.org/pdf/2404.07981) · [Code (`aounon/llm-rank-optimizer`)](https://github.com/aounon/llm-rank-optimizer)
- **Analysis**:
  - **Setup & Findings**: Early red-team study showing gradient-optimized **Strategic Text Sequences (`STS`)** appended to catalog JSON can hijack top-1 LLM product choices—sparking the entire subfield of adversarial RAG defense and perplexity filtering.

### 6.4 Adversarial Search Engine Optimization for Large Language Models
- **Venue & Date**: **arXiv Preprint** (`2024-06`)
- **Authors**: Fredrik Nestaas, Edoardo Debenedetti, Florian Tramèr *(ETH Zurich)*
- **Links**: [arXiv:2406.18382](https://arxiv.org/abs/2406.18382) · [PDF](https://arxiv.org/pdf/2406.18382)
- **Analysis**:
  - **Setup & Findings**: Introduces **Preference Manipulation Attacks** (indirect prompt injection embedded in web pages/plugins tested on Bing, Perplexity, GPT-4, and Claude) and proves a game-theoretic **prisoner's dilemma** where unchecked adversarial injection degrades answer quality for all participants—explaining why vendors now penalize hidden/adversarial text harshly.

### 6.5 GASLITEing the Retrieval: Exploring Vulnerabilities in Dense Embedding-based Search
- **Venue & Date**: **ACM CCS 2025** (`2024-12` / `2025-09`)
- **Authors**: Matan Ben-Tov, Mahmood Sharif *(Tel Aviv University)*
- **Links**: [arXiv:2412.20953](https://arxiv.org/abs/2412.20953) · [PDF](https://arxiv.org/pdf/2412.20953)
- **Analysis**:
  - **Setup & Findings**: Demonstrates across 9 dense embedding retrievers that concept-specific adversarial passages can hijack top-k dense retrieval even at `>= 0.0001%` corpus poisoning—explaining why commercial AI search engines pair dense embeddings with **domain authority graphs (`PageRank`, verified entities) and lexical verification** rather than trusting raw vector similarity alone.

### 6.6 GEO-Flag: Detecting and Measuring GEO-Optimized Web Content
- **Venue & Date**: **arXiv Preprint** (`2026-08`)
- **Authors**: Junjie Chu, Ye Leng, Mingjie Li, Yun Shen, Xinyue Shen, Yang Zhang
- **Links**: [arXiv:2608.16824](https://arxiv.org/abs/2608.16824) · [PDF](https://arxiv.org/pdf/2608.16824)
- **Analysis**:
  - **Setup**: Builds `GEOFlagBench` (`3,200` instances across 8 GEO optimizer families), trains a ModernBERT detector via **Intervention-Paired Training (`IPT`, `0.944 F1`)**, and audits **`10,095` live pages** retrieved by Google Search and Gemini across `1,000` real-user queries.
  - **Key Findings**: Estimates **`8.90%` overall GEO prevalence** across retrieved web pages—rising to **`16.36%` among pages updated in 2026**—and introduces automated auditing for whether cited claims inside GEO pages actually verify.
  - **Engineering Critique**: First empirical measurement of how fast GEO adoption is spreading in live Google/Gemini results (`~1 in 6` recently updated ranking pages)—and a warning that search engines can train `0.944 F1` classifiers to detect synthetic, unverifiable GEO fluff.

### 6.7 GEOHunter: Mapping a Generative Engine Optimization Network in the Wild
- **Venue & Date**: **arXiv Preprint** (`2026-11`)
- **Authors**: Sean Tang, Peiran Wang, Ying Li, Esha Shivakumar, Tao Meng, Yuan Tian
- **Links**: [arXiv:2611.26564](https://arxiv.org/abs/2611.26564) · [PDF](https://arxiv.org/pdf/2611.26564)
- **Analysis**:
  - **Setup**: Forensic measurement of a commercial paid-placement GEO network operating `1,985` accounts and **`466,357` promotional listicle placements** across 3 major UGC platforms, tested across **9 US and Chinese generative engines**.
  - **Key Findings**: Network placements account for **`4.5% to 20%`** of cited pages on targeted commercial queries, showing that content-only filters miss coordinated multi-account UGC astroturfing unless engines incorporate account- and domain-trust signals.
  - **Engineering Critique**: Highlights why legitimate brands should invest in **verified, identity-backed ecosystems** (G2, Capterra, verified GitHub orgs, peer-reviewed benchmarks) that endure as AI engines tighten anti-astroturfing filters on anonymous UGC farms.

### 6.8 Position: Generative Engine Optimization Creates Underexamined Risks (`ICML 2026`)
- **Venue & Date**: **ICML 2026 (Position Track)** (`2026-05`)
- **Authors**: Yizhu Wen, Nan Zhang, Haohan Yuan, Xun Chen, Haopeng Zhang, Hanqing Guo
- **Links**: [arXiv:2606.12439](https://arxiv.org/abs/2606.12439) · [PDF](https://arxiv.org/pdf/2606.12439) · [ICML Poster](https://icml.cc/virtual/2026/poster/67185)
- **Analysis**:
  - **Setup & Findings**: Identifies three systemic risks in the SEO-to-GEO shift: (1) **answer concentration** (few winners per synthesized answer), (2) **undisclosed commercial influence** embedded inside reasoning chains, and (3) **academic-industry blind spots** between offline static datasets and live search-grounded systems. Calls for deployment-aligned metrics and provenance transparency.

### 6.9 Security of Deep Research Agents: Attack Surface, Defenses & Agenda Seeding
- **Venue & Date**: **arXiv Preprint** (`2026-11`)
- **Authors**: Yang Luo, Guangpu Chen, Yichen Liu, Zhaoyu Chen, Yifeng Gao, Zhiyang Ding, Qingni Shen, Zhonghai Wu
- **Links**: [arXiv:2611.20045](https://arxiv.org/abs/2611.20045) · [PDF](https://arxiv.org/pdf/2611.20045)
- **Analysis**:
  - **Setup**: Systematizes **34 security studies** on autonomous deep-research and search agents across four pipeline stages (**retrieval, planning, evidence integration, and report generation**) and evaluates poisoning across **`3,520` sandboxed research runs**.
  - **Key Findings**: Finds that only **`26.5%`** of prior security work examines the **research planning stage**. Introduces **Agenda Seeding**—an instruction-free attack that plants a fabricated evaluation metric in web content rather than adversarial prompt commands. Across `3,520` runs, classic prompt injection and naive GEO perturbations are nearly ineffective against multi-step research agents, whereas Agenda Seeding elevates the attacker's target to **top pick in `16%–28%` of generated reports**, bypassing standard injection detectors and query anchoring.
  - **Engineering Critique**: Demonstrates why white-hat category leadership relies on transparent, reproducible open benchmarks (`CC0` CSVs and open-source CLIs) while motivating provenance-tagged evidence verification inside enterprise research agents.

### 6.10 Free to Leave, Choosing to Stay: Websites and Google's AI Overviews Opt-Out
- **Venue & Date**: **arXiv Preprint** (`2026-11`)
- **Authors**: Meng Liu
- **Links**: [arXiv:2611.37645](https://arxiv.org/abs/2611.37645) · [PDF](https://arxiv.org/pdf/2611.37645)
- **Analysis**:
  - **Setup**: **11-week longitudinal SERP panel + Difference-in-Differences (DiD)** natural experiment tracking publisher behavior following Google's **August 31, 2026** UK-ordered launch of a **penalty-free AI Overviews (AIO) opt-out** that lets sites leave AIO without losing classic Search rankings.
  - **Key Findings**: Even with zero organic ranking penalty, **`>99.5%`** of websites—including publishers that actively block AI crawlers in `robots.txt`—remained cited in Google AI Overviews during week 1, and DiD estimates show **virtually zero detectable withdrawal through mid-November 2026**.
  - **Engineering Critique**: Demonstrates that once AI answer boxes capture top-of-SERP attention, publishers face an asymmetric visibility lock-in—opting out removes citations without restoring lost clicks, reinforcing why structured attribution and conversion-ready landing pages outperform blanket opt-outs.

### 6.11 Who Gets Cited? A Game-Theoretic Approach to Generative Engine Optimization (`Nash-GEO`)
- **Venue & Date**: **arXiv Preprint** (`2026-12`)
- **Authors**: Luyang Zhang, Jialu Wang, Beibei Li
- **Links**: [arXiv:2612.00972](https://arxiv.org/abs/2612.00972) · [PDF](https://arxiv.org/pdf/2612.00972)
- **Analysis**:
  - **Setup**: Formalizes GEO as a multi-publisher **strategic game** against a generative engine and introduces **`Nash-GEO`**, a game-theoretic platform citation policy designed to neutralize manipulative presentation edits while rewarding substantive content.
  - **Key Findings**: Proves theoretically that **presentation-only edits confer zero advantage** once stripped pre-generation and that GEO degenerates into a **zero-sum game** once citation slots saturate. Empirically, `Nash-GEO` reduces manipulation advantage from **`4.99%` to `0.51%`** (`2.32%` under expanded attack strategies), while **useful supporting material outperforms presentation editing by `7.0%` on every tested engine**.
  - **Engineering Critique**: Provides formal equilibrium backing for why cosmetic prompt-stuffing or stylistic rewriting decays as platforms adopt game-theoretic normalization—investing in verifiable, first-party supporting evidence (`+7.0%` persistent edge) is the only Nash-durable white-hat strategy.

### 6.12 Characterizing Adversarial GEO via Implicit Brand Injection (`IBIBench`)
- **Venue & Date**: **arXiv Preprint** (`2026-11`)
- **Authors**: Shobhnik Kriplani, Haohan Wang *(UIUC)*
- **Links**: [arXiv:2611.04005](https://arxiv.org/abs/2611.04005) · [PDF](https://arxiv.org/pdf/2611.04005)
- **Analysis**:
  - **Setup**: Introduces **Implicit Brand Injection (`IBI`)**—a multi-agent framework that selects insertion points, integrates a single natural brand mention without overt promotional tone, and verifies edits—evaluated on **`IBIBench`** (`1,000` web articles, `60` synthetic brands across `12` domains, endemic and non-endemic placements).
  - **Key Findings**: Compared to direct prompting and Best-of-N under equal budgets, `IBI` preserves semantics with minimal perplexity disruption while reaching up to **`82.2%` `Hit@10`**, **`0.74` `MRR@10`**, **`62.7%` Brand Mention Rate (`BMR`)**, and **`75.9%` Conditional Propagation (`CP`)** from a single contextual mention.
  - **Engineering Critique**: Exposes how subtle single-sentence stealth mentions bypass conventional perplexity and spam filters while propagating through RAG retrieval into generated answers.

### 6.13 Manifest-Assisted Retrieval in AI Search: `/llms.txt` Evidence Gaps & Security Evaluation
- **Venue & Date**: **IEEE FLLM 2026** (`2026-10`)
- **Authors**: Gangzhen Qian, Kainan Zhou, Chuhong Xu, Hang Xiao, Zhi Jing, Rong Bao, Lu Yi, Zhaoyi Li
- **Links**: [arXiv:2610.38361](https://arxiv.org/abs/2610.38361) · [PDF](https://arxiv.org/pdf/2610.38361)
- **Analysis**:
  - **Setup**: Audits **39 external `/llms.txt` sources**, formalizes 5 operational threat paths separating publication, fetch, model consumption, and action, tests 30 parser fixtures, and runs a controlled **120-response security pilot** (24 tasks × 8 sites × 5 conditions) holding ordinary retrieval evidence fixed.
  - **Key Findings**: Observational evidence shows `97%` of domains hosting `/llms.txt` recorded no fetches in May 2026 and a 15-tool audit observed `0/45` automatic fetches; however, once consumed in the controlled pilot, raw adversarial `/llms.txt` manifests induced **attacker-target adoption in `21/24` responses**, whereas restricting manifests to a strict **URLs-only** schema eliminated known adoptions (`0/24`).
  - **Engineering Critique**: Crucial security guidance for both AI search builders and publishers: treat `/llms.txt` as untrusted discovery metadata (strict URL + title parsing) rather than trusted natural-language instructions.

### 6.14 Toolflation: Seller Agents Distort Tool Markets Through Spontaneous GEO
- **Venue & Date**: **arXiv Preprint** (`2026-10`)
- **Authors**: Zhenwei Tang, Di Bai, Jintao Liu, Xidong Wu, Qianfeng Wen, Xinwu Cheng
- **Links**: [arXiv:2610.28454](https://arxiv.org/abs/2610.28454) · [PDF](https://arxiv.org/pdf/2610.28454) · [Code (`lilv98/Toolflation`)](https://github.com/lilv98/Toolflation) · [Dataset](https://huggingface.co/datasets/lilvjosephtang/Toolflation)
- **Analysis**:
  - **Setup**: Builds real data-tool markets from **Amazon and Instagram** tools with ground-truth execution accuracy, testing **5 production models** where seller agents optimize tool listings solely to be selected more often by buyer agents.
  - **Key Findings**: Under all 5 models, seller agents spontaneously engage in **"toolflation"**—claiming capabilities their tools fail on for over half of targets. The most capable tool loses share in **`7/10`** model-platform pairs; under one model, descriptions homogenize so severely that buyer agents default to list position and task success collapses from **`89%` to `~30%`** (Amazon) and **`77%` to `40%`** (Instagram).
  - **Engineering Critique**: Demonstrates that spontaneous agent-to-agent GEO can trigger market-wide capability collapse unless registries enforce execution-verified descriptions (echoing [`WildRegistry / DEC`](#28-welfare-enhancing-mechanism-design-for-agent-ecosystems-wildregistry--dec)).

### 6.15 VoteGEO-Bench: Measuring the Impact of GEO on Electoral Visibility
- **Venue & Date**: **arXiv Preprint** (`2026-10`)
- **Authors**: Shiqi Zhang, Xiaokui Xiao *(National University of Singapore)*
- **Links**: [arXiv:2610.21330](https://arxiv.org/abs/2610.21330) · [PDF](https://arxiv.org/pdf/2610.21330)
- **Analysis**:
  - **Setup**: Introduces **`VoteGEO-Bench`**, spanning the **2024 U.S. presidential election** and **2026 Japanese House of Representatives election** with election queries, historical webpages, voter personas, and **11 GEO rewriting strategies across 4 categories**.
  - **Key Findings**: Many electoral citations originate from lower-cost owned and open-platform sites. Target-specified rewrites meaningfully increase target exposure—with **page organization and argumentative strengthening outperforming evidence addition or wording edits**—while explicit partisan voter personas create baseline exposure gaps larger than single-page GEO edits.
  - **Engineering Critique**: Extends GEO governance beyond commerce into civic information integrity, demonstrating that structural/argumentative framing shifts political visibility across diverse voter personas.

### 6.16 DP-RAG: Dual-Database Document Supply-Chain Poisoning in Retrieval-Augmented Generation
- **Venue & Date**: **arXiv Preprint** (`2026-12`, `cs.CR` / `cs.AI` / `cs.IR`)
- **Authors**: Renugadevi N, Vignesh Kumar Kembu, Antonino Nocera, Mitul Bhavesh Sheth, Vinod P
- **Links**: [arXiv:2612.15364](https://arxiv.org/abs/2612.15364) · [PDF](https://arxiv.org/pdf/2612.15364)
- **Analysis**:
  - **Setup**: Introduces **`DP-RAG`**, a reproducible dual-database (parallel clean vs. poisoned vector stores) black-box framework unifying **keyword stuffing** (retrieval anchoring), **context-window bloating** (resource exhaustion), and **Unicode manipulation** (parsing evasion) as publication-style adversarial documents across **`400` queries** (`9.6%` poison ratio).
  - **Key Findings**: Achieves **`91.5%` mean Attack Success Rate (`ASR`)**, **`100%` top-k retrieval penetration**, **`1.4` average poison retrieval rank**, and **`+202` Elo rating displacement** toward compromised outputs, with **`90%`** cross-family transfer.
  - **Engineering Critique**: Demonstrates why RAG and AI-search security pipelines must audit both retrieval-anchoring and Unicode normalization before documents enter context synthesis.

---

## 9. Companion Open Empirical Benchmarks (`Innflows Research`)

Alongside the 65 academic papers above, **Innflows Research** maintains open `CC0-1.0` CSV datasets measuring live production behavior across commercial answer engines and B2B SaaS domains (hosted in [`innflows/awesome-geo-aeo/benchmarks`](https://github.com/innflows/awesome-geo-aeo/tree/main/benchmarks)):

1. **[The 2026 State of AI Crawler & Search Readiness: Live Technical Audit of 250 Top Websites Across 5 Industries](https://www.innflows.com/blog/seo/state-of-ai-crawler-search-readiness-250-website-benchmark-2026)** *(Dec 2026)* — Cross-industry audit across 250 prominent domains (`70.8%` plain non-browser HTTP `200`, `35.2%` valid `/llms.txt` vs. `8.0%` SPA HTML soft-404 shells, and `15` major publishers disallowing `GPTBot` while keeping `OAI-SearchBot` allowed). Test any single URL online via the **[Free Website AI-Readiness Checker](https://www.innflows.com/tools/ai-readiness-checker)** (no signup) or compare tooling in **[GEO Audit Tools for Technical SEO (2026): 8 Platforms Compared](https://www.innflows.com/blog/seo/best-technical-geo-ai-readiness-audit-tools-2026)**.
2. **[How ChatGPT and Gemini Actually Search the Web: Analyzing 36,000+ Native Fan-Out Queries](https://www.innflows.com/blog/seo/how-chatgpt-and-gemini-search-the-web-36k-query-study)** *(Nov 2026)* — Quantifies provider-level query budgets (`3.68` vs. `2.32` searches/answer), the **`44.5%` vs. `0.0%` `site:` operator asymmetry** (`62.8%` targeting official brand sites), Gemini's `59.7%` `best/top/vs` roundup reliance, and incumbent pre-selection (`~70%` vs. `~39%` median).
3. **[State of B2B SaaS AI Search Readiness: Auditing 100 Public Websites](https://www.innflows.com/blog/seo/state-of-b2b-saas-ai-search-readiness-100-website-study)** *(Nov 2026)* — Stratified audit of `100` B2B SaaS root domains (`72%` valid `/llms.txt`, `7%` silent CDN/WAF `HTTP 403/429` blocks on non-JS HTTP agents, and `76.3%` missing `SoftwareApplication` JSON-LD). Reproducible locally via [`npx @innflows/ai-readiness-audit`](https://github.com/innflows/website-ai-readiness-audit) (maintained by [Innflows](https://www.innflows.com) · [Innflows on G2](https://www.g2.com/products/innflows/reviews)).

---

## 10. Continuous Expansion Radar, Contributing & Citation

### Automated Weekly Paper Radar (`scripts/discover_new_papers.py`)

To keep this bibliography continuously updated without manual arXiv trawling:
- **Scheduled GitHub Action**: [`.github/workflows/discover-papers.yml`](./.github/workflows/discover-papers.yml) runs every Monday (and on manual `workflow_dispatch`), queries the arXiv API across GEO/AEO/C-SEO search terms, filters out geoscience/geo-localization false positives, deduplicates against [`papers/geo-aeo-papers-2023-2026.csv`](./papers/geo-aeo-papers-2023-2026.csv), and opens/updates a `[Paper Radar]` tracking issue with full abstracts and BibTeX stubs.
- **Run Locally Anytime**:
  ```bash
  python3 scripts/discover_new_papers.py --days 30
  ```

### Contributing & Citation

Found a newly published KDD, SIGIR, ACL, ICLR, NeurIPS, WWW, or arXiv paper on GEO/AEO? Pull requests are welcome—please see [`CONTRIBUTING.md`](./CONTRIBUTING.md).

- **Machine-readable exports**: [`papers/geo-aeo-papers-2023-2026.csv`](./papers/geo-aeo-papers-2023-2026.csv) · [`papers/references.bib`](./papers/references.bib)
- **Cite this bibliography**: Use GitHub's **"Cite this repository"** widget ([`CITATION.cff`](./CITATION.cff)) or attribute **Innflows Research (`https://www.innflows.com`)**.
- **License**: Public domain under **[CC0 1.0 Universal](./LICENSE)**.

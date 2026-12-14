# A Synthesis of Generative & Answer Engine Optimization Research (2023–2026): From In-Context Rewriting to End-to-End Retrieval Games

> **Author**: Innflows Research ([https://www.innflows.com](https://www.innflows.com))  
> **Literature Window**: November 2023 – December 2026 (**60 core studies** across KDD, NeurIPS, ICLR, ACL, WWW, ICML, ACM CCS, IEEE FLLM, MDPI, and arXiv)  
> **Annotated Bibliography & Exports**: [`README.md` (52 Paper Analyses)](./README.md) · [`papers/geo-aeo-papers-2023-2026.csv`](./papers/geo-aeo-papers-2023-2026.csv) · [`SURVEY_CN.md`（中文完整综述）](./SURVEY_CN.md)

---

## Abstract

As search-grounded Large Language Models—including ChatGPT Search, Google AI Overviews, Google AI Mode, Gemini, Perplexity, Claude, Grok, DeepSeek, and Qwen—reshape information discovery, traditional ten-blue-link Search Engine Optimization (SEO) is expanding into **Generative Engine Optimization (GEO)** and **Answer Engine Optimization (AEO)**. Since Aggarwal et al. (KDD 2024) formalized GEO, academic output has grown rapidly across information retrieval, natural language processing, e-commerce, and security venues.

Yet practitioner discourse frequently misinterprets early experimental results—treating fixed-context visibility gains (`+40%`) as guarantees of live web discoverability, or conflating factual absorption with explicit clickable citations. This survey synthesizes **52 foundational and recent papers (2023–2026)** into: (1) a **three-generation evolutionary timeline**, (2) a **five-stage stochastic visibility funnel**, (3) an **evidence-backed resolution of six industry debates**, (4) a **side-by-side comparison of 17 open benchmarks and 6 algorithmic families**, and (5) a **scientifically rigorous protocol for multi-engine measurement and causal traffic attribution**.

---

## 1. Three Generations of GEO & AEO Research (2023–2026)

### Generation 1 (Late 2023 – 2024): Fixed-Context Heuristics & Early Adversarial Red-Teaming
- **Representative Works**: [`GEO` (KDD 2024)](https://arxiv.org/abs/2311.09735), [`STS` (Harvard 2024)](https://arxiv.org/abs/2404.07981), [`Preference Manipulation Attacks` (ETH Zurich 2024)](https://arxiv.org/abs/2406.18382), [`ConflictBank` (2024)](https://arxiv.org/abs/2408.12076), [`GASLITE` (ACM CCS 2025)](https://arxiv.org/abs/2412.20953).
- **Contributions & Limits**: Defined generative engines and position-adjusted visibility metrics, proving that **quantitative statistics, inline source citations, and quotations** outperform keyword stuffing inside a pre-retrieved 5-passage context (`GEO-bench`). Simultaneously, security studies demonstrated gradient-based and prompt-injection ranking hijacks. However, Generation 1 largely abstracted away **live web crawling, hybrid retrieval, reranking, and multi-competitor dynamics**.

### Generation 2 (2025): End-to-End Retrieval Coupling, Multi-Actor Competition & Live Engine Audits
- **Representative Works**: [`White-Hat LLM SEO` (Technion 2025)](https://arxiv.org/abs/2502.07315), [`C-SEO Bench` (NeurIPS 2025)](https://arxiv.org/abs/2506.11097), [`RAID` (2025)](https://arxiv.org/abs/2508.11158), [`How to Dominate AI Search` (U of Toronto 2025)](https://arxiv.org/abs/2509.08919), [`GEO-16` (2025)](https://arxiv.org/abs/2509.10762), [`Content is Goliath` (UW 2025)](https://arxiv.org/abs/2509.14436), [`AutoGEO` (ICLR 2026 / 2025-10)](https://arxiv.org/abs/2510.11438), [`E-GEO` (NeurIPS 2026 / 2025-11)](https://arxiv.org/abs/2511.20867).
- **Paradigm Shift**: Integrating retrieval into evaluation ([`C-SEO Bench`](https://arxiv.org/abs/2506.11097)) revealed that stylistic C-SEO rewrites often **degrade upstream retrieval ranking** and converge toward a congested zero-sum equilibrium as competitor adoption rises. Observational studies of live engines ([`2509.08919`](https://arxiv.org/abs/2509.08919), [`2509.10762`](https://arxiv.org/abs/2509.10762)) uncovered AI search's **overwhelming preference for third-party Earned Media** alongside semantic HTML, metadata freshness, and `Schema.org` markup.

### Generation 3 (2026): Surgical Citation Repair, Structural Engineering, Parametric Bias Audits & Ecosystem Governance
- **Representative Works**: [`IF-GEO`](https://arxiv.org/abs/2601.13938), [`CORE`](https://arxiv.org/abs/2602.03608), [`SAGEO Arena` (KDD 2026)](https://arxiv.org/abs/2602.12187), [`AgentGEO` (NeurIPS 2026)](https://arxiv.org/abs/2603.09296), [`AgenticGEO`](https://arxiv.org/abs/2603.20213), [`SEO-Bench` (WWW 2026)](https://arxiv.org/abs/2603.25500), [`GEO-SFE`](https://arxiv.org/abs/2603.29979), [`Don't Measure Once`](https://arxiv.org/abs/2604.07585), [`MAGEO` (ACL 2026)](https://arxiv.org/abs/2604.19516), [`FeatGEO` (ACL 2026)](https://aclanthology.org/2026.acl-long.929/), [`GEO-Bench Manipulation`](https://arxiv.org/abs/2605.29107), [`ChatGPT Referral Natural Exp`](https://arxiv.org/abs/2606.04362), [`ICML 2026 Position`](https://arxiv.org/abs/2606.12439), [`GEO at Scale (100K+)`](https://arxiv.org/abs/2606.20065), [`Critical Survey (45 Studies)`](https://arxiv.org/abs/2607.14035), [`GEO-Flag`](https://arxiv.org/abs/2608.16824), [`Beyond the Vacuum`](https://arxiv.org/abs/2608.27631), [`VoteGEO-Bench`](https://arxiv.org/abs/2610.21330), [`Location Audit`](https://arxiv.org/abs/2610.24081), [`A Cue's Hidden Price`](https://arxiv.org/abs/2610.25843), [`Toolflation`](https://arxiv.org/abs/2610.28454), [`GEO Citation Ranker 4B`](https://arxiv.org/abs/2610.38090), [`/llms.txt Security` (IEEE FLLM 2026)](https://arxiv.org/abs/2610.38361), [`AIO Medical Audit`](https://arxiv.org/abs/2610.39339), [`News Concentration`](https://arxiv.org/abs/2610.40164), [`LIVE-GEO`](https://arxiv.org/abs/2611.01126), [`IBIBench`](https://arxiv.org/abs/2611.04005), [`IntentGEO`](https://arxiv.org/abs/2611.04225), [`Auditing Brand Bias`](https://arxiv.org/abs/2611.07614), [`GEOHunter`](https://arxiv.org/abs/2611.26564), [`Ask Again`](https://arxiv.org/abs/2611.30819), [`WildRegistry / DEC`](https://arxiv.org/abs/2611.33627), [`Citation Metrics Identifiability`](https://arxiv.org/abs/2611.36697), [`YC 600-Startup Crawler Audit`](https://arxiv.org/abs/2611.36714), [`Deep Research Security`](https://arxiv.org/abs/2611.20045), [`AIO Opt-Out DiD`](https://arxiv.org/abs/2611.37645), [`Nash-GEO`](https://arxiv.org/abs/2612.00972), [`AI Crawler Refetch Survival`](https://arxiv.org/abs/2612.02670), [`AI Crawler First-Fetch Survival`](https://arxiv.org/abs/2612.05157).
- **Breakthroughs**: Separates content contribution from explicit link citation (`5%` surgical edits yielding `+15–40%` citation gains in [`AgentGEO`](https://arxiv.org/abs/2603.09296)), proves pure structural optimization lifts citations by `+17.3%` ([`GEO-SFE`](https://arxiv.org/abs/2603.29979)), isolates causal ChatGPT referral lift (`1.82×` net of `3.5×` platform growth in [`2606.04362`](https://arxiv.org/abs/2606.04362)), quantifies parametric brand familiarity barriers (`1.4×–2.8×` in [`2611.07614`](https://arxiv.org/abs/2611.07614)), measures multi-week AI crawler discovery (`28%–47%` 30-day reach vs. `80%–97%` Googlebot in [`2612.05157`](https://arxiv.org/abs/2612.05157)) and refetch lag (`28d` OpenAI / `>90d` Perplexity vs. `13d` Googlebot in [`2612.02670`](https://arxiv.org/abs/2612.02670)), documents `>99.5%` publisher retention under penalty-free Google AIO opt-outs ([`2611.37645`](https://arxiv.org/abs/2611.37645)), maps wild GEO prevalence (`16.36%` of 2026-updated pages in [`GEO-Flag`](https://arxiv.org/abs/2608.16824)) and coordinated paid UGC networks ([`GEOHunter`](https://arxiv.org/abs/2611.26564)), designs game-theoretic `Nash-GEO` policies cutting manipulation advantage from `4.99%` to `0.51%` ([`2612.00972`](https://arxiv.org/abs/2612.00972)), quantifies `32%` rank-1 answer-list flips across `60,000` live responses ([`Ask Again`](https://arxiv.org/abs/2611.30819)), introduces `DEC` (`+2.01` Welfare Gain) for multi-agent profile competition ([`WildRegistry`](https://arxiv.org/abs/2611.33627)), tests live-web GEO durability and numerical faithfulness ([`LIVE-GEO`](https://arxiv.org/abs/2611.01126)), distills an open `4B` cross-engine citation ranker ([`2610.38090`](https://arxiv.org/abs/2610.38090)), audits `/llms.txt` prompt-injection threats ([`2610.38361`](https://arxiv.org/abs/2610.38361)), and quantifies spontaneous agent-market distortion ([`Toolflation`](https://arxiv.org/abs/2610.28454)) and media concentration (`2.08×` traffic in [`2610.40164`](https://arxiv.org/abs/2610.40164)).

---

## 2. Unified Theoretical Model: The Five-Stage Stochastic Visibility Funnel

Synthesizing [`Martinez (2026)`](https://arxiv.org/abs/2607.14035), [`SAGEO Arena (KDD 2026)`](https://arxiv.org/abs/2602.12187), and [`AgentGEO (NeurIPS 2026)`](https://arxiv.org/abs/2603.09296), durable generative search visibility requires clearing five sequential gates:

```mermaid
flowchart LR
    S1["1. Crawl & Parsing<br/>SSR HTML + Schema.org"] --> S2["2. Query Fan-Out & Recall<br/>Lexical/Dense + Brand Priors"]
    S2 --> S3["3. Rerank & Context Budget<br/>Multi-Query Fit & Spam Filter"]
    S3 --> S4["4. Synthesis & Attribution<br/>Contribution vs. URL Citation"]
    S4 --> S5["5. Rank, Sentiment & Clicks<br/>Order, Framing & Referral"]
```

1. **Stage 1 — Crawl, Edge Access & Structural Parsing**: Stripping HTML/Schema metadata impairs downstream reranking ([`SAGEO Arena`](https://arxiv.org/abs/2602.12187)); semantic HTML, visible freshness metadata, and `Schema.org` JSON-LD strongly predict live citation ([`GEO-16`](https://arxiv.org/abs/2509.10762)); and AI search crawlers lag Googlebot sharply on both 30-day new-page reach (`28%–47%` vs. `80%–97%`, [`2612.05157`](https://arxiv.org/abs/2612.05157)) and median refetch cadence (`28d` OpenAI / `>90d` Perplexity vs. `13d`, [`2612.02670`](https://arxiv.org/abs/2612.02670)).
2. **Stage 2 — Query Fan-Out & Candidate Retrieval**: Over-aggressive stylistic rewriting erodes lexical/topical retrieval scores ([`C-SEO Bench`](https://arxiv.org/abs/2506.11097)); top-quintile brands hold a `1.4×–2.8×` parametric recall advantage ([`2611.07614`](https://arxiv.org/abs/2611.07614)); and location channels diverge sharply between ChatGPT (declared city) and Gemini (network IP country, [`2610.24081`](https://arxiv.org/abs/2610.24081)).
3. **Stage 3 — Reranking & Context Allocation**: Over `99.78%` of legacy black-hat spam is eliminated before synthesis ([`SEO-Bench`, WWW 2026](https://arxiv.org/abs/2603.25500)); single pages serving heterogeneous buyer queries require conflict-aware instruction fusion ([`IF-GEO`](https://arxiv.org/abs/2601.13938)) and prospective searcher intent modeling ([`RAID`](https://arxiv.org/abs/2508.11158)).
4. **Stage 4 — Factual Absorption vs. Explicit URL Citation**: Models frequently synthesize facts without citing the source URL unless claims carry distinct quantitative anchors, unambiguous entity attribution, and extractable macro/meso/micro layout ([`AgentGEO`](https://arxiv.org/abs/2603.09296), [`GEO-SFE`](https://arxiv.org/abs/2603.29979), [`ConflictBank`](https://arxiv.org/abs/2408.12076)).
5. **Stage 5 — Output Ordering, Sentiment Stability & Referral Traffic**: Unconstrained prompt optimization drifts into vague promotional copy that underperforms across buyer intent stages unless anchored (`+35%` gain with `AMO` in [`IntentGEO`](https://arxiv.org/abs/2611.04225)); brand sentiment flips `6.7×` more frequently than mention presence ([`2606.20065`](https://arxiv.org/abs/2606.20065)); and causal referral measurement requires subtracting ambient platform growth via untreated on-domain controls ([`2606.04362`](https://arxiv.org/abs/2606.04362)).

---

## 3. Resolving Six Core Industry Debates with Empirical Evidence

| Industry Claim / Debate | Verdict from the 2023–2026 Literature | Primary Evidence |
| :--- | :--- | :--- |
| **"GEO replaces traditional SEO; just rewrite copy for LLMs."** | **False.** Generation-only rewrites frequently degrade first-stage retrieval rank and turn zero-sum under competition; topical relevance + `Schema.org` + retrieval rank remain foundational. | [`2506.11097`](https://arxiv.org/abs/2506.11097), [`2602.12187`](https://arxiv.org/abs/2602.12187), [`2607.14035`](https://arxiv.org/abs/2607.14035) |
| **"If an LLM uses our facts, it will cite our link."** | **False.** Content contribution and URL citation decouple; diagnosing citation failures and editing just `5%` of text beats `25%` wholesale rewrites (`+15–40%` citation lift). | [`2603.09296`](https://arxiv.org/abs/2603.09296) |
| **"Layout and HTML structure don't matter if the text is good."** | **False.** Holding semantics constant, macro/meso/micro HTML chunking lifts citations by `+17.3%`; document-level structural features dominate lexical edits. | [`2603.29979`](https://arxiv.org/abs/2603.29979), [`ACL '26 FeatGEO`](https://aclanthology.org/2026.acl-long.929/), [`2509.10762`](https://arxiv.org/abs/2509.10762) |
| **"Startups can beat incumbents on unbranded prompts via on-page copy alone."** | **False.** Household brands appear in `73%` of answers vs. `11%` for niche brands (`1.4×–2.8×` parametric bias). Challengers must pair SSR specs with third-party Earned Media and ranked `best-of` listicles (`~21%` of all citations). | [`2509.08919`](https://arxiv.org/abs/2509.08919), [`2606.20065`](https://arxiv.org/abs/2606.20065), [`2611.07614`](https://arxiv.org/abs/2611.07614) |
| **"5× ChatGPT referral growth proves our AEO rewrite caused a 5× lift."** | **Overstated.** On `glasp.co`, raw referrals grew `5.7×`, but untreated same-domain pages grew `3.5×` from ChatGPT's user growth; true causal lift was `1.82×` (`2.27×` engaged). | [`2606.04362`](https://arxiv.org/abs/2606.04362) |
| **"Hidden prompt injection or paid anonymous UGC farms are safe shortcuts."** | **High risk.** Retrieval blocks `99.78%` of classic black-hat spam, perplexity filters catch gradient strings, `0.944 F1` GEO detectors are live, `Nash-GEO` cuts manipulation advantage from `4.99%` to `0.51%`, and paid UGC networks face account-level anti-astroturfing defenses. | [`2603.25500`](https://arxiv.org/abs/2603.25500), [`2605.29107`](https://arxiv.org/abs/2605.29107), [`2608.16824`](https://arxiv.org/abs/2608.16824), [`2611.26564`](https://arxiv.org/abs/2611.26564), [`2612.00972`](https://arxiv.org/abs/2612.00972) |

---

## 4. Side-by-Side Comparison of 17 Academic GEO Benchmarks

| Benchmark | Venue & Year | Scale & Corpus | Pipeline Coverage | Key Evaluation Metric |
| :--- | :--- | :--- | :--- | :--- |
| **`GEO-bench`** | [KDD 2024](https://arxiv.org/abs/2311.09735) | `10,000` queries × 9 datasets (fixed top-5) | Synthesis only | Position-Adjusted Word Count & Subjective Impression |
| **`ConflictBank`** | [arXiv 2024](https://arxiv.org/abs/2408.12076) | `7.45M` claim-evidence pairs / `553k` QA | Parametric vs. retrieved arbitration | Conflict resolution across 12 LLMs |
| **`C-SEO Bench`** | [NeurIPS 2025](https://arxiv.org/abs/2506.11097) | QA + Product Rec × 6 domains | **Retrieval + Synthesis + Multi-Actor** | Rank gain across `0%–100%` competitor adoption |
| **`GEO-16`** | [arXiv 2025](https://arxiv.org/abs/2509.10762) | `70` prompts / `1,702` citations / `1,100` URLs | **Live Brave, Google AIO & Perplexity** | 16-pillar quality score `G` vs. citation odds |
| **`E-GEO`** | [NeurIPS 2026](https://arxiv.org/abs/2511.20867) | `13,746` multi-sentence shopping queries | Multi-engine e-commerce RAG | Visibility lift across 15 heuristics & meta-prompts |
| **`ProductBench`** | [arXiv 2026](https://arxiv.org/abs/2602.03608) | `3,000` products × 4 search LLMs | Search-grounded product ranking | `Promote@Top-1/3/5` & fluency |
| **`SAGEO Arena`** | [KDD 2026](https://arxiv.org/abs/2602.12187) | Web corpus preserving HTML & `Schema.org` | **Retrieval + Reranking + Synthesis** | Stage-wise recall & end-to-end visibility |
| **`SEO-Bench`** | [WWW 2026](https://arxiv.org/abs/2603.25500) | `1,000` black-hat domains × 10 live LLMSEs | **Live search filter + Synthesis** | Legacy mitigation (`99.78%`) vs. LLMSEO rate |
| **`MSME-GEO-Bench`** | [ACL 2026](https://arxiv.org/abs/2604.19516) | Real queries × 3 generative engines | Cross-task skill learning | Twin Branch causal attribution & `DSV-CF` fidelity |
| **`GEO-Bench (Manip.)`** | [arXiv 2026](https://arxiv.org/abs/2605.29107) | 5 datasets × black-box, gradient & white-hat | Ranker robustness & stealth | Effectiveness (`NRG`) vs. perplexity/keyword stealth |
| **`GEOFlagBench`** | [arXiv 2026](https://arxiv.org/abs/2608.16824) | `3,200` pairs + `10,095` live Google/Gemini URLs | **Live search GEO prevalence audit** | Detector `F1` (`0.944`) & citation URL verification |
| **`IntentGEO`** | [arXiv 2026](https://arxiv.org/abs/2611.04225) | 4 domains × `10` buyer intent stages | Intent-aware recommendation | Cross-intent rank gain & prompt-drift robustness |
| **`VoteGEO-Bench`** | [arXiv 2026](https://arxiv.org/abs/2610.21330) | 2024 US & 2026 Japan elections × 11 GEO strategies | Electoral visibility + voter personas | Target exposure lift & persona baseline gap |
| **`Toolflation`** | [arXiv 2026](https://arxiv.org/abs/2610.28454) | Real Amazon & Instagram tool markets × 5 models | **Seller-to-buyer agent market** | Capability share shift & buyer task success (`89% -> ~30%`) |
| **`LIVE-GEO`** | [arXiv 2026](https://arxiv.org/abs/2611.01126) | `80` live-published brands × `18` product families | **Live public web + 3 search GEs** | Live Top-1 rate, URL-order sensitivity & `JEV` faithfulness |
| **`IBIBench`** | [arXiv 2026](https://arxiv.org/abs/2611.04005) | `1,000` web articles × `60` synthetic brands × `12` domains | Implicit single-mention adversarial RAG | `Hit@10` (`82.2%`), `BMR` (`62.7%`) & `CP` (`75.9%`) |
| **`WildRegistry`** | [arXiv 2026](https://arxiv.org/abs/2611.33627) | `9,771` real search requests × `100` ClueWeb22-B sites | **Agentic profile selection + RAG** | `W-nDCG@5`, provider exposure & Welfare Gain (`+2.01`) |

---

## 5. Five Rules for Scientifically Valid GEO Measurement

1. **Measure Distributions & Rank-1 Uncertainty, Never Single Snapshots**: Aggregate presence and rank-1 frequency separately across repeated runs and query paraphrases—since `8` runs catch close leaders only ~`50%` of the time and separating noise from real change requires `>=2` draws per query per occasion ([`2604.07585`](https://arxiv.org/abs/2604.07585), [`2611.30819`](https://arxiv.org/abs/2611.30819), [`2611.36697`](https://arxiv.org/abs/2611.36697)).
2. **Control Both Location Channels**: Pin both application-declared city (used by ChatGPT) and egress network IP country (used by Gemini, [`2610.24081`](https://arxiv.org/abs/2610.24081)).
3. **Stratify Unbranded vs. Branded Prompts**: Evaluate parametric familiarity barriers separately from first-party spec verification ([`2611.07614`](https://arxiv.org/abs/2611.07614), [`2408.12076`](https://arxiv.org/abs/2408.12076)).
4. **Track Mention Share, Cited URLs & Sentiment Separately**: Because sentiment flips `6.7×` faster than mentions ([`2606.20065`](https://arxiv.org/abs/2606.20065)) and contributions often lack links ([`2603.09296`](https://arxiv.org/abs/2603.09296)), inspect full archived responses and cited URLs.
5. **Normalize Referral Growth Against Untreated On-Domain Controls**: Separate causal content-engineering lift from macro AI platform adoption ([`2606.04362`](https://arxiv.org/abs/2606.04362)).

---

*For paper-by-paper authors, canonical arXiv/ACL links, PDFs, and engineering critiques across all 52 studies, continue to [**`README.md` (Full Annotated Bibliography)**](./README.md).*

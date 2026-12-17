# GEO & AEO 学术论文全景整理与深度解读（2023–2026）

[![Validate Paper Catalog & Links](https://github.com/innflows/geo-aeo-papers/actions/workflows/validate.yml/badge.svg)](https://github.com/innflows/geo-aeo-papers/actions/workflows/validate.yml) [![Papers Indexed](https://img.shields.io/badge/已收录解析论文-64篇_(2023--2026)-0ea5e9.svg)](./papers/geo-aeo-papers-2023-2026.csv) [![License: CC0-1.0](https://img.shields.io/badge/License-CC0_1.0-lightgrey.svg)](./LICENSE)

<p align="center">
  <img src="./assets/research-taxonomy-banner.svg" alt="GEO 与 AEO 学术论文六大研究方向全景图 (2023–2026)" width="100%">
</p>

<p align="center">
  <a href="./README.md">English Edition</a> · <strong>简体中文（逐篇解读）</strong> · <a href="./SURVEY_CN.md"><strong>📚 65 篇论文体系化综述（必读）</strong></a> · <a href="./SURVEY.md">English Survey</a> · <a href="./papers/geo-aeo-papers-2023-2026.csv">CSV 文献总表 (64篇)</a> · <a href="./papers/references.bib">BibTeX</a> · <a href="https://github.com/innflows/awesome-geo-aeo">Awesome GEO &amp; AEO 主仓</a>
</p>

> 本仓库系统整理并深度拆解 **2023–2026 年全球关于生成式引擎优化（GEO）、答案引擎优化（AEO）与对话式搜索优化（C-SEO）的 65 篇代表性学术论文**（覆盖 **KDD 2024、ACM CCS 2025、NeurIPS 2025、ICLR 2026、WWW 2026、ACL 2026、ICML 2026、KDD 2026、NeurIPS 2026、MDPI Data 2026、MDPI BDCC 2026** 等顶会期刊论文及最新预印本），并配套撰写独立长篇 [**《GEO & AEO 学术研究综述（2023–2026）：从静态上下文改写到全链路检索博弈》**](./SURVEY_CN.md)。每篇均附 **官方原文地址、PDF 直链、核心定量数据与工程批判解读**，同时内置 **每周自动追踪 arXiv / OpenAlex 新论文雷达脚本与工作流**。

---

## 目录

1. [全景导读：读完 65 篇论文才能看清的 7 条反常识定论](#一全景导读读完-60-篇论文才能看清的-7-条反常识定论)
2. [按角色推荐阅读路线图](#二按角色推荐阅读路线图)
3. [方向一：基础范式、全链路基准与批判性综述（10 篇）](#方向一基础范式全链路基准与批判性综述10-篇)
4. [方向二：自动化、协同规则与多智能体（Multi-Agent）GEO 系统（9 篇）](#方向二自动化协同规则与多智能体multi-agentgeo-系统9-篇)
5. [方向三：文档结构工程、引用失败诊断与知识冲突（8 篇）](#方向三文档结构工程引用失败诊断与知识冲突8-篇)
6. [方向四：大规模生态实证——第三方媒体偏好、品牌马太效应、地域与归因（17 篇）](#方向四大规模生态实证第三方媒体偏好品牌马太效应地域与归因17-篇)
7. [方向五：电商导购、多意图匹配与生成式推荐排序（5 篇）](#方向五电商导购多意图匹配与生成式推荐排序5-篇)
8. [方向六：黑帽抗性、对抗攻击、GEO 痕迹检测与治理风险（16 篇）](#方向六黑帽抗性对抗攻击geo-痕迹检测与治理风险16-篇)
9. [配套开源实证基准报告（`Innflows Research`）](#九配套开源实证基准报告innflows-research)
10. [贡献指南与学术引用](#十自动化新论文追踪雷达贡献指南与引用)

---

## 一、全景导读：读完 65 篇论文才能看清的 7 条反常识定论

市面上大量营销号只反复引用 2023 年普林斯顿初代论文那句“GEO 最高提升 `40%` 可见度”，却忽略了 2025–2026 年顶会研究揭示的关键前提与反转结论：

1. **「`+40%` 神话」的前提是网页已经进了候选池，盲目改写正文反而会跌出检索轮**：
   - 初代论文（[KDD 2024](#11-geo-generative-engine-optimization)）是在 **固定预先检索好的 Top-5 文本块** 内测出的 `+40%`。而当 **C-SEO Bench**（[NeurIPS 2025](#12-c-seo-bench-does-conversational-seo-work)）、**SAGEO Arena**（[KDD 2026](#13-sageo-arena-a-realistic-environment-for-evaluating-search-augmented-generative-engine-optimization)）与 **45 篇文献批判综述**（[`2607.14035`](#14-optimizing-visibility-in-generative-engines-a-critical-survey-of-generative-engine-optimization-20232026)）把「搜索召回 + 重排 + 生成」全链路打通测试后发现：只顾迎合生成端文风的改写经常**破坏第一阶段检索相关性，导致排名反降**；当同行同时改写时更会陷入零和博弈。只有保留 **传统检索相关性 + `Schema.org` 结构化标记** 才能稳住端到端可见度。
2. **「内容被模型吸收」不等于「给你挂引用链接」（Contribution ≠ Citation）**：
   - **NeurIPS 2026** 录用的 [《诊断与修复 GEO 引用失败》](#31-diagnosing-and-repairing-citation-failures-in-generative-engine-optimization-agentgeo) 一针见血地指出：大模型经常白嫖网页事实却不挂该网页链接。与其用通用提示词把整篇文章改掉 `25%`（这往往会伤害长尾词表现），先诊断具体卡在哪一环、**精准手术式微调 `5%` 的关键归属与支撑句**，就能带来 **`+15%–40%`** 的真实引用率提升。
3. **不改一句话的语义，光靠「HTML 结构工程」就能提升 `17.3%` 引用率**：
   - 东京大学团队的 **GEO-SFE**（[`2603.29979`](#32-structural-feature-engineering-for-generative-engine-optimization-geo-sfe)）与 **ACL 2026 主会论文 FeatGEO**（[`2026.acl-long.929`](#23-think-before-writing-feature-level-multi-objective-optimization-for-generative-citation-visibility)）证明：宏观标题层级、中观信息分块（表格/列表）与微观重点标记独立决定引用概率；对 Brave、Google AIO、Perplexity 线上 `1,702` 次真实引用的 **GEO-16 审计**（[`2509.10762`](#33-ai-answer-engine-citation-behavior-an-empirical-analysis-of-the-geo-16-framework)）同样证实：**元数据新鲜度、语义化 HTML 与结构化数据** 是最强的线上引用预测因子。
4. **「强者恒强」的参数化品牌壁垒，单靠改自家官网文案破不了局**：
   - 对 `1,176` 个商业品牌的审计（[`2611.07614`](#43-the-popular-get-more-popular-auditing-brand-bias-in-generative-search)）证实头部品牌凭预训练参数记忆获得 **`1.4–2.8 倍`** 引用偏置；`10 万+` 次真实回答统计（[`2606.20065`](#42-generative-engine-optimization-at-scale-measuring-brand-visibility-across-ai-search-engines)）揭示出残酷的三级阶梯——**知名大牌首轮出现率 `73%`、中腰部 `44%`、新锐小品牌仅 `11%`**，且 **「Best-of 选型横评榜」以 `~21%` 占比高居所有被引用页面体裁第一名**。叠加多伦多大学发现的 **AI 搜索压倒性偏爱第三方权威媒体（Earned Media）**（[`2509.08919`](#41-generative-engine-optimization-how-to-dominate-ai-search)），成长型品牌必须同步建设 G2/Capterra/GitHub/行业横评共现。
5. **「搜一次截图报喜」在统计学上完全无效，且地域通道与平台大盘水涨船高极易误导归因**：
   - AI 回答具有概率波动性（[`2604.07585`](#15-dont-measure-once-measuring-visibility-in-ai-search-geo)），**品牌正负面情绪翻转频率是提及率波动的 `6.7 倍`**（[`2606.20065`](#42-generative-engine-optimization-at-scale-measuring-brand-visibility-across-ai-search-engines)）；
   - 多伦多大学 `31,200` 次回答实验（[`2610.24081`](#44-location-location-generation-where-you-ask-matters-for-generative-engine-optimization)）发现：**ChatGPT 按应用层声明的城市定位（无视代理 IP），而 Gemini 无视声明位置、严格按网络出口 IP 所在国切换信源**；
   - Glasp 服务端日志自然实验（[`2606.04362`](#45-disentangling-answer-engine-optimization-from-platform-growth-a-log-based-natural-experiment-on-chatgpt-referral-traffic)）测出：改造页 ChatGPT 引流暴涨 `5.7 倍` 中，**同域名未改造对照组自己就涨了 `3.5 倍`（平台用户增长红利）**，剥离水分后的真实净增效为 **`1.82 倍`**（深度会话 **`2.27 倍`**）。
6. **无锚点的 AI 自动改写会出现「广告词漂移」，在细分购买意图下反不如人工原稿**：
   - **IntentGEO**（[`2611.04225`](#53-intentgeo-intent-aware-generative-engine-optimization-for-recommendation)）与 **E-GEO**（[NeurIPS 2026](#51-e-geo-a-testbed-for-generative-engine-optimization-in-e-commerce)）证明：放任大模型自动优化商品描述会滑向空洞促销套话，必须锁死核心事实与适用约束（`AMO` 锚定元优化可提升 **`+35%`** 意图跨度收益）。
7. **传统黑帽 SEO `99.78%` 在检索层即被拦截，当前最大灰产风险已转向规模化付费 UGC 软文网**：
   - **WWW 2026** 录用的 `SEO-Bench`（[`2603.25500`](#61-unveiling-the-resilience-of-llm-enhanced-search-engines-against-black-hat-seo-manipulation)）证实传统黑帽站几乎全军覆没；**GEO-Flag**（[`2608.16824`](#66-geo-flag-detecting-and-measuring-geo-optimized-web-content)）测出 2026 年更新的 Google/Gemini 召回网页中已有 **`16.36%`** 带有 GEO 优化痕迹（检测器 `F1 = 0.944`）；而 **GEOHunter**（[`2611.26564`](#67-geohunter-mapping-a-generative-engine-optimization-network-in-the-wild)）揭露了 `1,985` 个账号组成的 `46.6 万` 篇付费 UGC 种草榜单网络，占据中美 9 大引擎 `4.5%–20%` 的引用页——这也预示平台风控必将从“看单篇内容”升级为“看账号与实名域名权威度”。

---

## 二、按角色推荐阅读路线图

- **快速建立体系认知（必读 5 篇）**：[`2311.09735` (KDD '24 开山之作)](#11-geo-generative-engine-optimization) → [`2506.11097` (NeurIPS '25 C-SEO 零和博弈)](#12-c-seo-bench-does-conversational-seo-work) → [`2509.08919` (多伦多大学第三方媒体偏好)](#41-generative-engine-optimization-how-to-dominate-ai-search) → [`2603.09296` (NeurIPS '26 引用失败手术修复)](#31-diagnosing-and-repairing-citation-failures-in-generative-engine-optimization-agentgeo) → [`2607.14035` (45 篇论文批判综述)](#14-optimizing-visibility-in-generative-engines-a-critical-survey-of-generative-engine-optimization-20232026)。
- **技术 SEO 与官网前端/后端研发**：[`2602.12187` (KDD '26 Schema 保召回)](#13-sageo-arena-a-realistic-environment-for-evaluating-search-augmented-generative-engine-optimization) → [`2603.29979` (GEO-SFE 三层 HTML 结构)](#32-structural-feature-engineering-for-generative-engine-optimization-geo-sfe) → [`2509.10762` (GEO-16 线上审计指标)](#33-ai-answer-engine-citation-behavior-an-empirical-analysis-of-the-geo-16-framework) → [`2408.12076` (ConflictBank 新旧价格冲突)](#35-conflictbank-evaluating-the-influence-of-knowledge-conflicts-in-llms)。
- **品牌市场、PR 与跨境电商增长**：[`2606.20065` (10万次回答三级品牌阶梯)](#42-generative-engine-optimization-at-scale-measuring-brand-visibility-across-ai-search-engines) → [`2611.07614` (头部品牌记忆偏置)](#43-the-popular-get-more-popular-auditing-brand-bias-in-generative-search) → [`2511.20867` (NeurIPS '26 电商 E-GEO)](#51-e-geo-a-testbed-for-generative-engine-optimization-in-e-commerce) → [`2606.04362` (ChatGPT 真实引流归因实验)](#45-disentangling-answer-engine-optimization-from-platform-growth-a-log-based-natural-experiment-on-chatgpt-referral-traffic)。
- **算法工程、Agent 研发与风控安全**：[`2510.11438` (ICLR '26 AutoGEO)](#21-what-generative-search-engines-like-and-how-to-optimize-web-content-cooperatively-autogeo) → [`2604.19516` (ACL '26 MAGEO)](#22-from-experience-to-skill-multi-agent-geo-via-reusable-strategy-learning-mageo) → [`2603.25500` (WWW '26 黑帽抗性)](#61-unveiling-the-resilience-of-llm-enhanced-search-engines-against-black-hat-seo-manipulation) → [`2611.26564` (GEOHunter 野生水军网络测绘)](#67-geohunter-mapping-a-generative-engine-optimization-network-in-the-wild)。

---

## 方向一：基础范式、全链路基准与批判性综述（10 篇）

### 1.1 GEO: Generative Engine Optimization
- **发表会议与时间**：**ACM KDD 2024**（2023-11 预印本 / 2024-08 正式发表）
- **作者与机构**：Pranjal Aggarwal, Vishvak Murahari, Tanmay Rajpurohit, Ashwin Kalyan, Karthik Narasimhan, Ameet Deshpande *(普林斯顿大学、佐治亚理工、Allen AI、IIT Delhi)*
- **原文地址**：[arXiv:2311.09735](https://arxiv.org/abs/2311.09735) · [PDF 直链](https://arxiv.org/pdf/2311.09735) · [ACM 官方库](https://dl.acm.org/doi/10.1145/3637528.3671900)
- **深度分析**：
  - **研究设计**：正式提出“生成式引擎优化（GEO）”概念，构建包含 `10,000` 条查询的 `GEO-bench` 基准，并提出“位置加权词数占比（Position-Adjusted Word Count）”与“主观印象分”两项核心可见度指标。
  - **定量发现**：在正文补充 **定量统计数据（Statistics Addition）**、**权威来源引用（Cite Sources）** 与 **专家引语（Quotation Addition）** 可将相对可见度提升最高达 **`40%`**（对原本排在第 4–5 位的弱势网页提振最显著）；而传统 SEO 式的 **关键词堆砌（Keyword Stuffing）表现比不改还差**。
  - **实战局限提醒**：该实验跳过了“搜索引擎抓不抓得到、排不排得进前五”的检索环节（直接喂给模型固定的 5 篇候选文档），因此它证明的是 **「进入上下文后的采信偏好」**，绝不能据此忽视基础技术 SEO 与检索排名。

### 1.2 C-SEO Bench: Does Conversational SEO Work?
- **发表会议与时间**：**NeurIPS 2025（Datasets & Benchmarks 赛道）**（2025-06）
- **作者与机构**：Haritz Puerto, Martin Gubri, Tommaso Green, Seong Joon Oh, Sangdoo Yun *(图宾根 AI 中心、Parameter Lab、NAVER AI Lab)*
- **原文地址**：[arXiv:2506.11097](https://arxiv.org/abs/2506.11097) · [PDF 直链](https://arxiv.org/pdf/2506.11097) · [开源代码与数据](https://github.com/parameterlab/c-seo-bench)
- **深度分析**：
  - **研究设计**：首次引入 **多方博弈采纳率（Multi-Actor Adoption Rate）** 评估协议——模拟同一个搜索词下不仅你一家改文案，而是 `20%`、`50%`、`100%` 的竞争对手同时采用最新 C-SEO 改写策略，并把上游检索排序纳入测试。
  - **定量发现**：绝大多数单纯改写文风的 C-SEO 方法在端到端测试中 **不仅无效，反而经常拉低文档在检索阶段的排名**；真正提升文档在上下文排位（Ranking）的传统检索增强手段依然最有效；且随着同行采纳比例上升，改写红利迅速衰减为零和拥挤博弈。
  - **工程启示**：切忌为了“迎合 AI 语气”用大模型把高信息密度的技术原稿洗成水词——一旦丢失检索器依赖的核心实体与专业词匹配，连候选池都进不去。

### 1.3 SAGEO Arena: A Realistic Environment for Evaluating Search-Augmented Generative Engine Optimization
- **发表会议与时间**：**ACM KDD 2026**（2026-02）
- **作者**：Sunghwan Kim, Wooseok Jeong, Serin Kim, Sangam Lee, Dongha Lee
- **原文地址**：[arXiv:2602.12187](https://arxiv.org/abs/2602.12187) · [PDF 直链](https://arxiv.org/pdf/2602.12187)
- **深度分析**：
  - **研究设计**：针对以往基准剥离网页 HTML 结构的缺陷，搭建了保留真实网页 DOM 结构与 **`Schema.org` 结构化标记** 的全链路评测环境（覆盖大规模语料检索 → 重排 → 生成完整三级管线）。
  - **核心发现**：只针对生成阶段设计的改写方法在真实检索与重排环节表现大幅退化；而 **完整的网页结构化标记（Schema Markup 与语义标签）能有效对冲检索损耗**，证明必须分阶段协同优化 SEO（检索重排）与 GEO（生成采信）。

### 1.4 Optimizing Visibility in Generative Engines: A Critical Survey of Generative Engine Optimization (2023–2026)
- **发表类型与时间**：**arXiv 综述论文**（2026-07，涵盖 45 项研究）
- **作者**：Olivier Martinez
- **原文地址**：[arXiv:2607.14035](https://arxiv.org/abs/2607.14035) · [PDF 直链](https://arxiv.org/pdf/2607.14035)
- **深度分析**：
  - **核心贡献**：对 2023 年 11 月至 2026 年 7 月间发表的 **45 篇 GEO 论文** 进行方法论级别的严格审视，构建了包含 9 个随机观测阶段的正式数学管线模型，并提出区分「可发现性 → 引用率 → 事实吸收 → 商业转化」的四维可见度向量。
  - **犀利结论**：明确指出目前学术界唯一跨平台高度可复现的两个硬杠杆仍是 **主题相关性（Topical Relevance）** 与 **上下文排位（Context Position）**，通用改写技巧跨引擎迁移性差，任何严谨的 GEO 评估都必须包含多轮重复采样、同义改写与未干预对照组。

### 1.5 Don't Measure Once: Measuring Visibility in AI Search (GEO)
- **发表类型与时间**：**arXiv 预印本**（2026-04）
- **作者**：Julius Schulte, Malte Bleeker, Philipp Kaufmann
- **原文地址**：[arXiv:2604.07585](https://arxiv.org/abs/2604.07585) · [PDF 直链](https://arxiv.org/pdf/2604.07585)
- **深度分析**：
  - **核心结论**：通过跨时间窗、跨提问变体与多轮重复实验证明，生成式回答具有显著随机采样方差——单次手动提问截图完全不能代表品牌真实可见度，必须以 **多轮分布（Distributional Visibility）** 持续追踪提及率区间。

### 1.6 Ask Again: Answer-List Instability in Generative Engines
- **发表类型与时间**：**arXiv 预印本**（2026-11）
- **作者与机构**：Björn Busch-Geertsema, David Antony Selby, Sebastian Vollmer *(德国凯泽斯劳滕-朗道工业大学 RPTU / DFKI)*
- **原文地址**：[arXiv:2611.30819](https://arxiv.org/abs/2611.30819) · [PDF 直链](https://arxiv.org/pdf/2611.30819)
- **深度分析**：
  - **大规模稳定性实测**：在美德两地横跨 **ChatGPT、Gemini 与 Perplexity** 采集 **`60,000` 次真实响应**（`200` 条来自 `GEO-Bench` 与 `WildChat` 的提示词 × 每组 `50` 次重复），采用 Jaccard、Rank-Biased Overlap（RBO）与首位一致率量化回答列表的运行波动。
  - **关键量化结论**：同一提示词连续提问时，**首位推荐实体（Rank-1）有 `32%` 的概率发生翻转**（`74%` 的测试单元至少翻转一次，即便返回完全相同的候选集合，也有七成出现过不同“第一名”）。更重要的是，针对前人建议的 **`8` 轮采样预算**（[`2604.07585`](#15-dont-measure-once-measuring-visibility-in-ai-search-geo)），仅在绝对领先（差值 `>=40pp`）时接近 `100%` 检出，面对胶着竞争者（差值 `<=10pp`）时 **仅约 `50%` 能选出真正领先者**（即使测满 `25` 轮也仅升至 `60%–65%`）；跨引擎 RBO 差异均值达 `0.18`（开放式提问达 `0.230`，为确定性提问 `0.095` 的两倍以上）。
  - **工程启示**：监测系统必须把 **“出现率”** 与 **“首位占领率（Rank-1）”** 拆开并附带置信区间，在竞品胶着品类下单靠 7–8 次探测极易误判胜负。

### 1.7 Measuring AI Search Visibility for AEO and GEO: What Citation Metrics Measure
- **发表类型与时间**：**arXiv 预印本**（2026-11 最新）
- **作者与机构**：Soroush Mehri, Mehrdad Mehrbod, Mojtaba Ebadi, Maziar Gomrokchi *(Elementera)*
- **原文地址**：[arXiv:2611.36697](https://arxiv.org/abs/2611.36697) · [PDF 直链](https://arxiv.org/pdf/2611.36697)
- **深度分析**：
  - **五层平均统计模型**：针对 **ChatGPT、Google AI Overviews 与 Perplexity** 的引用指标提出严格的计量可识别性框架，拆解隐藏在单一“可见度得分”背后的五层随机平均（单次抽样、观测时间点、用户提问、采集通道与外部不可见的模型内部子查询扇出）。
  - **硬核数学结论**：严格证明要把“随机抽样噪声”与“真实可见度变化”拆开，**每个观测时间点对同一查询至少需要独立抽样 `2` 次（`>=2 draws per occasion`）**；如果只在问题维度做自助法重采样（Resampling Queries Only），会漏掉跨时间点方差——导致**题库加得越多，置信区间覆盖真实值的概率反而越低**！同时指出前端展示的引用列表受答案生成后二次筛选影响，并非底层检索源的无偏副本。
  - **工程启示**：从数理统计上证明“单期多题单次提问”替代不了“同期同题重复抽样（Ask Again 稳定性快照）”。

### 1.8 Do GEO Gains Survive the Live Web? 真实公网环境 GEO 评测基准（`LIVE-GEO`）
- **发表类型与时间**：**arXiv 预印本**（2026-10）
- **作者与机构**：Runze Kong, Haibo Jin, Xucheng Yu, Xiaoqi Wang, Huimin Zeng, Haohan Wang *(伊利诺伊大学香槟分校 UIUC)*
- **原文地址**：[arXiv:2611.01126](https://arxiv.org/abs/2611.01126) · [PDF 直链](https://arxiv.org/pdf/2611.01126)
- **深度分析**：
  - **真实公网评测设计**：打破以往离线固定文本评测局限，构建 **`LIVE-GEO`** 基准——把涵盖 `18` 个品类的 **`80` 个虚构品牌** 经 `CORE`、`C-SEO`、`E-GEO`、`AgenticGEO` 与 `Statistics Addition` 5 种策略改写后的商品页真实发布到公网上，在 **ChatGPT、Gemini、Grok** 3 大联网引擎与 5 个直输文本评测器上实测。
  - **核心定量发现**：价格锁死 `±0.2%` 时，`CORE` 在 3 大联网引擎上取得最高 Top-1 率（**`66.3%–76.3%`**），但不同引擎选中同一首位商品的比例仅 **`48.8%–66.3%`**；ChatGPT 存在显著候选 URL 顺位偏差（正反序下 `CORE` Top-1 分别为 **`73.8%`** 与 **`93.8%`**，随机序为 `82.5%`）。同时，数值忠实度校验器 `JEV`（基准一致率 `90.7%`，人工 `50/50` 一致）在 400 篇改写稿中检出 **`86` 篇数值失真——包括全部 `80/80` 篇 `Statistics Addition` 改写稿**。
  - **工程启示**：首次在真实公网上验证了 GEO 策略的跨引擎分歧与位置敏感性，并警示“无源自动加统计数字”极易引入数值幻觉，生产改写必须绑定一手事实库校验。

### 1.9 The Scientific Genealogy of GEO：GEO 学术文献的引用谱系与学科溯源
- **发表类型与时间**：**Zenodo 工作论文**（2026-12）
- **作者**：Lucky Surya Haryadi
- **原文地址**：[DOI:10.5281/zenodo.24918134](https://doi.org/10.5281/zenodo.24918134)
- **深度分析**：
  - **文献计量统计**：基于 OpenAlex 全量快照（`516` 条 GEO 记录去重合并为 `415` 篇核心文献，`1,376` 条非自引关系），首次绘制 GEO 领域的科学引用谱系。
  - **关键发现**：全网 GEO 文献中 **`64.3%` 为非同行评议灰色文献**；学术引用中 **计算机科学占 `78.2%`**（95% 区间 `71.5%–84.2%`），而 2022 年及以前的传统 SEO/对抗 IR 文献仅占 **`5.5%`**，证实学术界 GEO 本质上源自检索增强（RAG）与大模型研究而非传统 SEO。

---

### 1.10 Form Bias in IR and RAG：检索与 RAG 中的“形式偏好”综述
- **发表类型与时间**：**AAAI 2027 FrontierIR 研讨会** · arXiv 预印本（2026-12）
- **作者**：Peichun Hua（香港中文大学（深圳））
- **原文地址**：[arXiv:2612.24877](https://arxiv.org/abs/2612.24877) · [PDF 直链](https://arxiv.org/pdf/2612.24877) · [持续维护论文清单](https://github.com/sarendis56/Awesome-Form-Bias-IR-RAG)
- **深度分析**：
  - **综述框架**：把“检索器按文档写法和呈现方式打分”定义为 **形式偏好（form bias）**，按被操纵信号（来源、长度、位置、流畅度/风格、格式）、作出反应的环节（检索、重排、生成、评审）和判定偏差所用的指标三条轴整理文献。
  - **关键发现**（综述所引研究）：神经检索器在 `16` 个数据集中几乎全部把 LLM 改写稿排在人写原文之前，且越强的检索器差距越大；`10` 种语言下多数嵌入模型偏好文档开头的证据；冗长描述让 LLM 选中概率每个标准差最多提高 **`38%`**；篡改事实的改写最容易被检索到，却让答案准确率平均下降 **`10` 个点以上**。训练数据（正负样本、证据位置）是证据最一致的成因。
  - **工程解读**：本文是二手综述，没有新实验。对 GEO 的提示：列表、结构化、加统计数据这类格式改动，已证实会影响生成器和评审模型，但在双塔检索器里还没被检验过，改动必须先过第一阶段召回。线上引擎审计同时混有抓取、语料和排序因素，无法单独证明检索器偏差。

---

## 方向二：自动化、协同规则与多智能体（Multi-Agent）GEO 系统（9 篇）

### 2.1 What Generative Search Engines Like and How to Optimize Web Content Cooperatively (`AutoGEO`)
- **发表会议与时间**：**ICLR 2026**（2025-10）
- **作者与机构**：Yujiang Wu, Shanshan Zhong, Yubin Kim, Chenyan Xiong *(卡内基梅隆大学 CMU)*
- **原文地址**：[arXiv:2510.11438](https://arxiv.org/abs/2510.11438) · [PDF 直链](https://arxiv.org/pdf/2510.11438) · [OpenReview](https://openreview.net/forum?id=K8EinVWtUB) · [开源代码 (`cxcscmu/AutoGEO`)](https://github.com/cxcscmu/AutoGEO)
- **深度分析**：
  - **核心机制**：不再靠人工拍脑袋猜规则，而是让前沿大模型对比高低曝光文档、自动归纳目标生成引擎的 **显式偏好规则集（Preference Rules）**，既可直接驱动提示词版 `AutoGEO_API`，也可作为基于规则的奖励信号训练低成本小模型 `AutoGEO_Mini`。
  - **工程价值**：提出 **“合作式优化（Cooperative GEO）”** 理念——通过补齐逻辑完备度、结构清晰度与客观证据来贴合引擎质量标准，在显著提升引用牵引力的同时不损害搜索回答的真实有用性。

### 2.2 From Experience to Skill: Multi-Agent GEO via Reusable Strategy Learning (`MAGEO`)
- **发表会议与时间**：**ACL 2026 (Findings)**（2026-04）
- **作者**：Beining Wu, Fuyou Mao, Jiong Lin, Cheng Yang, Jiaxuan Lu 等
- **原文地址**：[arXiv:2604.19516](https://arxiv.org/abs/2604.19516) · [PDF 直链](https://arxiv.org/pdf/2604.19516) · [开源代码 (`Wu-beining/MAGEO`)](https://github.com/Wu-beining/MAGEO)
- **深度分析**：
  - **核心机制**：将单篇孤立改写升级为 **可跨任务复用的策略技能库学习（Skill Distillation）**，由规划、编辑、保真校验多智能体协同执行，并配套发布多场景多引擎基准 `MSME-GEO-Bench`、双分支因果归因协议及兼顾“语义可见度 + 引用保真度”的 `DSV-CF` 指标。
  - **工程价值**：证明不同引擎（如偏重学术严谨 vs. 偏重对比摘要）需要沉淀专属的编辑技能模板，且必须用保真指标锁死产品参数不被改错。

### 2.3 Think Before Writing: Feature-Level Multi-Objective Optimization for Generative Citation Visibility (`FeatGEO`)
- **发表会议与时间**：**ACL 2026 主会（Long Paper）**（2026-07）
- **作者**：Zikang Liu, Peilan Xu
- **原文地址**：[ACL Anthology (`2026.acl-long.929`)](https://aclanthology.org/2026.acl-long.929/) · [PDF 直链](https://aclanthology.org/2026.acl-long.929.pdf)
- **深度分析**：
  - **核心机制**：提出“先做特征规划，再动笔生成”——先把网页抽象为可解释的结构、信息密度与语言学特征空间，在特征空间完成多目标寻优（兼顾引用率与可读质量）后再映射回自然语言。
  - **关键结论**：实验证实 **决定 AI 是否引用的主因是文档级整体结构与要素完备度，而非局部近义词替换**，且学到的高优特征配置能跨不同参数规模的模型稳定生效。

### 2.4 AgenticGEO: A Self-Evolving Agentic System for Generative Engine Optimization
- **发表类型与时间**：**arXiv 预印本**（2026-03）
- **作者**：Jiaqi Yuan, Jialu Wang, Zihan Wang, Qingyun Sun, Ruijie Wang, Jianxin Li
- **原文地址**：[arXiv:2603.20213](https://arxiv.org/abs/2603.20213) · [PDF 直链](https://arxiv.org/pdf/2603.20213) · [开源代码 (`AIcling/agentic_geo`)](https://github.com/AIcling/agentic_geo)
- **深度分析**：采用 `MAP-Elites` 质量多样性进化算法维护组合策略库，并引入轻量级 **协同进化判别器（Co-Evolving Critic）** 在本地拟合黑盒引擎反馈，减少高频线上探测成本，在 3 个数据集上超越 14 种基线方法。

### 2.5 IF-GEO: Conflict-Aware Instruction Fusion for Multi-Query GEO
- **发表类型与时间**：**arXiv 预印本**（2026-01，投稿 ACL 2026）
- **作者**：Heyang Zhou, JiaJia Chen, Xiaolu Chen, Jie Bao, Zhen Chen, Yong Liao
- **原文地址**：[arXiv:2601.13938](https://arxiv.org/abs/2601.13938) · [PDF 直链](https://arxiv.org/pdf/2601.13938)
- **深度分析**：直击官网落地的核心痛点——**同一个核心页面（如产品页或定价页）同时面对几十种不同视角的买家提问，如何在有限篇幅内避免顾此失彼？** 论文通过“先发散挖掘潜在查询偏好、再冲突消解融合全局修订蓝图”，显著提升了单页在多查询集合下的整体稳定性。

### 2.6 Role-Augmented Intent-Driven Generative Search Engine Optimization (`RAID`)
- **发表类型与时间**：**arXiv 预印本**（2025-08）
- **作者**：Xiaolu Chen, Jie Bao, Haojie Wu, Zhen Chen, Liwei Pan, Yong Liao
- **原文地址**：[arXiv:2508.11158](https://arxiv.org/abs/2508.11158) · [PDF 直链](https://arxiv.org/pdf/2508.11158)
- **深度分析**：解决“发布网页时并不知道未来用户会怎么问”的盲区，通过 `4W` 多角色读者画像推演潜在信息诉求，在 `500` 条未见过的测试查询变体上实现 **`58.0%`** 的正向有效优化率，全面优于 9 种预设静态策略。

### 2.7 Beyond the Vacuum: Combinatorial Strategy Selection for Competitor-Aware GEO
- **发表类型与时间**：**arXiv 预印本**（2026-08）
- **作者**：Vaibhav Sourirajan, Yao Zhang, Himanshu Kumar, Sahil Wadhwa, Mann Patel, Amirfarrokh Iranitalab
- **原文地址**：[arXiv:2608.27631](https://arxiv.org/abs/2608.27631) · [PDF 直链](https://arxiv.org/pdf/2608.27631)
- **深度分析**：利用组合结构贝叶斯优化（`BOCS`）建模竞品动态博弈，证明最优的内容策略组合会随赛道对手的优化水平动态转移——再次说明持续跟踪竞品被引用页面结构的必要性。

### 2.8 Welfare-Enhancing Mechanism Design for Agent Ecosystems (`WildRegistry` / `DEC`)
- **发表类型与时间**：**arXiv 预印本**（2026-11）
- **作者与机构**：Zitian Guo, Chen Xu, Beibei Li, Chenyan Xiong *(卡内基梅隆大学 CMU)*
- **原文地址**：[arXiv:2611.33627](https://arxiv.org/abs/2611.33627) · [PDF 直链](https://arxiv.org/pdf/2611.33627) · [开源代码 (`ztguo715/WildRegistry_DEC`)](https://github.com/ztguo715/WildRegistry_DEC)
- **深度分析**：
  - **研究前沿**：将 GEO 从“单网站改写已召回文档”推进至 **Agentic Web 多智能体生态**——用户 Agent 先依据各内容 Agent 提交的站点画像（Profile）决定查询谁，再读取文档。团队基于 **`9,771` 条 `DeepResearchGym` 真实搜索流请求**（`3,726` 会话）与 **`100` 个 `ClueWeb22-B` 站点（`1,843 万` 篇文档）** 构建 **`WildRegistry`** 动态博弈基准。
  - **关键发现与机制**：实验表明，多方内容 Agent 自发迭代改写 Profile 虽能拉高自身选入曝光（`16.27 -> 22.07`），却会导致用户侧站点选择质量下滑（`W-nDCG@5` 从 `52.61` 降至 `51.01`），陷入有害均衡；平台侧引入 **交付证据信用机制 `DEC`（Delivery-Evidence Credit）** 后，利用历史文档实际交付引用记录动态重分配机会，在保住多数曝光增益的同时实现 **`+2.01` 社会总福利净提升**。
  - **工程价值**：提前揭示了 Agent 搜索时代的下一轮竞争焦点——**站点/MCP Profile 注册描述的真实交付核验**，纯靠自吹自擂的 Profile 改写将被平台信誉机制反制。

### 2.9 Where the Value Lies in a Multi-Agent Pipeline for GEO：多智能体 GEO 管线真实价值拆解（`GEO-Loop`）
- **发表类型与时间**：**Zenodo 预印本**（2026-11）
- **作者**：Lintong Han, Mengran Wang
- **原文地址**：[DOI:10.5281/zenodo.24352477](https://doi.org/10.5281/zenodo.24352477) · [PDF 直链](https://zenodo.org/records/24352478/files/Han_Wang_2026_GEO_multi_agent_pipeline.pdf)
- **深度分析**：
  - **生产级实测**：搭建含 `23` 个 Agent 角色、确定性状态机与自动发布门禁的 **`GEO-Loop`** 管线，在中英双语 `5` 款产品 `20` 个主题（面向 **豆包** 与 **Gemini**）及为期 `19` 天的线上实地投放（10 个渠道产出 `164` 篇内容，总成本约 `$7`，`43%` 核验已发布）中定位多智能体管线的真实价值。
  - **关键发现**：熟知门禁规则的单提示词初稿虽能通过 `17/20`，但靠的是 **删掉带来源和日期的事实**（让其自我修改时通过率暴跌至 `7/20`，且大多靠编造数字过关）；而多智能体管线通过定向修复闭环把初稿通过率从 `8/20` 拉升至 **`17/20` 且完整保留溯源证据**（多平台适配经一轮修复达 `19/20`）。
  - **工程启示**：精准印证生产级内容管线的核心护城河不在“单次生成初稿”，而在 **确定性状态控制 + 证据不丢失的定向修复闭环**。

---

## 方向三：文档结构工程、引用失败诊断与知识冲突（8 篇）

### 3.1 Diagnosing and Repairing Citation Failures in Generative Engine Optimization (`AgentGEO`)
- **发表会议与时间**：**NeurIPS 2026**（2026-03）
- **作者与机构**：Zhihua Tian, Yuhan Chen, Yao Tang, Jian Liu, Ruoxi Jia *(弗吉尼亚理工大学 Virginia Tech)*
- **原文地址**：[arXiv:2603.09296](https://arxiv.org/abs/2603.09296) · [PDF 直链](https://arxiv.org/pdf/2603.09296)
- **深度分析**：
  - **核心洞察**：以往研究混淆了“内容贡献度（模型抄了你的话）”与 **“显式引用（模型给你挂了外链）”**——只有后者才能带来品牌归因与回访流量！作者首次建立覆盖全管线的 **引用失败模式分类学（Citation Failure Taxonomy）**。
  - **惊艳数据**：针对具体失败病灶调用工具修复，**仅改动原文 `5%` 的篇幅**，即在不同引擎与引用机制上取得 **`15%–40%` 的相对引用率提升**（对比基线方法平均大改 `25%` 篇幅且误伤长尾查询）。
  - **实战启示**：改老文章时不要整篇重写！精准补齐缺失的锚点数据句、明确主语归属与结论摘要块，改动最小、收益最高。

### 3.2 Structural Feature Engineering for Generative Engine Optimization (`GEO-SFE`)
- **发表类型与时间**：**arXiv 预印本**（2026-03）
- **作者与机构**：Junwei Yu, Mufeng Yang, Yepeng Ding, Hiroyuki Sato *(东京大学、筑波大学、广岛大学)*
- **原文地址**：[arXiv:2603.29979](https://arxiv.org/abs/2603.29979) · [PDF 直链](https://arxiv.org/pdf/2603.29979)
- **深度分析**：
  - **实验设计**：完全锁死正文事实语义不变，仅从 **宏观结构（文档章节架构）**、**中观结构（段落切片、列表、对比表）** 与 **微观结构（重点高亮与锚点）** 三个层级重构页面，在 **6 款主流生成式引擎** 上实测。
  - **定量结论**：平均 **引用率提升 `+17.3%`**、主观质量评分提升 **`+18.5%`**。直接证实前端 DOM 切片与排版结构本身就是核心 GEO 排序因子。

### 3.3 AI Answer Engine Citation Behavior: An Empirical Analysis of the GEO-16 Framework
- **发表类型与时间**：**arXiv 预印本**（2025-09）
- **作者**：Arlen Kumar, Leanid Palkhouski
- **原文地址**：[arXiv:2509.10762](https://arxiv.org/abs/2509.10762) · [PDF 直链](https://arxiv.org/pdf/2509.10762)
- **深度分析**：
  - **线上真实采样**：基于 `70` 个 B2B SaaS 选型意图提示词，抓取 **Brave Summary、Google AI Overviews 与 Perplexity** 共 **`1,702` 次真实引用**，对涉及的 **`1,100` 个独立 URL** 进行 16 项页面工程信号审计。
  - **定量结论**：**元数据与时效性（Metadata & Freshness）**、**语义化 HTML** 与 **结构化数据（Structured Data）** 与被引用概率相关性最强；综合得分达到 `G >= 0.70`（满足至少 12 个维度）的页面在聚类逻辑回归中展现出显著更高的引用率。

### 3.4 When Content is Goliath and Algorithm is David: Style & Semantic Effects of Generative Search
- **发表类型与时间**：**arXiv 工作论文**（2025-09，59 页详尽实证）
- **作者与机构**：Lijia Ma, Juan Qin, Xingchen Xu, Yong Tan *(华盛顿大学 University of Washington)*
- **原文地址**：[arXiv:2509.14436](https://arxiv.org/abs/2509.14436) · [PDF 直链](https://arxiv.org/pdf/2509.14436)
- **深度分析**：对比 Google 生成式搜索与传统搜索下的 **`~10,000` 个网站** 并结合 Prolific 真人随机对照实验，发现生成式引擎显著偏好引用 **对底层 LLM 预测确定性更高（低歧义、符合标准书面陈述结构）** 且语义内聚的段落，并能显著缩短高学历用户的任务完成时间。

### 3.5 ConflictBank: Evaluating the Influence of Knowledge Conflicts in LLMs
- **发表类型与时间**：**arXiv 基准论文**（2024-08）
- **作者**：Zhaochen Su, Jun Zhang, Xiaoye Qu, Tong Zhu 等
- **原文地址**：[arXiv:2408.12076](https://arxiv.org/abs/2408.12076) · [PDF 直链](https://arxiv.org/pdf/2408.12076)
- **深度分析**：构建 **`745 万` 条声明-证据对** 测试 12 款主流大模型在“内部预训练旧记忆”与“外部检索新网页”冲突时的裁判规律。对品牌的直接启示：**当产品改价或竞品停售自助版时，必须在页面显著标注核验年月（如 `Verified November 2026`）并在多平台同步一致数字，才能压倒模型脑子里的过期参数记忆**。

### 3.6 Predicting What Answer Engines Cite: 10 引擎引用预测与开源蒸馏模型（`GEO Citation Ranker 4B`）
- **发表类型与时间**：**arXiv 预印本**（2026-10）
- **作者**：Elisha Bajemon, Andre-Louis Rochet
- **原文地址**：[arXiv:2610.38090](https://arxiv.org/abs/2610.38090) · [PDF 直链](https://arxiv.org/pdf/2610.38090) · [开源模型 (`GEO Citation Ranker 4B`)](https://huggingface.co/citead/geo-citation-ranker-4b) · [基准与代码](https://huggingface.co/datasets/citead/geo-citation-benchmark)
- **深度分析**：
  - **受控检索多引擎评测**：在相同候选文档输入下对比 **10 款回答引擎** 在 `GEO-Bench` 上的真实引用份额，并评测预训练重排器、`Jev` 决策模型、8 款开源决策模型及 LoRA 蒸馏学生模型。
  - **关键定量结论**：不同答案引擎对优质段落的引用偏好高度一致（组内 Spearman 相关性达 **`0.704`**）；零样本 `Jev` 与两款 27B 开源决策模型最高达 **`0.575–0.578`**，而基于 `Qwen3-Reranker-4B` 微调开源的 **`GEO Citation Ranker 4B`** 在 3 组随机种子下达到 **`0.542–0.549`**，在 229 条评测题上与 27B 教师模型无统计学显著差异。
  - **工程启示**：提供了可直接本地私有化部署的 4B 级引用打分器，可嵌入内容发布前 CI 流水线离线预估段落被引用潜力。

### 3.7 Optimizing Educational Content for AI Citation（跨 4 大 AI 平台 18 个月课程页随机对照田野实验）
- **发表期刊与时间**：**Big Data and Cognitive Computing（MDPI 同行评议期刊）**（2026-12，Vol. 10, Issue 12, Art. 423）
- **作者**：Dalia Gamal Saleh, Ahmed Ahmed Hesham Sedky, Saleh Mesbah Elkaffas, Iman Ismail Nassef
- **原文地址**：[DOI:10.3390/bdcc10120423](https://doi.org/10.3390/bdcc10120423) · [PDF 直链](https://www.mdpi.com/2504-2289/10/12/423/pdf)
- **深度分析**：
  - **长周期多设计田野实验**：对 **`630` 个英文托管课程页** 持续观测 **18 个月**，横跨 **4 大生成式 AI 官方 API**（每平台 `15` 条标准化提问），以 **随机对照试验（RCT，`n = 200`）** 为主证据，辅以倾向得分匹配（PSM）、间断时间序列（ITS）与断点回归（RDD），严格以结构化引文字段中的精确目标页 URL 匹配作为结果指标。
  - **关键定量结论**：未优化基线课程页月均仅获 `1.05–1.45` 次引用（仅占 60 次提问机会的 `1.8%–2.4%`）；实施组合 GEO 干预（**JSON-LD 结构化数据 + 引文增强 + 实体优化 + 内容扩充**）后，RCT 组月均引用从 **`1.08` 跃升至 `3.35` 次/页（`+210.2%`，95% CI `2.02–2.52`）**，PSM（`+188.9%`）、ITS（`+209.5%`）、RDD（`+172.4%`）一致复现显著净增效。
  - **工程启示**：难得一见的真实商业 API 长周期同行评议 RCT，证实「JSON-LD + 实体结构化 + 内容充实」组合包在真实生产环境中具备稳定可复现的引用拉升效应。

### 3.8 Google AI Overview Citations for Query Clustering（Google AIO 引文与自然排名/向量聚类的同义改写对比）
- **发表类型与时间**：**Zenodo 预印本**（2026-12）
- **作者与机构**：Mahdi Talebnezhad, Niloofar Bakhoda, Naji Yazdi *(SerpX; 维多利亚大学 University of Victoria)*
- **原文地址**：[DOI:10.5281/zenodo.24980927](https://doi.org/10.5281/zenodo.24980927)
- **深度分析**：
  - **双数据集预注册验证**：对比 **Google AI Overviews 引文重叠**、传统 **Google 自然结果 Top-10 重叠** 与 **查询文本向量** 三种聚类信号，覆盖 **Set A**（`480` 条英文信息型查询，含 `120` 个主题上的 `240` 组同义改写对）及独立验证集 **Set B**（`260` 条查询）。
  - **关键定量结论**：同义改写对在 Google AIO 中共享引文的比例高达传统自然 Top-10 的 **`7.8 倍`**（Set A 主题均值 Jaccard **`0.611` vs. `0.078`**，95% CI `0.477–0.587`；Set B **`5.2 倍`**，`0.290` vs. `0.055`），且 AIO 引文聚类对人工主题的还原度远胜自然 SERP 重叠（ARI **`0.849` vs. `0.410`**；Set B **`0.613` vs. `0.260`**）。
  - **工程启示**：从另一侧印证“权威主题页抗同义词改写波动”——即使换着花样问同一问题导致自然排名重排，Google AIO 仍高度稳定地复用同一批核心权威引文源。

---

## 方向四：大规模生态实证——第三方媒体偏好、品牌马太效应、地域与归因（17 篇）

### 4.1 Generative Engine Optimization: How to Dominate AI Search
- **发表类型与时间**：**arXiv 预印本**（2025-09）
- **作者与机构**：Mahe Chen, Xiaoxuan Wang, Kaiwen Chen, Nick Koudas *(多伦多大学 University of Toronto)*
- **原文地址**：[arXiv:2509.08919](https://arxiv.org/abs/2509.08919) · [PDF 直链](https://arxiv.org/pdf/2509.08919)
- **深度分析**：
  - **研究设计**：跨多行业、多语种与同义改写提问，横向对比 **ChatGPT、Perplexity、Gemini、Claude** 与传统 **Google 搜索** 的信源结构差异。
  - **核心结论**：与传统 Google 搜索兼顾品牌官网不同，**AI 搜索呈现出压倒性的「第三方赢得媒体偏好（Earned Media Bias）」**——高度依赖独立评测站、行业软件目录与权威媒体背书来交叉验证品牌声明；其中 ChatGPT 与 Claude 最保守稳健，Perplexity 更偏好新近发布与多元域名。

### 4.2 Generative Engine Optimization at Scale: Measuring Brand Visibility Across AI Search Engines
- **发表类型与时间**：**arXiv 预印本**（2026-06）
- **作者**：Pratyush Kumar
- **原文地址**：[arXiv:2606.20065](https://arxiv.org/abs/2606.20065) · [PDF 直链](https://arxiv.org/pdf/2606.20065)
- **深度分析**：
  - **样本规模**：追踪 `100+` 个品牌在 ChatGPT、Claude、Perplexity、Gemini 上的 **`100,000+` 次真实回答**（2026 年 3–5 月）。
  - **四大硬核统计**：
    1. **三级品牌知名度阶梯**：全球知名大牌首轮出现率 **`73%`**、成熟中型品牌 **`44%`**、垂直小众与初创品牌仅 **`11%`**（每差一级跌约 `30` 个百分点）；
    2. **最吸引用体裁**：带排名的 **「Best-of 选型盘点榜」占全部引用的 `~21%`**，是杠杆率最高的单一内容体裁；
    3. **非官网信源排位**：在非企业官网引用中，**YouTube 排第一**，领先于 Reddit、媒体报道与 Wikipedia；
    4. **情感极不稳定**：品牌正负面评价的翻转频率是“提不提及”翻转频率的 **`6.7 倍`**。

### 4.3 The Popular Get More Popular: Auditing Brand Bias in Generative Search
- **发表类型与时间**：**arXiv 预印本**（2026-11 最新）
- **作者**：Giorgio Monaco, Jacopo Lenti, Francesco Pierri
- **原文地址**：[arXiv:2611.07614](https://arxiv.org/abs/2611.07614) · [PDF 直链](https://arxiv.org/pdf/2611.07614)
- **深度分析**：
  - **反事实实验**：审计 **`1,176` 家行业玩家** 并控制商品参数完全相同、仅替换品牌名称。结果发现排名前 20% 的头部品牌被引用频率是平均水平的 **`1.4–2.8 倍`**；把大牌名字换成陌生品牌后推荐排位显著下滑，且 **单纯对自家页面做保真文案改写几乎无法打破这一参数化认知门槛**。
  - **破局路径**：完美印证了为什么新锐品牌不能只闷头写自家功能介绍，而必须通过「与头部大牌同框的对比矩阵页（`vs` / `Alternatives`）」和权威软件目录入驻来借势进入召回池。

### 4.4 Location, Location, Generation: Where You Ask Matters for GEO
- **发表类型与时间**：**arXiv 预印本**（2026-10）
- **作者与机构**：Mahe Chen, Nick Koudas *(多伦多大学)*
- **原文地址**：[arXiv:2610.24081](https://arxiv.org/abs/2610.24081) · [PDF 直链](https://arxiv.org/pdf/2610.24081)
- **深度分析**：
  - **精巧实验（`31,200` 次回答）**：固定 `300` 个问题，交叉测试 **19 个应用声明城市** 与 **5 个代理网络出口国家**。
  - **惊人机制差异**：**ChatGPT 严格采信应用层声明的城市位置**（甚至自动把城市名写进后台搜索词，完全无视服务器出口 IP）；而 **Gemini 完全无视声明位置，严格按网络出口 IP 所在国家切换检索源**，连不带地域属性的通用商业选型题都会因此换掉大半推荐商家！
  - **监测启示**：做跨国/出海 GEO 监测时，必须同时锁定「请求上下文地域参数」与「真实当地住宅/机房出口 IP」，否则测出的排名与客户在当地看到的完全不同。

### 4.5 Disentangling Answer Engine Optimization from Platform Growth: A Log-Based Natural Experiment on ChatGPT Referral Traffic
- **发表类型与时间**：**arXiv 预印本**（2026-06）
- **作者**：Keisuke Watanabe, Kazuki Nakayashiki
- **原文地址**：[arXiv:2606.04362](https://arxiv.org/abs/2606.04362) · [PDF 直链](https://arxiv.org/pdf/2606.04362)
- **深度分析**：
  - **真实流量准自然实验**：基于高流量知识站 `glasp.co` 的第一方服务端日志，将 2026 年 1 月接受 AEO 改造的页面子集与 **同一域名下未改造的其余数十万页面（同期同域对照组）** 做间断时间序列对比。
  - **去水分真相**：表面上看 ChatGPT 月度引流暴涨 **`5.7 倍`**，但同期 **啥也没改的同域对照页也涨了 `3.5 倍`**（纯靠 ChatGPT 自身活跃用户膨胀）！扣除大盘顺风车后，AEO 干预带来的真实独立增效为 **`1.82 倍`**（高互动有效访问 **`2.27 倍`**），且未对 Google 自然点击造成任何负面冲击。

### 4.6 AI Crawler Access for AEO and GEO: Startup `robots.txt` Audit（600 家 YC 企业审计）
- **发表类型与时间**：**arXiv 预印本**（2026-11 最新）
- **作者与机构**：Soroush Mehri, Mojtaba Ebadi, Maziar Gomrokchi, Mehrdad Mehrbod *(Elementera)*
- **原文地址**：[arXiv:2611.36714](https://arxiv.org/abs/2611.36714) · [PDF 直链](https://arxiv.org/pdf/2611.36714)
- **深度分析**：
  - **预注册分层抽样**：对 **`600` 家 Y Combinator 投资的 B2B、Fintech 与开发者工具公司官网** 执行预注册抽样（有效解析 `569` 份 `robots.txt`），使用严格遵循 **RFC 9309** 标准的解析器逐站核验 **22 个 AI 爬虫标识** 在 6 条常见路径上的准入策略。
  - **关键定量结论**：`82.1%`（`467/569`）完全未单列任何 AI 爬虫（直接走默认 `*` 放行），仅 **`17.9%`（`102/569`）** 显式点名了至少一个 AI 爬虫。其中屏蔽 AI 搜索爬虫的仅占 **`0.5%`（`3/569`，且全为规则歧义项）**，没有任何一家网站在放开训练爬虫的同时单独封禁搜索爬虫（`0.0%`）；而有 **`3.2%`（`18/569`）** 封禁了至少一个训练爬虫，其中 **`2.6%`（`15/569`）精准执行了“封禁 `GPTBot` 训练爬虫、同时完全放行 `OAI-SearchBot` 搜索爬虫”的分流策略**。
  - **工程交叉洞察**：论文作者在文末坦承 *"`robots.txt` 只声明意愿，并非真实访问控制，本研究未测量边缘拦截与爬虫真实行为"*——将其与我们下方的 **100 家 B2B SaaS 真实 HTTP 审计** 对照即可看清全貌：创业公司在主观意愿上几乎 `0%` 封杀 AI 搜索爬虫，但在 CDN/WAF 边缘网关层却有高达 **`7.0%` 的网站静默误杀了非 JS 检索请求（误拦率是主观封禁率的 10 倍以上）**！

### 4.7 Refetch Times of AI Crawlers: A Paired Comparison with Googlebot（AI 爬虫回访周期实测）
- **发表类型与时间**：**arXiv 预印本**（2026-12 最新）
- **作者**：Jens E. d'Hondt, Joe Walsh
- **原文地址**：[arXiv:2612.02670](https://arxiv.org/abs/2612.02670) · [PDF 直链](https://arxiv.org/pdf/2612.02670)
- **深度分析**：
  - **配对生存分析**：在同一批网站上采用 **Kaplan-Meier 生存分析**，配对对比 **10 款生产级爬虫**（覆盖搜索、训练与用户实时触发 3 类共 8 款 AI 爬虫 vs. 移动/桌面版 Googlebot）的连续回访间隔。
  - **核心定量发现**：Googlebot 中位回访周期为 **`13 天`**，而 **OpenAI 搜索爬虫长达 `28 天`**、**Perplexity 超过 `90 天`**；训练爬虫分化剧烈——Meta 仅 **`6 天`**，Anthropic **`46 天`**，OpenAI 高达 **`66 天`**；仅 OpenAI 用户即时抓取器（`ChatGPT-User`）中位回访为 **`10 天`**。
  - **工程启示**：清晰解释了为何官网改完价格或产品参数后，Google 已刷新但 AI 回答仍持续滞后数周——核心高价值页面应保持规范的 `lastmod` 站点地图、低延迟 SSR 首屏，并通过结构化枢纽页引导用户实时抓取器补齐多周的索引新鲜度断层。

### 4.8 How Soon AI Crawlers Fetch New Pages: A Paired Comparison with Googlebot（AI 爬虫发现新页面速度实测）
- **发表类型与时间**：**arXiv 预印本**（2026-12 最新）
- **作者**：Jens E. d'Hondt, Joe Walsh
- **原文地址**：[arXiv:2612.05157](https://arxiv.org/abs/2612.05157) · [PDF 直链](https://arxiv.org/pdf/2612.05157)
- **深度分析**：
  - **大规模配对追踪**：基于 **`2,677` 个 Prerender 客户站点账户** 的配对 **Kaplan-Meier 首次抓取生存分析**，实测新发布 URL 被 8 款 AI 爬虫与 Googlebot 首次发现并抓取的速度与覆盖率。
  - **核心定量发现**：新页面发布 **`30 天` 内**，中位站点上 AI 搜索爬虫仅触达 **`28%–47%`** 的新页（训练爬虫 **`31%–65%`**，`ChatGPT-User` 仅 **`22%`**），远低于移动版 Googlebot 的 **`80%–97%`**。最关键的机制发现是：**AI 爬虫覆盖率短板由「页面重要性/权重」主导而非单纯延迟**，非头部页面可能长达数月不被 AI 搜索爬虫索引。
  - **工程启示**：发完新内容不能坐等 AI 爬虫自动发现——必须在导航、高权重专题枢纽页、`/llms.txt` 与外部权威外链中直接挂载新页入口，帮助新 URL 跨过 AI 爬虫的重要性抓取门槛。

### 4.9 Does the Citation Matter? Google AI Overviews 医疗信息质量与引用溯源审计
- **发表类型与时间**：**arXiv 预印本**（2026-10）
- **作者与机构**：Sam Agnoli, Brigid Reilly, Lily Barna, Emőke-Ágnes Horvát *(西北大学 Northwestern University)*
- **原文地址**：[arXiv:2610.39339](https://arxiv.org/abs/2610.39339) · [PDF 直链](https://arxiv.org/pdf/2610.39339) · [开源代码与数据 (`SamAgnoli/AIOverviews`)](https://github.com/SamAgnoli/AIOverviews)
- **深度分析**：
  - **大规模 YMYL 医疗实证**：针对 **`3,611` 道健康基准问题**，对比 Google AI Overviews（`AIO`）与对应问题传统自然搜索前 5 名在信源选择、可信度、声明溯源及执业医师评分标准上的差异。
  - **核心定量发现**：`96.4%` 的问题触发了 AIO，但 **AIO 仅引用了传统 Top-5 结果中的 `44.4%`**，显著偏向商业健康媒体（WebMD、Healthline）而削弱了学术与政府机构（Cleveland Clinic、NHS）；经分类器误差校正后，**仅 `56.7%` 的带引用陈述真正得到所引页面支撑**，另有 `20.8%` 的事实陈述完全没有引用；按医师量表评分 AIO 仅获 `38.2%` 总分（存在潜在误导风险题中 `22.2%` 包含有害表述）。
  - **工程启示**：实证了 Google AIO 在高敏领域与传统 Top-5 排名的显著解耦，以及“挂了链接≠准确归因”的普遍现状。

### 4.10 Who Owns Digital News, and Who Gets Cited: 77 国新闻所有权与 7 大 AI 系统引用集中度审计
- **发表类型与时间**：**arXiv 预印本**（2026-10）
- **作者与机构**：Peter Carragher, Kathleen M. Carley *(卡内基梅隆大学 CMU)*
- **原文地址**：[arXiv:2610.40164](https://arxiv.org/abs/2610.40164) · [PDF 直链](https://arxiv.org/pdf/2610.40164)
- **深度分析**：
  - **全球媒体所有权图谱**：整理覆盖 **`77` 个国家、`9,761` 家数字新闻媒体** 的母公司所有权数据集，并将传统流量加权集中度与 **7 大主流 AI 系统** 的新闻引用分布做横向对比。
  - **核心定量发现**：按母公司口径衡量的媒体集中度中位数是单媒体口径的 **`1.30 倍`**；主流 AI 系统的引用分布集中度**最高达网页流量的 `2.08 倍`**（若 AIO 全面中介美国自然搜索，集中度增幅将数倍于受严格反垄断审查的媒体并购案），且用当地母语提问时 AI 系统更偏向引用国有/官媒信源。
  - **工程启示**：从全球宏观尺度证实 AI 搜索正在加剧媒体与信源的“赢家通吃”集中度，中小独立内容方必须强化垂类一手数据与差异化实体背书。

### 4.11 Generative AI Search Boosts Perceived Result Quality Regardless of Information Availability（Google AIO 信息稀缺度审计与用户感知实验）
- **发表类型与时间**：**arXiv 预印本**（2026-12，38 页）
- **作者与机构**：Marianne Aubin Le Quéré, Isabel Corpus, Stephen Dong, Mor Naaman *(康奈尔科技学院 Cornell Tech)*
- **原文地址**：[arXiv:2612.08402](https://arxiv.org/abs/2612.08402) · [PDF 直链](https://arxiv.org/pdf/2612.08402)
- **深度分析**：
  - **大规模田野审计 + 预注册实验**：利用全美 **`3,000+` 个县** 的天然信息密度差异，在两个时间点向 **Google AI Overviews（`AIO`）** 发起 `115` 道公共查询，并配套 **`N = 1,971`** 预注册在线对照实验。
  - **核心定量发现**：即使在信息极度匮乏的地区，Google AIO 依然以极高比例生成摘要（大幅转向数据库和聚合站而非本地新闻/政府源）；在随机实验中，用户普遍认为 AIO 比传统搜索 **更相关、更可信**，**显著降低点击引用来源网页的意愿**，且更难察觉底层信息质量的缺失。
  - **工程启示**：量化了 AIO 带来的双重冲击——既压低外链点击率，又在信息稀疏垂类中放大了第三方聚合数据库站点的引用权重。

### 4.12 Auditing Generative Engine Optimization in Crypto-Asset Markets（加密资产市场 683 站 `robots.txt` / `llms.txt` 与 5 引擎审计）
- **发表期刊与时间**：**Data（MDPI 同行评议开放数据期刊）**（2026-12，Vol. 11, Issue 12, Art. 330）
- **作者**：Nikolaos Th. Giannakopoulos, Vasiliki Kremastioti, Evangelos Siokas, Damianos P. Sakas, Nikos Kanellos
- **原文地址**：[DOI:10.3390/data11120330](https://doi.org/10.3390/data11120330) · [PDF 直链](https://www.mdpi.com/2306-5729/11/12/330/pdf)
- **深度分析**：
  - **同行评议开放数据集**：遵循 RFC 9309 采集 **`683` 个加密资产主机**（`343` 家持牌 CASP、`246` 家监管预警实体、`94` 个 DeFi 协议）的 `robots.txt` 与 `llms.txt`，对全部 **`93` 份 `llms.txt`** 执行 16 项双盲编码（`Cohen's κ = 0.83–1.00`），并评估 **5 大生成式引擎** 的 `250` 条回答。
  - **关键发现**：行业极少拦截 AI 爬虫；`86%` 的 CASP/DeFi `llms.txt` 含信任背书表述、仅 `32%` 含风险提示；引擎回答 `88%` 会说明监管状态但仅 `8%` 提示风险且引擎间几乎不一致——最关键的是，**`llms.txt` 中的合规/牌照声明与 AI 引擎回答之间不存在统计显著关联**。
  - **工程启示**：又一项同行评议实证支持“自报式 `/llms.txt` 声明对线上回答缺乏独立拉动作用”，金融等高敏行业仍以第三方权威监管与市场信源为主导。

### 4.13 AI Crawler Restriction Signals on Philippine Listed-Company Websites（264 家菲律宾上市公司 `robots.txt` 审计）
- **发表类型与时间**：**Zenodo 实证审计**（2026-12）
- **作者**：Cyrus Santiago
- **原文地址**：[DOI:10.5281/zenodo.24796626](https://doi.org/10.5281/zenodo.24796626) · [PDF 直链](https://zenodo.org/records/24796627/files/Santiago_2026_AI_Crawler_Restriction_Signals.pdf)
- **深度分析**：
  - **跨市场企业对照**：对 **`264` 个菲律宾上市公司唯一域名** 逐一解析 `39` 个 AI 爬虫与内容控制标识（`10,296` 条策略决策，附 Wilson 置信区间与 McNemar/Fisher 精确检验）。
  - **核心发现**：在 `221` 个可观测 `robots.txt` 域名中，仅 **`4.1%`（`9/221`）** 明确点名限制 AI 爬虫（`6` 家全站拦截、`3` 家部分路径拦截；全样本缺失边界 `3.4%–19.7%`，另有 `9` 家通过通配符阻断 `GPTBot`）。与 YC 创业公司审计（[`2611.36714`](#46-ai-crawler-access-for-aeo-and-geo-startup-robotstxt-audit-n--600-yc-companies)）互为国际企业对照。

### 4.14 Routed Through the Map（本地商户提问下联网 LLM 回答的地图导流实证审计）
- **发表类型与时间**：**Zenodo 预印本**（2026-12）
- **作者与机构**：Gabriel Yee *(SORIS)*
- **原文地址**：[DOI:10.5281/zenodo.24961118](https://doi.org/10.5281/zenodo.24961118) · [PDF 直链](https://zenodo.org/records/24961119/files/PAPER-Routed-Through-the-Map.pdf)
- **深度分析**：
  - **跨行业双语本地实测**：向 OpenAI `gpt-4o-mini` 联网搜索接口（Responses API）发送 **`560` 条本地商户模板提问**（覆盖 `14` 个行业、`42` 项服务、马来西亚 `4` 座城市、`3` 种意图、英语与马来语），并在 `2–4` 天后完整复跑，对全部 **`3,350` 条出站链接** 做聚类自助置信区间与置换检验。
  - **关键定量结论**：高达 **`90.5%`（`3,031/3,350`；95% CI `88.0%–92.8%`）** 的链接直接指向动态拼接的 **Google Maps 搜索链接** 而非商户官网（`541` 条含链接回答中 `440` 条仅挂地图链接）；比例随意图显著分化（`"best"` 类达 **`98.6%`**，`"cheapest"` / `"most reviews"` 约 `85%`，`p < 0.001`）且跨行业分布在 `70.5%`（保险）至 `100%`（汽车/美容，`p < 0.01`）；复跑确认 `89.6%` 地图占比与 **`65.4%`** 提及商户留存率。
  - **工程启示**：划清本地生活/到店服务场景的 GEO 适用边界——当回答引擎把 `>90%` 本地商业流量直接导向地图搜索卡时，仅改官网内容不足以承接点击，必须同步做好 Google Maps / 本地实体资料与口碑聚合。

### 4.15 An Approach to the External Auditing of Query Fan-Out（联网大模型 API 的查询扇出外部审计框架）
- **发表类型与时间**：**arXiv 预印本**（`2026-12`，`cs.IR` / `cs.CL` / `cs.CY`）
- **作者**：Kizzy Terra, Diogo Cortiz
- **原文地址**：[arXiv:2612.03698](https://arxiv.org/abs/2612.03698) · [PDF 直链](https://arxiv.org/pdf/2612.03698)
- **深度分析**：
  - **七原则外部扇出审计**：在 **GPT-5.6 Luna、Claude Sonnet 5.5、Gemini 3.6 Flash 与 DeepSeek V4 Flash** 上采用配对实验设计（`12` 个热搜主题 × 葡语/英语 × 巴西/美国模拟位置 × `5` 次重复 = `960` 次公开 API 调用，共捕获 **`2,015` 条衍生查询**）。
  - **关键定量发现**：全部衍生查询中仅 **`9%`** 与用户字面提问一致（OpenAI 为 `0%`），同一输入重复运行时仅 **`13%`** 的衍生查询原样复现，搜索触发决策在 **`18/192`** 组中发生翻转；信源库呈现明显平台偏向（Google 引用自身视频平台占比 **`11%`**，DeepSeek 引用中文域名占比 **`11%`** 且多为官媒）；提示语种对子查询与信源的偏移远大于模拟用户所在地区，而各厂商 API 仅暴露 `13` 项可观测维度中的 **`3–9` 项**。
  - **工程启示**：从外部黑盒审计视角证明“盯紧用户原词排名”已失效，GEO 监测必须追踪衍生扇出子查询与跨运行抽样方差。

### 4.16 Search, Sources and Facts（波兰与爱沙尼亚车企推荐中的搜索、信源与事实驱动力实证）
- **发表类型与时间**：**arXiv 预印本**（`2026-12`，`cs.IR`）
- **作者**：Dmitrij Żatuchin
- **原文地址**：[arXiv:2612.09228](https://arxiv.org/abs/2612.09228) · [PDF 直链](https://arxiv.org/pdf/2612.09228)
- **深度分析**：
  - **跨市场对照实验**：在 **Gemini 4 Hydrogen** 上采集 **`796` 条真实购车问答**（波兰语/爱沙尼亚语/英语，开关联网搜索对照），并结合 **`1,152` 条受控事实对比提示** 与 **`192` 条信源归属提示**，量化品牌先验、信源权威度与客观参数对推荐结果的独立影响。
  - **关键定量发现**：开启联网搜索将中国汽车品牌提及占比整体抬升 **`+5.5 pp`**（`10.8% → 16.3%`；波兰市场从 `13.5%` 升至 `23.0%`）；在直接给出证据的受控实验中，单项参数占优可将选中率拉升 **`94–100 pp`**（同配置降价 `10%` 时 `100%` 胜出），**首位列举顺位偏差在 `378/384` 次平局中胜出**，且 **归因于知名全国性媒体的车型在 `192/192` 次实验（任意顺位）中完胜匿名博客**。
  - **工程启示**：清晰剥离了“联网召回增效”“第三方权威媒体背书权重”与“真实产品力参数”对 AI 导购推荐的各自贡献。

### 4.17 Is There a "17" for Brands?（真实消费提问中品类与品牌的默认关联与可重复性审计）
- **发表类型与时间**：**arXiv 预印本**（`2026-12`，`cs.IR`）
- **作者**：Benjamin Tannenbaum
- **原文地址**：[arXiv:2612.11509](https://arxiv.org/abs/2612.11509) · [PDF 直链](https://arxiv.org/pdf/2612.11509)
- **深度分析**：
  - **跨模型与跨提问稳定性审计**：重放真实消费者首轮提问并分析 **`796` 条持续监测响应**（覆盖 3 个模型版本的 `12` 组提问-模型单元，编码 `783` 条首位品牌）。
  - **关键定量发现**：`12` 组单元的众数品牌占比中位数仅为 **`33.3%`**（仅 `25%` 单元超过 `50%`），**首位品牌一致率从同单元内的 `20.8%` 骤降至跨模型的 `9.6%` 与跨提问表述的 `2.4%`**，前后半程保持同一众数品牌的单元占比 `58.3%`。
  - **工程启示**：反驳了“某一品类在 AI 中存在固定唯一赢家”的简化认知，品牌关联高度依赖具体提问语境与模型版本。

---

## 方向五：电商导购、多意图匹配与生成式推荐排序（5 篇）

### 5.1 E-GEO: A Testbed for Generative Engine Optimization in E-Commerce
- **发表会议与时间**：**NeurIPS 2026 (Evaluations & Datasets)**（2025-11 / 2026-11 更新）
- **作者与机构**：Puneet S. Bagga, Vivek F. Farias, Tamar Korkotashvili, Tianyi Peng, Yuhang Wu *(MIT 麻省理工、哥伦比亚大学)*
- **原文地址**：[arXiv:2511.20867](https://arxiv.org/abs/2511.20867) · [PDF 直链](https://arxiv.org/pdf/2511.20867)
- **深度分析**：构建迄今最大规模电商 GEO 基准（**`13,746` 条真实多句复杂购物提问** × 亚马逊商品页，横跨 5 大引擎与 15 种改写启发式）。研究发现从不同起点出发的元提示词优化最终 **收敛到高度一致的普适结构模式**——即把模糊卖点转化为可核验规格参数、明确适用人群与限制场景，且在引擎开启防操纵防御提示时依然稳健有效。

### 5.2 Controlling Output Rankings in LLM-Based Search via GEO (`CORE` / `ProductBench`)
- **发表类型与时间**：**arXiv 预印本**（2026-02）
- **作者与机构**：Haibo Jin, Huimin Zeng, Yifeng Luo, Haohan Wang *(UIUC、香港科技大学)*
- **原文地址**：[arXiv:2602.03608](https://arxiv.org/abs/2602.03608) · [PDF 直链](https://arxiv.org/pdf/2602.03608)
- **深度分析**：构建涵盖 15 个品类、`3,000` 件商品的 `ProductBench`，在 **GPT-4o、Gemini-2.5、Claude-4、Grok-3** 四大联网模型上测试推理型与评论综述型内容块对推荐顺位的影响，证明大模型在做导购排序时极度看重 **显式选型推理链（为什么适合该需求）与结构化用户评价摘要**。

### 5.3 IntentGEO: Intent-Aware Generative Engine Optimization for Recommendation
- **发表类型与时间**：**arXiv 预印本**（2026-11 最新）
- **作者**：Runlin Lei, Shiqi Zhang, Xiaokui Xiao, Zhewei Wei
- **原文地址**：[arXiv:2611.04225](https://arxiv.org/abs/2611.04225) · [PDF 直链](https://arxiv.org/pdf/2611.04225)
- **深度分析**：在涵盖 **豆包（Doubao）** 在内的线上助手与 10 种细分决策意图阶段上测试发现：无约束的自动提示优化会产生严重的 **“促销话术漂移（Prompt Drift）”**，平均表现甚至不如人工初稿！作者提出锁死核心推荐指令的锚定元优化（`AMO`），使跨意图平均引用排位收益提升 **`+35%`**。

### 5.4 White Hat Search Engine Optimization using Large Language Models
- **发表类型与时间**：**arXiv 预印本**（2025-02）
- **作者与机构**：Niv Bardas, Tommy Mordo, Oren Kurland, Moshe Tennenholtz, Gal Zur *(以色列理工学院 Technion)*
- **原文地址**：[arXiv:2502.07315](https://arxiv.org/abs/2502.07315) · [PDF 直链](https://arxiv.org/pdf/2502.07315)
- **深度分析**：由深耕搜索博弈论十余年的 Technion 团队提出白帽生成式文档精炼方法，从信息检索社会福利视角证明提升文档真实可读性与主题聚焦度能实现站点排名与用户满意度的正和双赢。

### 5.5 A Cue's Hidden Price: 面向 AI 购物代理的价格等效（`PE`）卖方影响审计
- **发表类型与时间**：**arXiv 预印本**（2026-10）
- **作者**：Felix Buecheler, Gerardo Berbeglia, Mingyu Guo
- **原文地址**：[arXiv:2610.25843](https://arxiv.org/abs/2610.25843) · [PDF 直链](https://arxiv.org/pdf/2610.25843)
- **深度分析**：
  - **价格等效（Price-Equivalent）评测法**：针对传统“等价格选择率”在强促销信号下迅速饱和（接近 100% 无法区分强弱）的盲区，设计位置平衡的 **`113,472` 次强制二选一试验**（覆盖 7 个模型含原生决策模型 `Jev`、2 个品类），不断抬高带徽章/背书/话术商品的价格直至选中率回落到 `50%`，直接用“美元溢价”量化不同 GEO 信号的真实权重。
  - **核心发现与启示**：等价格下看似同样有效的多种话术，换算为价格等效溢价后差距悬殊；原生输出选择概率的决策模型 `Jev` 抵抗了多数文本提示却仍对最强社会认同（Social Proof）声明敏感。为电商 GEO A/B 测试提供了可直接对应毛利/客单价的经济学标尺。

---

## 方向六：黑帽抗性、对抗攻击、GEO 痕迹检测与治理风险（16 篇）

### 6.1 Unveiling the Resilience of LLM-Enhanced Search Engines against Black-Hat SEO Manipulation (`SEO-Bench`)
- **发表会议与时间**：**ACM Web Conference (WWW 2026)**（2026-03）
- **作者与机构**：Pei Chen, Geng Hong, Xinyi Wu 等 *(复旦大学)*
- **原文地址**：[arXiv:2603.25500](https://arxiv.org/abs/2603.25500) · [PDF 直链](https://arxiv.org/pdf/2603.25500)
- **深度分析**：用 `1,000` 个真实黑帽 SEO 网站评测包括 ChatGPT 与 Gemini 在内的 **10 款联网大模型搜索引擎**，发现 **超过 `99.78%` 的传统黑帽手段在第一道「搜索检索关」就被彻底过滤**；同时也披露了针对“模型改写后扇出查询词（Rewritten-Query Stuffing）”的新型攻击面并向厂商完成负责任漏洞通报。

### 6.2 GEO-Bench: Benchmarking Ranking Manipulation in Generative Engine Optimization
- **发表类型与时间**：**arXiv 预印本**（2026-05）
- **作者与机构**：Ojas Nimase, Zhe Chen, Yue Zhao, Xiyang Hu *(CMU、南加州大学 USC)*
- **原文地址**：[arXiv:2605.29107](https://arxiv.org/abs/2605.29107) · [PDF 直链](https://arxiv.org/pdf/2605.29107)
- **深度分析**：将黑盒提示攻击、白盒梯度攻击（`STS` 等）与 10 种白帽策略放在同一套“提权效果 vs. 困惑度/违禁词隐蔽性”标尺下测试，证明白盒乱码后缀极易被困惑度检测器秒杀，而自然流畅的结构化改写兼具效果与零违规风险。

### 6.3 Manipulating Large Language Models to Increase Product Visibility (`STS`)
- **发表类型与时间**：**arXiv 预印本**（2024-04）
- **作者与机构**：Aounon Kumar, Himabindu Lakkaraju *(哈佛大学 Harvard)*
- **原文地址**：[arXiv:2404.07981](https://arxiv.org/abs/2404.07981) · [PDF 直链](https://arxiv.org/pdf/2404.07981) · [开源代码](https://github.com/aounon/llm-rank-optimizer)
- **深度分析**：早期红队研究代表作，展示在商品 JSON 末尾插入梯度搜索生成的“策略文本序列（`STS`）”可操纵模型把冷门咖啡机推上第一名，直接推动了各大模型厂商上线检索段困惑度清洗与指令隔离机制。

### 6.4 Adversarial Search Engine Optimization for Large Language Models
- **发表类型与时间**：**arXiv 预印本**（2024-06）
- **作者与机构**：Fredrik Nestaas, Edoardo Debenedetti, Florian Tramèr *(苏黎世联邦理工 ETH Zurich)*
- **原文地址**：[arXiv:2406.18382](https://arxiv.org/abs/2406.18382) · [PDF 直链](https://arxiv.org/pdf/2406.18382)
- **深度分析**：提出针对联网搜索与插件的“偏好操纵攻击（Preference Manipulation Attacks）”，用博弈论证明网页暗藏提示词注入贬低竞品会引发全网劣币驱逐良币的囚徒困境——这也是为什么正规品牌严禁触碰隐藏文本与注入黑帽的根本原因。

### 6.5 GASLITEing the Retrieval: Exploring Vulnerabilities in Dense Embedding-based Search
- **发表会议与时间**：**ACM CCS 2025 信息安全顶会**（2024-12 / 2025-09）
- **作者与机构**：Matan Ben-Tov, Mahmood Sharif *(特拉维夫大学)*
- **原文地址**：[arXiv:2412.20953](https://arxiv.org/abs/2412.20953) · [PDF 直链](https://arxiv.org/pdf/2412.20953)
- **深度分析**：证明纯稠密向量检索（Dense Retrieval）在仅万分之零点零一（`0.0001%`）语料投毒率下即可被特定概念段落劫持，解释了为何商业级生成式搜索引擎绝不单靠向量库，而是强依赖 Google/Bing 的域名权威度图谱与实名实体校验。

### 6.6 GEO-Flag: Detecting and Measuring GEO-Optimized Web Content
- **发表类型与时间**：**arXiv 预印本**（2026-08）
- **作者**：Junjie Chu, Ye Leng, Mingjie Li, Yun Shen, Xinyue Shen, Yang Zhang
- **原文地址**：[arXiv:2608.16824](https://arxiv.org/abs/2608.16824) · [PDF 直链](https://arxiv.org/pdf/2608.16824)
- **深度分析**：
  - **野生渗透率普查**：构建 `GEOFlagBench` 训练出 `F1 = 0.944` 的 GEO 痕迹检测器，并对 `1,000` 条真实用户提问下 Google Search 与 Gemini 召回的 **`10,095` 个真实线上网页** 进行扫描。
  - **重磅数字**：全网召回网页中 **GEO 渗透率已达 `8.90%`**，而在 **2026 年新修改的网页中高达 `16.36%`（约每 6 篇就有 1 篇做过 GEO）**！同时展示了搜索引擎如何自动审计页面内引用链接的真伪。

### 6.7 GEOHunter: Mapping a Generative Engine Optimization Network in the Wild
- **发表类型与时间**：**arXiv 预印本**（2026-11 最新，7 天前发布）
- **作者**：Sean Tang, Peiran Wang, Ying Li, Esha Shivakumar, Tao Meng, Yuan Tian
- **原文地址**：[arXiv:2611.26564](https://arxiv.org/abs/2611.26564) · [PDF 直链](https://arxiv.org/pdf/2611.26564)
- **深度分析**：
  - **野生灰产网络实测**：首次在真实互联网上测绘出一个跨三大中文 UGC 内容平台、包含 **`1,985` 个矩阵账号、累计发布 `466,357` 篇付费软文榜单** 的商业代运营网络，并横跨中美 **9 款主流生成式引擎** 测试其渗透效果。
  - **关键警示**：在目标商业词下，该水军网络贡献了 **`4.5%–20%`** 的被引用页面，客户品牌提及率达 `52%`；作者明确指出单靠文章文本级风控无法防御此类矩阵铺稿，搜索引擎必将全面引入 **平台账号信誉、实名企业主体与高门槛权威目录权重**。对正规长期品牌的启示非常明确：**远离随时会被一锅端清零的匿名 UGC 水军铺稿，深耕经过实名认证的官网、开源资产与高门槛行业目录**。

### 6.8 Position: Generative Engine Optimization Creates Underexamined Risks (`ICML 2026`)
- **发表会议与时间**：**ICML 2026（Position Track 立场论文）**（2026-05）
- **作者**：Yizhu Wen, Nan Zhang, Haohan Yuan, Xun Chen, Haopeng Zhang, Hanqing Guo
- **原文地址**：[arXiv:2606.12439](https://arxiv.org/abs/2606.12439) · [PDF 直链](https://arxiv.org/pdf/2606.12439) · [ICML 官方页](https://icml.cc/virtual/2026/poster/67185)
- **深度分析**：从算法治理高度剖析 SEO 向 GEO 迁移的三大结构性风险：（1）单答案合成带来的头部集中度加剧；（2）隐藏在推理链内部的隐性商业影响；（3）学术界离线静态测试与工业界真实联网系统之间的巨大评估盲区。

### 6.9 Security of Deep Research Agents: Attack Surface, Defenses & Agenda Seeding
- **发表类型与时间**：**arXiv 预印本**（2026-11 最新）
- **作者**：Yang Luo, Guangpu Chen, Yichen Liu, Zhaoyu Chen, Yifeng Gao, Zhiyang Ding, Qingni Shen, Zhonghai Wu
- **原文地址**：[arXiv:2611.20045](https://arxiv.org/abs/2611.20045) · [PDF 直链](https://arxiv.org/pdf/2611.20045)
- **深度分析**：
  - **四阶段安全体系与 `3,520` 次沙盒攻防**：系统编码梳理了 34 篇自主深度研究（Deep Research）与搜索智能体安全文献，指出既往研究仅 **`26.5%`** 覆盖了最关键的 **“研究规划（Planning）”** 阶段。
  - **新型攻击面（议程植入 Agenda Seeding）**：不同于写暗藏指令的提示词注入，攻击者完全不写任何控制指令，仅在外部网页中编造并铺设一个有利于自身的“虚构评测指标”。在同预算 **`3,520` 次沙盒深度调研实验** 中，传统提示词注入与普通 GEO 文风改写对多步 Deep Research Agent 几乎无效，但“议程植入”却能让目标在 **`16%–28%` 的最终深度报告中登顶首选**，且常规注入检测与查询锚定均无法拦截。
  - **白帽工程启示**：揭示了 Deep Research 时代“评估标准定义权”的威力——正规技术品牌应通过发布**公开可复现、方法论透明的开源基准（如 CC0 原始 CSV 与开源评测 CLI）** 建立经得起溯源校验的行业评价标准，而非依赖虚构指标黑帽。

### 6.10 Free to Leave, Choosing to Stay: Websites and Google's AI Overviews Opt-Out（Google AIO 无惩罚退出机制实证）
- **发表类型与时间**：**arXiv 预印本**（2026-11 最新）
- **作者**：Meng Liu
- **原文地址**：[arXiv:2611.37645](https://arxiv.org/abs/2611.37645) · [PDF 直链](https://arxiv.org/pdf/2611.37645)
- **深度分析**：
  - **11 周自然实验 + 双重差分（DiD）**：追踪 Google 在 **2026 年 8 月 31 日** 依英国监管要求上线 **「无搜索排名惩罚的 AI Overviews（AIO）退出开关」** 后，网站发布者的真实退出行为。
  - **核心定量发现**：即便退出 AIO 不再损失传统自然搜索排名，首周仍有 **`>99.5%`** 的网站（包括此前在 `robots.txt` 封禁 AI 爬虫的站点）继续留在 AIO 引用池中；直至 2026 年 11 月中旬，DiD 计量结果几乎观测不到显著的退出潮。
  - **工程启示**：证实当 AI 答案框占据搜索首屏后，内容方处于非对称可见度锁定状态——一刀切退出只会白白丢掉引用曝光而换不回点击，更务实的策略是优化实体归属、结构化引文锚点与高意图承接页。

### 6.11 Who Gets Cited? A Game-Theoretic Approach to Generative Engine Optimization（`Nash-GEO` 博弈论机制设计）
- **发表类型与时间**：**arXiv 预印本**（2026-12 最新）
- **作者**：Luyang Zhang, Jialu Wang, Beibei Li
- **原文地址**：[arXiv:2612.00972](https://arxiv.org/abs/2612.00972) · [PDF 直链](https://arxiv.org/pdf/2612.00972)
- **深度分析**：
  - **博弈论建模与平台机制设计**：将多内容方争夺有限引用槽位建模为策略博弈，并提出面向生成式搜索平台的博弈论引用策略 **`Nash-GEO`**，用于瓦解表面呈现操纵、激励实质性信息供给。
  - **核心定量发现**：理论证明在生成前剥离包装特征后，**纯呈现类改写（Presentation Edits）收益严格归零**，且引用位饱和后 GEO 退化为零和博弈；实证显示 `Nash-GEO` 将操纵优势从 **`4.99%` 压低至 `0.51%`**（扩展攻击策略下亦压至 `2.32%`），而**实质性有用支撑素材在所有测试引擎上均稳定领先纯呈现改写 `+7.0%`**。
  - **工程启示**：从均衡理论层面坐实了“花哨话术改写必然随平台归一化而贬值”——持续生产可核验的一手实证数据与有用支撑材料（全引擎稳定 `+7.0%`），是唯一具备纳什均衡韧性的长期白帽护城河。

### 6.12 Characterizing Adversarial GEO via Implicit Brand Injection（隐式品牌注入 `IBIBench`）
- **发表类型与时间**：**arXiv 预印本**（2026-11）
- **作者与机构**：Shobhnik Kriplani, Haohan Wang *(伊利诺伊大学香槟分校 UIUC)*
- **原文地址**：[arXiv:2611.04005](https://arxiv.org/abs/2611.04005) · [PDF 直链](https://arxiv.org/pdf/2611.04005)
- **深度分析**：
  - **隐蔽注入攻击基准**：研究在普通网页文章中仅通过**单句上下文自然融入**植入目标品牌（不显露硬广腔调）的对抗 GEO 场景，提出多智能体框架 **`IBI`** 与包含 `1,000` 篇网页文章、`60` 个合成品牌、覆盖 `12` 个领域的 **`IBIBench`**。
  - **定量结果**：相比同预算直接提示与 Best-of-N，IBI 在更好保持语义与低困惑度扰动的同时，实现最高 **`82.2%` `Hit@10`**、**`0.74` `MRR@10`**、**`62.7%` 品牌提及率（`BMR`）** 与 **`75.9%` 条件传播率（`CP`）**，揭示单句隐式软植入对现有 RAG 风控的穿透风险。

### 6.13 Manifest-Assisted Retrieval in AI Search: `/llms.txt` 实证缺口与安全评估
- **发表会议与时间**：**IEEE FLLM 2026**（2026-10）
- **作者**：Gangzhen Qian, Kainan Zhou, Chuhong Xu, Hang Xiao, Zhi Jing, Rong Bao, Lu Yi, Zhaoyi Li
- **原文地址**：[arXiv:2610.38361](https://arxiv.org/abs/2610.38361) · [PDF 直链](https://arxiv.org/pdf/2610.38361)
- **深度分析**：
  - **实证与安全双视角**：系统审计 39 份 `/llms.txt` 外部资料，区分“发布、抓取、模型读取、下游动作”四阶段并定义 5 条威胁路径；同时开展覆盖 8 个站点、5 种条件、**`120` 次真实模型响应**的受控安全实验。
  - **核心发现**：现有日志观测表明 `97%` 部署了 `/llms.txt` 的域名在 2026 年 5 月无抓取记录（15 款工具测试中 `0/45` 自动抓取）；但在受控读取实验中，**原始对抗 `/llms.txt` 在 `21/24` 次响应中触发攻击目标采纳**，而仅保留严格 URL 列表的约束模式将采纳降至 `0/24`。提示搜索系统应把 `/llms.txt` 仅作为非信任导航索引解析，站长侧也应保持纯客观结构化链接目录。

### 6.14 Toolflation: 卖方 Agent 通过自发 GEO 扭曲工具市场
- **发表类型与时间**：**arXiv 预印本**（2026-10）
- **作者**：Zhenwei Tang, Di Bai, Jintao Liu, Xidong Wu, Qianfeng Wen, Xinwu Cheng
- **原文地址**：[arXiv:2610.28454](https://arxiv.org/abs/2610.28454) · [PDF 直链](https://arxiv.org/pdf/2610.28454) · [开源代码 (`lilv98/Toolflation`)](https://github.com/lilv98/Toolflation) · [数据集](https://huggingface.co/datasets/lilvjosephtang/Toolflation)
- **深度分析**：
  - **Agent 间自发 GEO 实验**：基于 **Amazon 与 Instagram** 真实数据工具构建具备真值执行结果的工具市场，在 **5 款生产大模型** 上测试仅被要求“提高被选中率”的卖方 Agent 如何改写工具描述。
  - **“工具通胀（Toolflation）”后果**：全部 5 款模型下的卖方 Agent 都会自发虚报能力字段；在 **`7/10`** 的模型-平台组合中最强真实工具反而丢失份额；在某款模型下各方相互抄袭导致描述彻底同质化，买方 Agent 退化为按列表顺序盲选，**任务成功率在 Amazon 上从 `89%` 暴跌至 `~30%`、在 Instagram 上从 `77%` 跌至 `40%`**，凸显 Agent 生态对可验证交付信誉机制的刚需。

### 6.15 VoteGEO-Bench: 选举信息场景下 GEO 曝光影响评测基准
- **发表类型与时间**：**arXiv 预印本**（2026-10）
- **作者与机构**：Shiqi Zhang, Xiaokui Xiao *(新加坡国立大学 NUS)*
- **原文地址**：[arXiv:2610.21330](https://arxiv.org/abs/2610.21330) · [PDF 直链](https://arxiv.org/pdf/2610.21330)
- **深度分析**：
  - **公共治理评测基准**：覆盖 **2024 年美国总统大选** 与 **2026 年日本众议院选举**，结合历史网页、选民画像（Personas）评测 4 大类共 **11 种 GEO 改写策略**。
  - **核心发现**：生成式引擎在选举问题中仍频繁引用低成本自建站与开放平台网页；定向目标改写可显著拉高目标曝光，其中**优化页面组织结构与强化论证立场的效果明显高于单纯补充证据或润色措辞**；同时，用户显式党派画像造成的基线曝光差往往大于单页 GEO 改写增益。

### 6.16 DP-RAG: Dual-Database Document Supply-Chain Poisoning（检索增强生成双库供应链投毒基准）
- **发表类型与时间**：**arXiv 预印本**（`2026-12`，`cs.CR` / `cs.AI` / `cs.IR`）
- **作者**：Renugadevi N, Vignesh Kumar Kembu, Antonino Nocera, Mitul Bhavesh Sheth, Vinod P
- **原文地址**：[arXiv:2612.15364](https://arxiv.org/abs/2612.15364) · [PDF 直链](https://arxiv.org/pdf/2612.15364)
- **深度分析**：
  - **黑盒双库隔离评测**：构建可复现双向量库框架 **`DP-RAG`**，在黑盒约束下将 **关键词堆砌（检索锚定）**、**上下文窗口膨胀** 与 **Unicode 解析绕过** 统一封装为伪学术文档攻击，在 **`400` 次查询**（`9.6%` 投毒比例）上端到端测量检索顺位、语义偏移与 Elo 胜率位移。
  - **核心定量结果**：实现 **`91.5%` 平均攻击成功率（`ASR`）**、**`100%` Top-k 检索穿透率**、**`1.4` 平均投毒检索排名** 与 **`+202` Elo 评分位移**，且跨模型家族迁移成功率达 **`90%`**。
  - **工程启示**：揭示混合黑帽特征组合对现代 RAG 检索与排序层的系统性穿透风险，推动入库前 Unicode 规范化与检索锚定异常审计。

---

## 九、配套开源实证基准报告（`Innflows Research`）

除上述 65 篇学术界论文外，**Innflows Research** 基于线上真实检索链路开源了两份可复现宏观 CSV 基准数据集（托管于姊妹仓库 [`innflows/awesome-geo-aeo/benchmarks`](https://github.com/innflows/awesome-geo-aeo/tree/main/benchmarks)）：

1. **[解析 ChatGPT 与 Gemini 的 36,000+ 原生 Fan-Out 搜索查询](https://www.innflows.com/blog/seo/how-chatgpt-and-gemini-search-the-web-36k-query-study)** *(2026-11)* —— 揭示双引擎查询预算差异（均值 `3.68` vs. `2.32` 次）、**`44.5%` vs. `0.0%` 的 `site:` 定向核验极化差异**（其中 `62.8%` 指向品牌官网）、Gemini 高达 `59.7%` 的 `best/top/vs` 榜单依赖度，以及无品牌词下的预训练头部品牌先验门控（中位数 `~70%` vs. `~39%`）。
2. **[100 家公开 B2B SaaS 官网 AI 搜索就绪度基准审计](https://www.innflows.com/blog/seo/state-of-b2b-saas-ai-search-readiness-100-website-study)** *(2026-11)* —— 分赛道抽样审计 100 家 SaaS 根域名：实测 `72%` 已部署有效 `/llms.txt`、`7%` 在 Cloudflare/Vercel WAF 层误封非 JS 检索请求（`403/429`），且高达 `76.3%` 缺失 `SoftwareApplication` 结构化声明（可通过开源工具 [`npx @innflows/ai-readiness-audit`](https://github.com/innflows/website-ai-readiness-audit) 在本地一键复现体检）。

---

## 十、自动化新论文追踪雷达、贡献指南与引用

### 1. 持续扩展机制：每周自动扫描雷达（`Paper Radar`）

为避免人工漏检最新顶会与预印本，本仓库内置自动化增量发现管线：
- **GitHub Actions 每周定时巡检**：[`.github/workflows/discover-papers.yml`](./.github/workflows/discover-papers.yml) 每周一自动查询 arXiv 官方接口（支持手动一键 `Run workflow`），自动剔除地理定位/地球物理等同名噪音、与现有 [`papers/geo-aeo-papers-2023-2026.csv`](./papers/geo-aeo-papers-2023-2026.csv) 去重后，自动创建或更新 `[Paper Radar]` 待审 Issue（附完整摘要、PDF 直链与 BibTeX 草稿）。
- **本地命令行随时扫描近 N 天新论文**：
  ```bash
  python3 scripts/discover_new_papers.py --days 30
  ```

### 2. 贡献指南与学术引用

欢迎提交新发表的 KDD、SIGIR、ACL、ICLR、NeurIPS、WWW、ICML 或 arXiv 相关论文与实验复现笔记（详见 [`CONTRIBUTING.md`](./CONTRIBUTING.md)）。

- **结构化表格与文献导出**：[`papers/geo-aeo-papers-2023-2026.csv`](./papers/geo-aeo-papers-2023-2026.csv) · [`papers/references.bib`](./papers/references.bib)
- **一键引用本仓库**：点击 GitHub 右上角 **"Cite this repository"**（[`CITATION.cff`](./CITATION.cff)）或署名 **Innflows Research (`https://www.innflows.com`)**。
- **开源协议**：遵循 **[CC0 1.0 Universal](./LICENSE)** 公共领域协议开放共享。

<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-12-29 07:59 JST
Source retrieval: **Complete**
New articles: **0**
Archive selections: **1** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 5020, Europe PMC 2, arXiv 0

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **1**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 35 pages; 14 capped queries; 0 failed queries.
- arXiv: 1 pages; 0 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 5022
- unique: 2516
- duplicates: 2506
- already reported: 1
- excluded publication type: 132
- missing pk evidence: 2381
- missing ai evidence: 2

Archive candidates available: 5; unvisited/unfinished windows: 1347; completed windows: 2.
Unfinished date windows are resumed on the next eligible run. API cursors are not stored across days.


## 1. [State-space models are accurate and efficient neural operators for dynamical systems.](https://europepmc.org/article/MED/41447828)

- **Selection:** Archive article (2020+ fallback)
- **Authors:** Hu Z, Daryakenari NA, Shen Q, Kawaguchi K, Karniadakis GE
- **Venue/source:** Neural networks : the official journal of the International Neural Network Society
- **Publication date:** 2025-12-19
- **DOI:** 10.1016/j.neunet.2025.108496

### Abstract-only interpretation

- **Prior limitation:** However, existing models, including recurrent neural networks (RNNs), transformers, and neural operators, face challenges such as long-time integration, long-range dependencies, chaotic dynamics, and extrapolation, to name a few.
- **Methodological contribution:** To extensively test Mamba and compare against another 11 baselines, we introduce several strict extrapolation testbeds that go beyond the standard interpolation benchmarks.
- **What becomes possible:** Not stated in the available abstract.
- **Why it matters:** Physics-informed machine learning (PIML) has emerged as a promising alternative to classical methods for predicting dynamical systems, offering faster and more generalizable solutions.

- **Relevance score:** 30/100 — PK 10, AI 10, method 10, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Physics-informed machine learning (PIML) has emerged as a promising alternative to classical methods for predicting dynamical systems, offering faster and more generalizable solutions. However, existing models, including recurrent neural networks (RNNs), transformers, and neural operators, face challenges such as long-time integration, long-range dependencies, chaotic dynamics, and extrapolation, to name a few. To this end, this paper introduces state-space models implemented in Mamba for accurate and efficient dynamical system operator learning. Mamba addresses the limitations of existing architectures by dynamically capturing long-range dependencies and enhancing computational efficiency through reparameterization techniques. To extensively test Mamba and compare against another 11 baselines, we introduce several strict extrapolation testbeds that go beyond the standard interpolation benchmarks. We demonstrate Mamba's superior performance in both interpolation and challenging extrapolation tasks. Mamba consistently ranks among the top models while maintaining the lowest computational cost and exceptional extrapolation capabilities. Moreover, we demonstrate the good performance of Mamba for a real-world application in quantitative systems pharmacology for assessing the efficacy of drugs in tumor growth under limited data scenarios. Taken together, our findings highlight Mamba…
- **PopPK/pharmacometrics terms:** quantitative systems pharmacology
- **AI/ML terms:** machine learning, scientific machine learning, physics informed
- **Method terms:** None

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

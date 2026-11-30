<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-11-30 12:05 JST
Source retrieval: **Complete**
New articles: **1**
Archive selections: **0** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 5171, Europe PMC 2, arXiv 1

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **1**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 35 pages; 16 capped queries; 0 failed queries.
- arXiv: 1 pages; 0 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 5174
- unique: 2710
- duplicates: 2464
- eligible unreported: 1
- already reported: 2
- missing pk evidence: 2545
- excluded publication type: 150
- missing ai evidence: 12


## 1. [A unified deep reinforcement learning framework for precision dosing across multiple drugs: a proof of concept.](https://europepmc.org/article/MED/43106630)

- **Selection:** New article
- **Authors:** Sánchez F, Otalvaro J, Hovd M, Yamada WM, Hernández AM, Zuluaga AF, Neely M
- **Venue/source:** Journal of pharmacokinetics and pharmacodynamics
- **Publication date:** 2026-11-28
- **DOI:** 10.1007/s10928-026-10080-5

### Abstract-only interpretation

- **Prior limitation:** However, MIPD population pharmacokinetic (popPK) models are typically drug- and population-specific, complicating their integration into unified dosing systems across multiple drugs.
- **Methodological contribution:** To address this limitation, as a proof-of-concept, we evaluated whether a single deep reinforcement learning (deep-RL) framework could learn dosing policies across multiple drug-specific popPK models and achieve target drug exposures comparable to drug-specific agents.
- **What becomes possible:** Our unified reinforcement learning framework achieved close model-based exposure-target agreement across two simulated drug-specific PK environments, supporting its potential as a scalable and flexible approach to MIPD.
- **Why it matters:** Drug exposure inter-individual variability reduces the effectiveness and safety of fixed dosing strategies and motivates the use of model-informed personalized dosing (MIPD).

- **Relevance score:** 70/100 — PK 10, AI 30, method 30, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Drug exposure inter-individual variability reduces the effectiveness and safety of fixed dosing strategies and motivates the use of model-informed personalized dosing (MIPD). However, MIPD population pharmacokinetic (popPK) models are typically drug- and population-specific, complicating their integration into unified dosing systems across multiple drugs. To address this limitation, as a proof-of-concept, we evaluated whether a single deep reinforcement learning (deep-RL) framework could learn dosing policies across multiple drug-specific popPK models and achieve target drug exposures comparable to drug-specific agents. We developed non-parametric popPK models for vancomycin and voriconazole in pediatric patients and simulated patient trajectories generated from the popPK models were used to train three deep-RL agents: a vancomycin-specific agent, a voriconazole-specific agent, and a unified agent trained across both drugs. We evaluated agent ability to find dosing that achieved set exposure targets in independent subjects from the source datasets, quantified by standard error metrics between the targets and expected Bayesian posterior exposures. For voriconazole, both the single-drug and combined agents achieved average percent exposure-target bias of 1% and - 1%, and exposure/target geometric mean ratio [GMR] 90% confidence interval [CI] of 1.01 [0.98, 1.02] and 0.99 [0.98,…
- **PopPK/pharmacometrics terms:** population pharmacokinetic, poppk, mipd
- **AI/ML terms:** reinforcement learning
- **Method terms:** framework

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

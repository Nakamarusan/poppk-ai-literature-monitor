<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2027-01-02 10:39 JST
Source retrieval: **Complete**
New articles: **0**
Archive selections: **1** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 5076, Europe PMC 12, arXiv 0

Archive-search records: Europe PMC 59

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **1**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 35 pages; 15 capped queries; 0 failed queries.
- arXiv: 1 pages; 0 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 5088
- unique: 2556
- duplicates: 2532
- excluded publication type: 129
- missing method evidence: 2
- already reported: 6
- missing pk evidence: 2413
- missing ai evidence: 6

Archive candidates available: 34; unvisited/unfinished windows: 1384; completed windows: 3.
Unfinished date windows are resumed on the next eligible run. API cursors are not stored across days.

Archive screening (per page; records can recur between queries):
- retrieved: 59
- unique: 56
- duplicates: 3
- missing method evidence: 7
- eligible unreported: 30
- excluded publication type: 15
- missing pk evidence: 1
- already reported: 3


## 1. [Hierarchical deep compartment modeling: A workflow to leverage machine learning and Bayesian inference for hierarchical pharmacometric modeling.](https://europepmc.org/article/MED/39402751)

- **Selection:** Archive article (2020+ fallback)
- **Authors:** Elmokadem A, Wiens M, Knab T, Utsey K, Callisto SP, Kirouac D
- **Venue/source:** Clinical and translational science
- **Publication date:** 2024-10-01
- **DOI:** 10.1111/cts.70045

### Abstract-only interpretation

- **Prior limitation:** However, covariate modeling within this framework can be intricate and time-consuming due to the often obscure structural relationship between covariates and PK parameters.
- **Methodological contribution:** To address these limitations, we introduce hierarchical deep compartment modeling (HDCM) as an advancement of DCM.
- **What becomes possible:** This tutorial provides a comprehensive application of the HDCM workflow using open-source Julia tools.
- **Why it matters:** Not stated in the available abstract.

- **Relevance score:** 100/100 — PK 30, AI 30, method 30, title intersection 10
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Population pharmacokinetic (PK) modeling serves as the cornerstone for understanding drug behavior within a specific population. It integrates subject covariates to elucidate the variability in PK parameters, thus enhancing predictive accuracy. However, covariate modeling within this framework can be intricate and time-consuming due to the often obscure structural relationship between covariates and PK parameters. Previous attempts, such as deep compartment modeling (DCM), aimed to streamline this process using machine learning techniques. Nonetheless, DCM fell short in assessing residual errors and interindividual variability (IIV), potentially leading to model misspecification and overfitting. Furthermore, DCM lacked the ability to quantify model uncertainty. To address these limitations, we introduce hierarchical deep compartment modeling (HDCM) as an advancement of DCM. HDCM harnesses machine learning to discern the interplay between covariates and PK parameters while simultaneously evaluating diverse levels of random effects and quantifying uncertainty through Bayesian inference. This tutorial provides a comprehensive application of the HDCM workflow using open-source Julia tools.
- **PopPK/pharmacometrics terms:** pharmacometric, population pharmacokinetic
- **AI/ML terms:** machine learning
- **Method terms:** inference, workflow, framework

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

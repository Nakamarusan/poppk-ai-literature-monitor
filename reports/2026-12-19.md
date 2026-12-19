<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-12-19 09:58 JST
Source retrieval: **Complete**
New articles: **0**
Archive selections: **1** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 5258, Europe PMC 7, arXiv 0

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **1**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 36 pages; 17 capped queries; 0 failed queries.
- arXiv: 1 pages; 0 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 5265
- unique: 2757
- duplicates: 2508
- already reported: 2
- excluded publication type: 145
- missing method evidence: 2
- missing pk evidence: 2596
- missing ai evidence: 12

Archive candidates available: 13; unvisited/unfinished windows: 1195; completed windows: 2.
Unfinished date windows are resumed on the next eligible run. API cursors are not stored across days.


## 1. [Machine learning approach for dosage individualization of azithromycin in children with community-acquired pneumonia.](https://europepmc.org/article/MED/40181615)

- **Selection:** Archive article (2020+ fallback)
- **Authors:** Tang BH, Fu SM, Tian LY, Zhang XF, Yao BF, Zhang W, Wu YE, Zhou Y, et al.
- **Venue/source:** British journal of clinical pharmacology
- **Publication date:** 2025-04-03
- **DOI:** 10.1002/bcp.70050

### Abstract-only interpretation

- **Prior limitation:** Not stated in the available abstract.
- **Methodological contribution:** The aim of this study was to evaluate the ability of machine learning (ML) to predict the AUC 0-24 of azithromycin in children with community-acquired pneumonia.
- **What becomes possible:** Conclusions ML models were established to predict the AUC 0-24 of azithromycin successfully and could be used for individual dose adjustment in children before treatment and after obtaining C 0 .
- **Why it matters:** Results The AUC 0-24 can be predicted by priori-ML model using the CatBoost algorithm with dosing regimen and two covariates as predictors (weight, alanine aminotransferase) before initial administration.

- **Relevance score:** 50/100 — PK 10, AI 30, method 10, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Aims The uncertainty about the efficacy and safety of currently used azithromycin dosing regimens in children warrants individualized therapy. The area under the plasma concentration-time curve over 24 h (AUC 0-24 ) of azithromycin correlates best with its effectiveness. The aim of this study was to evaluate the ability of machine learning (ML) to predict the AUC 0-24 of azithromycin in children with community-acquired pneumonia. Methods Various ML algorithms were used to build ML models based on simulated pharmacokinetic profiles from a published population pharmacokinetic model. A priori-ML model predicted AUC 0-24 using patients' characteristics and after the trough concentration (C 0 ) became available, a posteriori-ML model was built for improved prediction. Statistical methods and pharmacodynamic (PD) evaluation methods were used to evaluate the ML model's predictive accuracy in a real-world study. ML-optimized doses were evaluated by calculating the probability of PD target attainment in virtual trials compared with guideline-recommended doses. Results The AUC 0-24 can be predicted by priori-ML model using the CatBoost algorithm with dosing regimen and two covariates as predictors (weight, alanine aminotransferase) before initial administration. A posteriori-ML model using CatBoost algorithm was built with adding C 0 as a predictor. In real-world validation, the mean ab…
- **PopPK/pharmacometrics terms:** population pharmacokinetic
- **AI/ML terms:** machine learning
- **Method terms:** algorithm, validation

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

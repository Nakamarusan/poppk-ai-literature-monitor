<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-12-25 07:00 JST
Source retrieval: **Complete**
New articles: **0**
Archive selections: **1** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 4838, Europe PMC 2, arXiv 0

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **1**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 33 pages; 16 capped queries; 0 failed queries.
- arXiv: 1 pages; 0 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 4840
- unique: 2605
- duplicates: 2235
- excluded publication type: 141
- already reported: 1
- missing pk evidence: 2451
- missing ai evidence: 12

Archive candidates available: 8; unvisited/unfinished windows: 1290; completed windows: 2.
Unfinished date windows are resumed on the next eligible run. API cursors are not stored across days.


## 1. [An Interpretable PK-Informed Hybrid Model for Voriconazole Exposure Prediction: Roles of CYP2C19 Genotype and Inflammation.](https://europepmc.org/article/MED/42137118)

- **Selection:** Archive article (2020+ fallback)
- **Authors:** Zhou Y, Yun Y, Chen S, Liu X, Liu H, Ren J, Lu M, Ling J, et al.
- **Venue/source:** Drug design, development and therapy
- **Publication date:** 2026-05-07
- **DOI:** 10.2147/dddt.s489712

### Abstract-only interpretation

- **Prior limitation:** Existing population pharmacokinetic (PPK)-machine learning (ML) models either lack mechanistic interpretability or inadequately characterize VCZ exposure.
- **Methodological contribution:** Therefore, we propose a hybrid model embedding ML within a PPK framework to associate clinical covariates with VCZ exposure.
- **What becomes possible:** Mediation analysis demonstrated that CRP affected VCZ exposure primarily through CL/F, whereas albumin and age acted as modifiers.
- **Why it matters:** Conclusion The hybrid model improved VCZ concentration prediction versus direct ML modeling while preserving CL/F-centered mechanistic interpretability.

- **Relevance score:** 30/100 — PK 10, AI 10, method 10, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Purpose Voriconazole (VCZ) exhibits nonlinear pharmacokinetics, a narrow therapeutic window, and substantial interindividual variability. Inaccurate dosing may lead to underexposure or overexposure, causing treatment failure or toxicity. Existing population pharmacokinetic (PPK)-machine learning (ML) models either lack mechanistic interpretability or inadequately characterize VCZ exposure. Therefore, we propose a hybrid model embedding ML within a PPK framework to associate clinical covariates with VCZ exposure. Patients and methods A total of 489 inpatients receiving VCZ at the Third Affiliated Hospital of Soochow University between March 2020 and May 2024 were included. We identified candidate predictors of CL/F using dual-feature selection with Boruta and LASSO. Overlapping features were used to train four ML algorithms to estimate CL/F. The predicted CL/F values were incorporated into a steady-state PPK equation to back-calculate VCZ concentrations, followed by quadratic calibration to reduce bias. Causal mediation analysis assessed pathways from key covariates to VCZ concentration via CL/F, and Shapley Additive exPlanations (SHAP) values were used to quantify feature contributions. Results Under the PK-informed hybrid strategy, XGBoost achieved the best concentration prediction (R 2 = 0.739, MAE = 0.357, RMSE = 0.526, MAPE = 7.78%), outperforming a direct ML approach trea…
- **PopPK/pharmacometrics terms:** population pharmacokinetic
- **AI/ML terms:** machine learning
- **Method terms:** framework, validation

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

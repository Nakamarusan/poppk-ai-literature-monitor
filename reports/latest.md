<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-12-30 07:00 JST
Source retrieval: **Complete**
New articles: **2**
Archive selections: **0** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 4974, Europe PMC 3, arXiv 0

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **2**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 35 pages; 14 capped queries; 0 failed queries.
- arXiv: 1 pages; 0 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 4977
- unique: 2520
- duplicates: 2457
- already reported: 2
- excluded publication type: 136
- eligible unreported: 2
- missing pk evidence: 2375
- missing ai evidence: 5


## 1. [Machine Learning–Assisted Updating of Population Pharmacokinetic Clearance for Improved Prediction of Vancomycin Exposure in Initial Dosing Design](https://doi.org/10.1097/ftd.0000000000001558)

- **Selection:** New article
- **Authors:** Taketo Miyamoto, Yasuhiro Horita, Moeko Iida, Masato Noda, Masaya Nagamizu, Yoshinori Hisada, Masaharu Kudo, Tomoaki Hayakawa, et al.
- **Venue/source:** Therapeutic Drug Monitoring
- **Publication date:** 2026-12-29
- **DOI:** 10.1097/ftd.0000000000001558

### Abstract-only interpretation

- **Prior limitation:** Population pharmacokinetic (PopPK) models are widely used for model-informed precision dosing of vancomycin; however, prediction accuracy of initial dosing design remains limited.
- **Methodological contribution:** This hybrid approach preserves the PopPK framework and may facilitate individualized dose optimization during initial dosing.
- **What becomes possible:** ML–assisted updating of PopPK-derived clearance improved early vancomycin exposure predictions.
- **Why it matters:** The authors developed and externally validated a machine learning (ML)–assisted PopPK framework to improve early vancomycin exposure prediction during initial dosing.

- **Relevance score:** 80/100 — PK 30, AI 30, method 10, title intersection 10
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Background: Population pharmacokinetic (PopPK) models are widely used for model-informed precision dosing of vancomycin; however, prediction accuracy of initial dosing design remains limited. The authors developed and externally validated a machine learning (ML)–assisted PopPK framework to improve early vancomycin exposure prediction during initial dosing. Methods: The authors evaluated vancomycin-treated patients between April 2019 and March 2025. Candidate predictors comprised demographic and laboratory variables, concomitant medications, and a priori PopPK-derived pharmacokinetic parameters and exposure indices. After feature selection, 7 ML algorithms were evaluated. Model performance was assessed using nested cross-validation, an independent internal test, and external validation. Results: Model-building and external validation cohorts included 372 and 95 patients, respectively, using 16 development variables. Support vector regression with a radial basis function kernel showed the best overall performance for clearance prediction (nested cross-validation: root mean square error 0.713 ± 0.087, mean absolute error 0.550 ± 0.087, coefficient of determination 0.623 ± 0.078). This framework improved day 2 area under the concentration–time curve (AUC) and trough predictions over conventional approaches. SHapley Additive exPlanations analyses identified serum creatinine, body w…
- **PopPK/pharmacometrics terms:** population pharmacokinetic, poppk, model informed precision dosing
- **AI/ML terms:** machine learning
- **Method terms:** framework, optimization, validation

</details>

## 2. [Comparison of Machine Learning and Expert-Guided Approaches for Model Selection in Precision Dosing](https://doi.org/10.1097/ftd.0000000000001579)

- **Selection:** New article
- **Authors:** Jasmine H. Hughes, Wisse van Os, Jonathan D. Faldasz, Ron J. Keizer
- **Venue/source:** Therapeutic Drug Monitoring
- **Publication date:** 2026-12-29
- **DOI:** 10.1097/ftd.0000000000001579

### Abstract-only interpretation

- **Prior limitation:** However, selecting the most appropriate model for each patient remains a hurdle for effective integration into clinical decision support tools.
- **Methodological contribution:** The ML algorithm achieved a slightly lower root mean square error, whereas the E + E approach showed a reduced bias.
- **What becomes possible:** Both approaches outperformed single-model methods in terms of accuracy (54% vs.
- **Why it matters:** Model-informed precision dosing (MIPD) tailors therapy using pharmacokinetic (PK) models.

- **Relevance score:** 70/100 — PK 10, AI 30, method 30, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Background: Model-informed precision dosing (MIPD) tailors therapy using pharmacokinetic (PK) models. However, selecting the most appropriate model for each patient remains a hurdle for effective integration into clinical decision support tools. Here, 2 approaches for model selection were compared for vancomycin MIPD: a machine learning (ML) algorithm and an expert-guided evidence-plus-expertise (E + E) algorithm that balanced real-world data on model performance with the principles of successful MIPD obtained from clinical experience. Methods: A retrospective routine clinical care vancomycin data set was used to develop (N = 384,876 patients) and evaluate (N = 144,811 patients) 2 algorithms. The ML approach used a multilabel classification XGBoost model to predict which model of a shortlist of 10 popPK models would most likely adequately predict vancomycin concentrations in a given patient (within 80%–125% of the measured values). The E + E approach predefined 8 principles for model selection and combined them with model prediction error summary statistics to create a decision tree based on baseline patient characteristics. Results: Both approaches outperformed single-model methods in terms of accuracy (54% vs. 36%–52%) and mean absolute error (3.8–3.9 mg/L vs. 4.0–5.7 mg/L). The ML algorithm achieved a slightly lower root mean square error, whereas the E + E approach showed…
- **PopPK/pharmacometrics terms:** poppk, model informed precision dosing, mipd
- **AI/ML terms:** machine learning
- **Method terms:** model selection, algorithm

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

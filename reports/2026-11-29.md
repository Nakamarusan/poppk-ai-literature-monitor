<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-11-29 11:46 JST
Source retrieval: **Complete**
New articles: **0**
Archive selections: **1** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 5156, Europe PMC 1, arXiv 1

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **1**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 35 pages; 16 capped queries; 0 failed queries.
- arXiv: 1 pages; 0 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 5158
- unique: 2693
- duplicates: 2465
- already reported: 2
- missing pk evidence: 2535
- excluded publication type: 145
- missing ai evidence: 11

Archive candidates available: 26; unvisited/unfinished windows: 948; completed windows: 2.
Unfinished date windows are resumed on the next eligible run. API cursors are not stored across days.


## 1. [Predicting prolonged dalbavancin exposure using machine learning: a validated strategy for individualized redosing.](https://europepmc.org/article/MED/41369581)

- **Selection:** Archive article (2020+ fallback)
- **Authors:** Sayadi H, Gregoire M, Fromage Y, Ksentini M, Labriffe M, Monchaud C, Codde C, Faucher J-F, et al.
- **Venue/source:** Antimicrobial agents and chemotherapy
- **Publication date:** 2025-12-10
- **DOI:** 10.1128/aac.01363-25

### Abstract-only interpretation

- **Prior limitation:** Its extended half-life enables simplified regimens, but interindividual pharmacokinetic variability and pathogen MIC heterogeneity complicate dosing.
- **Methodological contribution:** We developed and externally validated machine learning (ML) models to predict whether dalbavancin plasma concentrations remain above predefined pharmacokinetic/pharmacodynamic targets after two standard 1,500 mg doses (day 1/day 8 or day 1/day 15).
- **What becomes possible:** This ML-based approach enables early individualized redosing decisions using minimal clinical inputs.
- **Why it matters:** By complementing Bayesian forecasting and reducing reliance on serial sampling, it represents a pragmatic strategy to support model-informed precision dosing of dalbavancin.

- **Relevance score:** 50/100 — PK 10, AI 30, method 10, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Dalbavancin is a long-acting lipoglycopeptide increasingly used off-label for complex Gram-positive infections requiring prolonged therapy. Its extended half-life enables simplified regimens, but interindividual pharmacokinetic variability and pathogen MIC heterogeneity complicate dosing. We developed and externally validated machine learning (ML) models to predict whether dalbavancin plasma concentrations remain above predefined pharmacokinetic/pharmacodynamic targets after two standard 1,500 mg doses (day 1/day 8 or day 1/day 15). Predictions were binary (adequate vs subtherapeutic concentration), directly reflecting the clinical decision to readminister a 1,500 mg dose. Models were trained on simulated PK profiles from a published population PK (popPK) model and evaluated in three independent settings: (i) simulated validation data sets from two alternative published popPK models, (ii) a real-world cohort from Limoges University Hospital ( n = 31), and (iii) a secondary cohort from Nantes University Hospital ( n = 7). Input features included age, body weight, creatinine clearance, MIC, and a single plasma concentration obtained before the second dose. Support vector machine models achieved high accuracy (>88%) and sensitivity (>90%) across testing sets and clinical validation cohorts. In clinical data sets, no false negatives were observed (limited by sample size), with ove…
- **PopPK/pharmacometrics terms:** poppk, model informed precision dosing
- **AI/ML terms:** machine learning
- **Method terms:** estimation, validation

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-12-31 09:00 JST
Source retrieval: **Complete**
New articles: **1**
Archive selections: **0** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 5094, Europe PMC 7

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **1**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 35 pages; 16 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 5101
- unique: 2605
- duplicates: 2496
- outside publication window: 1
- already reported: 4
- excluded publication type: 143
- missing pk evidence: 2452
- missing ai evidence: 4
- eligible unreported: 1


## 1. [From model averaging to deep learning: precision dosing of amoxicillin in intensive care](https://doi.org/10.64898/2026.12.18.775225)

- **Selection:** New article
- **Authors:** Mihaly Leiwolf, Nicolas Gregoire, Jean-Baptiste Woillard, Vincent Aranzana-Climent
- **Venue/source:** []
- **Publication date:** 2026-12-30
- **DOI:** 10.64898/2026.12.18.775225

### Abstract-only interpretation

- **Prior limitation:** Averaging and direct endpoint approaches (XGBoost, NN) had an accuracy (median absolute percentage error) of 4-20%, whereas, time series methods (LSTM, SMINN) in most cases, achieved slightly lower predictive performance, but in some instances, surpassed averaging and direct endpoint methods, especially NN.
- **Methodological contribution:** Our objective was to compare and evaluate PopPK model averaging, ML (XGBoost) and DL (neural network (NN), long short-term memory (LSTM) network, semi-mechanistically informed neural network (SMINN)) a posteriori MIPD methods on simulated data based on their capacity to predict secondary PK parameters (AUC, Cmax, Cmin…
- **What becomes possible:** SMINN's potential was demonstrated to compete with model averaging after further optimization.
- **Why it matters:** Model averaging addresses the question of model selection for model-informed precision dosing (MIPD) by combining individual predictions from multiple population pharmacokinetic (PopPK) models.

- **Relevance score:** 50/100 — PK 10, AI 30, method 10, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Model averaging addresses the question of model selection for model-informed precision dosing (MIPD) by combining individual predictions from multiple population pharmacokinetic (PopPK) models. Beyond model averaging, machine learning (ML) and deep learning (DL) methods with different levels of interpretability are increasingly explored for MIPD. Our objective was to compare and evaluate PopPK model averaging, ML (XGBoost) and DL (neural network (NN), long short-term memory (LSTM) network, semi-mechanistically informed neural network (SMINN)) a posteriori MIPD methods on simulated data based on their capacity to predict secondary PK parameters (AUC, Cmax, Cmin) for amoxicillin. Comparison of direct predictive performance is biased by the different level of complexity in the prediction tasks. Averaging and direct endpoint approaches (XGBoost, NN) had an accuracy (median absolute percentage error) of 4-20%, whereas, time series methods (LSTM, SMINN) in most cases, achieved slightly lower predictive performance, but in some instances, surpassed averaging and direct endpoint methods, especially NN. Time series methods, especially those which are ODE-based have better extrapolability and are more interpretable. In addition, SMINN can estimate primary PK parameters, and in most cases with higher accuracy and less bias compared to averaging. Although in most instances, SMINN was over…
- **PopPK/pharmacometrics terms:** population pharmacokinetic, poppk, model informed precision dosing, mipd
- **AI/ML terms:** deep learning, machine learning, neural network
- **Method terms:** optimization, model selection

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

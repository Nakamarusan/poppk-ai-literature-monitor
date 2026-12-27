<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-12-27 09:00 JST
Source retrieval: **Complete**
New articles: **1**
Archive selections: **0** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 5085, Europe PMC 1, arXiv 0

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **1**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 35 pages; 16 capped queries; 0 failed queries.
- arXiv: 1 pages; 0 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 5086
- unique: 2626
- duplicates: 2460
- excluded publication type: 166
- missing pk evidence: 2454
- missing ai evidence: 5
- eligible unreported: 1


## 1. [Parallax: Population‐Boosted Neural Amortized Inference for NLME Models](https://doi.org/10.1002/psp4.70382)

- **Selection:** New article
- **Authors:** Rahul K. Goyal, Sven Mensing, Holger Fröhlich, Sven Stodtmann
- **Venue/source:** CPT: Pharmacometrics & Systems Pharmacology
- **Publication date:** 2026-12-25
- **DOI:** 10.1002/psp4.70382

### Abstract-only interpretation

- **Prior limitation:** Not stated in the available abstract.
- **Methodological contribution:** We introduce Parallax, a population‐boosted amortized variational inference framework for NLME models that preserves accurate estimation of inter‐individual variability, residual unexplained variability, and per‐subject posterior uncertainty on rich and sparse datasets without linearization approximations or per‐subje…
- **What becomes possible:** Individual predictions showed median absolute prediction error below 5% relative to NONMEM across all datasets, with Pearson's correlations exceeding 0.99.
- **Why it matters:** The modular design of the Parallax architecture extends naturally to neural ODE and hybrid mechanistic‐neural architectures, positioning Parallax as an inference framework for next‐generation model‐informed drug development and patient care.

- **Relevance score:** 70/100 — PK 30, AI 10, method 30, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** ABSTRACT Nonlinear mixed‐effects (NLME) models are central to quantitative clinical pharmacology, yet classical estimators such as FOCE and SAEM are not well suited for structural models that incorporate high‐dimensional data, multiple biomarkers, and neural network components. We introduce Parallax, a population‐boosted amortized variational inference framework for NLME models that preserves accurate estimation of inter‐individual variability, residual unexplained variability, and per‐subject posterior uncertainty on rich and sparse datasets without linearization approximations or per‐subject iterative optimization. Two architectural innovations drive this architecture: population‐weighted residual inputs that decouple dosing history, covariate structure, and structural model from individual inference, and a whitened reparameterization that identifies the inter‐individual variability variance–covariance matrix through data rather than Kullback–Leibler divergence geometry. Parallax was validated on four population pharmacokinetic case studies spanning N = 12 healthy participants richly sampled dataset to N = 1470 oncology patients across various dose groups, indications, and nine clinical trials. Among 43 population parameters estimated across all case studies, 36 were within 10% of NONMEM estimates. Individual predictions showed median absolute prediction error below 5% relat…
- **PopPK/pharmacometrics terms:** nlme, population pharmacokinetic, nonlinear mixed effects
- **AI/ML terms:** neural network, neural ode
- **Method terms:** inference, framework, estimation, optimization, architecture

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

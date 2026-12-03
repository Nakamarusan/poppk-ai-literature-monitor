<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-12-04 06:17 JST
Source retrieval: **Complete**
New articles: **0**
Archive selections: **1** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 5175, Europe PMC 3

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **1**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 35 pages; 17 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 5178
- unique: 2778
- duplicates: 2400
- missing method evidence: 1
- already reported: 2
- missing pk evidence: 2607
- missing ai evidence: 22
- excluded publication type: 146

Archive candidates available: 23; unvisited/unfinished windows: 1005; completed windows: 2.
Unfinished date windows are resumed on the next eligible run. API cursors are not stored across days.


## 1. [Redefining Parameter Estimation and Covariate Selection via Variational Autoencoders: One Run Is All You Need.](https://europepmc.org/article/MED/41186137)

- **Selection:** Archive article (2020+ fallback)
- **Authors:** Rohleff J, Bachmann F, Nahum U, Bräm D, Steffens B, Pfister M, Koch G, Schropp J
- **Venue/source:** CPT: pharmacometrics & systems pharmacology
- **Publication date:** 2025-11-04
- **DOI:** 10.1002/psp4.70129

### Abstract-only interpretation

- **Prior limitation:** Manual selection and repeated model fitting across covariate combinations are no longer required.
- **Methodological contribution:** This research combines the strengths of both approaches by introducing a VAE framework specifically designed for NLME modeling.
- **What becomes possible:** This enables the simultaneous evaluation of all potential covariate-parameter combinations, thereby allowing for automated and joint estimation of population parameters and covariate selection within a single run.
- **Why it matters:** As such, the presented approach facilitates automated model development, advancing PMX and its applications in model-informed drug development.

- **Relevance score:** 50/100 — PK 10, AI 10, method 30, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Generative Artificial Intelligence (AI) frameworks, such as Variational Autoencoders (VAEs), have proven powerful in learning structured representations from complex, high-dimensional data. In pharmacometrics (PMX), nonlinear mixed effects (NLME) modeling is widely used to capture inter-individual variability and link covariates to characterize parameters with the goal of informing key decisions in drug research and development. This research combines the strengths of both approaches by introducing a VAE framework specifically designed for NLME modeling. The proposed method integrates the flexibility of generative AI with the interpretability and robustness of mechanism-based PMX modeling. To advance covariate selection in PMX, we replace the Evidence Lower Bound objective in VAEs with an objective function based on the corrected Bayesian information criterion. This enables the simultaneous evaluation of all potential covariate-parameter combinations, thereby allowing for automated and joint estimation of population parameters and covariate selection within a single run. Manual selection and repeated model fitting across covariate combinations are no longer required. We demonstrate the effectiveness of this combined AI-PMX approach with two representative cases. As the first generative AI-based optimization method for NLME modeling, the VAE achieves high-quality results in a s…
- **PopPK/pharmacometrics terms:** pharmacometrics, nonlinear mixed effects, nlme
- **AI/ML terms:** artificial intelligence
- **Method terms:** estimation, covariate selection, framework, optimization, model development, automated

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

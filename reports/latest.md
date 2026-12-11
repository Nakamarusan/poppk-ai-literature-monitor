<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-12-11 20:20 JST
Source retrieval: **Complete**
New articles: **3**
Archive selections: **0** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 5253, Europe PMC 4, arXiv 0

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **3**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 36 pages; 17 capped queries; 0 failed queries.
- arXiv: 1 pages; 0 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 5257
- unique: 2765
- duplicates: 2492
- eligible unreported: 3
- already reported: 1
- excluded publication type: 167
- missing method evidence: 1
- missing pk evidence: 2574
- missing ai evidence: 19


## 1. [Artificial intelligence, quantitative systems pharmacology, and digital twins in clinical-trial transformation: current evidence, emerging applications, and regulatory challenges](https://doi.org/10.3389/fdgth.2026.1914338)

- **Selection:** New article
- **Authors:** Mohammad Ishaq Geer, Annas Rayees, Shafiya Bashir, Reyaz Hassan Mir
- **Venue/source:** Frontiers in Digital Health
- **Publication date:** 2026-12-10
- **DOI:** 10.3389/fdgth.2026.1914338

### Abstract-only interpretation

- **Prior limitation:** Large-scale clinical implementation of fully integrated AI–QSP–digital twin frameworks remains limited, and most integrated studies reported to date are computational, retrospective, or proof-of-concept investigations.
- **Methodological contribution:** The convergence of artificial intelligence (AI), quantitative systems pharmacology (QSP), and digital twin technologies offers an emerging framework for supporting model-informed drug development and clinical-trial optimization.
- **What becomes possible:** QSP provides a mechanistic approach for integrating pharmacokinetic, pharmacodynamic, and disease-system information, while AI can facilitate data analysis, parameter estimation, and predictive modeling.
- **Why it matters:** Together, these approaches have potential applications in virtual population generation, dose optimization, patient stratification, trial simulation, and model-informed decision-making in clinical development.

- **Relevance score:** 80/100 — PK 30, AI 30, method 10, title intersection 10
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** The convergence of artificial intelligence (AI), quantitative systems pharmacology (QSP), and digital twin technologies offers an emerging framework for supporting model-informed drug development and clinical-trial optimization. QSP provides a mechanistic approach for integrating pharmacokinetic, pharmacodynamic, and disease-system information, while AI can facilitate data analysis, parameter estimation, and predictive modeling. Digital twins extend these capabilities by enabling patient-specific or cohort-level computational representations that may be updated using longitudinal clinical and physiological data. Together, these approaches have potential applications in virtual population generation, dose optimization, patient stratification, trial simulation, and model-informed decision-making in clinical development. However, the degree of integration, validation, and clinical implementation varies considerably across applications. Large-scale clinical implementation of fully integrated AI–QSP–digital twin frameworks remains limited, and most integrated studies reported to date are computational, retrospective, or proof-of-concept investigations. Evidence supporting individual components is more established in selected modeling and clinical-development contexts than evidence supporting fully integrated AI–QSP–digital twin frameworks. In this narrative review, we examine the c…
- **PopPK/pharmacometrics terms:** quantitative systems pharmacology, qsp
- **AI/ML terms:** artificial intelligence
- **Method terms:** framework, estimation, optimization, validation

</details>

## 2. [From Data Exploration to Model Refinement: Exploiting Large Language Model Reasoning Capability for Automatic Population PK Model-Building.](https://europepmc.org/article/MED/43161239)

- **Selection:** New article
- **Authors:** Gaiffi I, Cella G, Blindu AS, Tosca EM, Magni P
- **Venue/source:** CPT: pharmacometrics & systems pharmacology
- **Publication date:** 2026-12-01
- **DOI:** 10.1002/psp4.70381

### Abstract-only interpretation

- **Prior limitation:** However, their use in pharmacometrics remains limited.
- **Methodological contribution:** This work proposes a GPT-based framework for the automatic building of non-linear mixed-effect population pharmacokinetic (NLME popPK) model and covariate selection, designed to emulate the pharmacometrician's reasoning.
- **What becomes possible:** Overall, the proposed framework demonstrates that LLMs can support NLME popPK model development and covariate selection.
- **Why it matters:** Not stated in the available abstract.

- **Relevance score:** 50/100 — PK 10, AI 30, method 10, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Large Language Models (LLMs) are artificial intelligence systems designed to process and generate natural language. Because of their ability to emulate reasoning-like behaviors, they are increasingly applied to biomedical research. However, their use in pharmacometrics remains limited. This work proposes a GPT-based framework for the automatic building of non-linear mixed-effect population pharmacokinetic (NLME popPK) model and covariate selection, designed to emulate the pharmacometrician's reasoning. The framework integrates GPT-based reasoning modules for data exploration, model generation and refinement, with R-based model execution through the nlmixr2 package. First, a GPT-based data inspector generates a structured dataset description. Based on it a GPT-based model generator proposes an initial candidate model and produces executable nlmixr2 code. After model identification in R, a GPT-based model refinement suggester interprets diagnostic outputs and proposes modifications, iteratively generating new candidate models. Models are ranked across iterations based on BIC, and the loop is repeated until predefined stopping criteria. Additionally, a GPT-based error-correction module is activated when model execution fails. This framework was evaluated on four case studies, including two simulated datasets (warfarin and a model with Michaelis-Menten elimination) and two real-wo…
- **PopPK/pharmacometrics terms:** population pharmacokinetic, poppk, pharmacometrics, pharmacometric, nlme
- **AI/ML terms:** large language model, artificial intelligence
- **Method terms:** framework, covariate selection, model development, workflow

</details>

## 3. [Predictive modeling of clinical immunogenicity in the early stages of drug development.](https://europepmc.org/article/MED/43162156)

- **Selection:** New article
- **Authors:** Gupta V, Richardson S, Joseph S, Sermadiras I, Neumann D, Piper S, Heather A, Lloyd C, et al.
- **Venue/source:** mAbs
- **Publication date:** 2026-12-09
- **DOI:** 10.1080/19420862.2026.2769699

### Abstract-only interpretation

- **Prior limitation:** When the multiscale model was applied to benralizumab and bococizumab, it also overpredicted ADA incidence, although calibration reduced this bias.
- **Methodological contribution:** In parallel, we developed a minimal QSP model of ADA formation and its pharmacokinetic (PK) consequences and compared it with an established multiscale model.
- **What becomes possible:** Overall, neither approach achieved high predictive accuracy for clinical ADA outcomes.
- **Why it matters:** These methods are therefore best viewed as decision-support tools for immunogenicity risk assessment and study design, rather than standalone predictors of clinical outcomes.

- **Relevance score:** 30/100 — PK 10, AI 10, method 10, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Immunogenicity of biological therapeutics can reduce exposure, compromise efficacy, and increase safety risk. We assessed early-stage prediction of clinical immunogenicity using two complementary approaches: machine learning (ML) and quantitative systems pharmacology (QSP). For ML, we curated a dataset of 262 antibody therapeutics with reported clinical anti-drug antibody (ADA) incidence and engineered features spanning protein sequence descriptors, protein language model embeddings, predicted T-cell epitope content, product attributes, treatment regimens, and patient factors. Under cross-validation, performance was modest and did not improve with high-dimensional features or embeddings. The best model achieved 78% accuracy (53% precision), only slightly above a single-feature epitope content baseline, indicating that prediction was driven by epitope-related factors. In parallel, we developed a minimal QSP model of ADA formation and its pharmacokinetic (PK) consequences and compared it with an established multiscale model. The minimal model consistently overpredicted ADA incidence and exaggerated PK effects. When the multiscale model was applied to benralizumab and bococizumab, it also overpredicted ADA incidence, although calibration reduced this bias. Despite quantitative overprediction, the model preserved qualitative trends and relative ranking across doses and compounds.…
- **PopPK/pharmacometrics terms:** quantitative systems pharmacology, qsp
- **AI/ML terms:** machine learning
- **Method terms:** validation

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

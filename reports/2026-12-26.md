<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-12-26 07:11 JST
Source retrieval: **Complete**
New articles: **0**
Archive selections: **1** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 5090, Europe PMC 2, arXiv 0

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **1**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 35 pages; 16 capped queries; 0 failed queries.
- arXiv: 1 pages; 0 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 5092
- unique: 2652
- duplicates: 2440
- excluded publication type: 152
- missing pk evidence: 2489
- missing ai evidence: 11

Archive candidates available: 7; unvisited/unfinished windows: 1309; completed windows: 2.
Unfinished date windows are resumed on the next eligible run. API cursors are not stored across days.


## 1. [One model to rule them all: Unification of voltage-gated potassium channel models via deep non-linear mixed effects modelling.](https://europepmc.org/article/MED/42044162)

- **Selection:** Archive article (2020+ fallback)
- **Authors:** Linkevicius D, Chadwick A, Stefan MI, Sterratt DC
- **Venue/source:** PLoS computational biology
- **Publication date:** 2026-04-27
- **DOI:** 10.1371/journal.pcbi.1013078

### Abstract-only interpretation

- **Prior limitation:** However, the construction of Hodgkin-Huxley-like (HH-like) models is generally complex and time consuming due to the number of parameters, their tuning and having to choose functional forms to model gating.
- **Methodological contribution:** Not stated in the available abstract.
- **What becomes possible:** Future work could include even more ion channels types within the scope of our unified model.
- **Why it matters:** Not stated in the available abstract.

- **Relevance score:** 30/100 — PK 10, AI 10, method 10, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Ion channels are essential for signal processing and propagation in neural cells. Voltage-gated ion channels permeable to potassium (K v ) form one of the most prominent channel families. Techniques used to model the voltage-dependent gating of K v channels date back to Hodgkin and Huxley (1952). Different K v types can display radically different kinetic properties, requiring different mathematical models. However, the construction of Hodgkin-Huxley-like (HH-like) models is generally complex and time consuming due to the number of parameters, their tuning and having to choose functional forms to model gating. In addition to the between-K v type heterogeneity, there can be significant within-K v type kinetic heterogeneity between different cells with genetically identical channels. Since HH-like models do not account for such variability, extensions to it are necessary. We use scientific machine learning (SciML), the integration of machine learning methodologies with existing scientific models, and non-linear mixed effects (NLME) modelling to bypass the limitations of HH-like modelling. NLME is a modelling methodology that takes into account both within- and between-subject variability. These tools allowed us to complement the HH-like modelling and construct a unified SciML HH-like model that fits the recordings from 20 different K v types. The unified SciML HH-like model prod…
- **PopPK/pharmacometrics terms:** nlme
- **AI/ML terms:** machine learning, scientific machine learning
- **Method terms:** methodology, optimization

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

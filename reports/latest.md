<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-12-10 19:06 JST
Source retrieval: **Complete**
New articles: **0**
Archive selections: **1** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 5228, Europe PMC 2, arXiv 0

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **1**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 35 pages; 16 capped queries; 0 failed queries.
- arXiv: 1 pages; 0 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 5230
- unique: 2727
- duplicates: 2503
- already reported: 1
- excluded publication type: 159
- missing method evidence: 1
- missing pk evidence: 2552
- missing ai evidence: 14

Archive candidates available: 18; unvisited/unfinished windows: 1100; completed windows: 2.
Unfinished date windows are resumed on the next eligible run. API cursors are not stored across days.


## 1. [Integrating Pharmacokinetics and Quantitative Systems Pharmacology Approaches in Generative Drug Design.](https://europepmc.org/article/MED/40343729)

- **Selection:** Archive article (2020+ fallback)
- **Authors:** van den Maagdenberg HW, de Mol van Otterloo J, van Hasselt JGC, van der Graaf PH, van Westen GJP
- **Venue/source:** Journal of chemical information and modeling
- **Publication date:** 2025-05-09
- **DOI:** 10.1021/acs.jcim.5c00107

### Abstract-only interpretation

- **Prior limitation:** Not stated in the available abstract.
- **Methodological contribution:** Here we integrate PK property predictions in DrugEx, a generative drug design framework and we explore the generated compounds' PD through simulations with a quantitative systems pharmacology (QSP) model.
- **What becomes possible:** We demonstrated the use of the QSP model by simulating the effect of a broad range of compound properties on the predicted tumor volume.
- **Why it matters:** In conclusion, our proposed integrated workflow incorporating affinity predictions with PKPD may provide a template for the next generation of advanced generative computational drug design.

- **Relevance score:** 50/100 — PK 30, AI 10, method 10, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Integrated understanding of pharmacokinetics (PK) and pharmacodynamics (PD) is a key aspect of successful drug discovery. Yet in generative computational drug design, the focus often lies on optimizing potency. Here we integrate PK property predictions in DrugEx, a generative drug design framework and we explore the generated compounds' PD through simulations with a quantitative systems pharmacology (QSP) model. Quantitative structure-property relationship models were developed to predict molecule PK (clearance, volume of distribution and unbound fraction) and affinity for the Adenosine A 2A R receptor (A 2A R), a drug target in immuno-oncology. These models were used to score compounds in a reinforcement learning framework to generate molecules with a specific PK profile and high affinity for the A 2A R. We predicted the expected tumor growth inhibition profiles using the QSP model for selected candidate molecules with varying PK and affinity profiles. We show that optimizing affinity to the A 2A R, while minimizing or maximizing a PK property, shifts the type of molecular scaffolds that are generated. The difference in physicochemical properties of the compounds with different predicted PK parameters was found to correspond with the differences observed in the PK data set. We demonstrated the use of the QSP model by simulating the effect of a broad range of compound properti…
- **PopPK/pharmacometrics terms:** quantitative systems pharmacology, qsp
- **AI/ML terms:** reinforcement learning
- **Method terms:** framework, workflow

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

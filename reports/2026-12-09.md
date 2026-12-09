<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-12-09 15:20 JST
Source retrieval: **Complete**
New articles: **1**
Archive selections: **0** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 5217, Europe PMC 3, arXiv 0

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **1**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 35 pages; 16 capped queries; 0 failed queries.
- arXiv: 1 pages; 0 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 5220
- unique: 2742
- duplicates: 2478
- eligible unreported: 1
- excluded publication type: 142
- missing method evidence: 1
- missing pk evidence: 2580
- missing ai evidence: 18


## 1. [Feature-space Gaussian noise augmentation improves therapeutic peptide identification with XGBoost.](https://europepmc.org/article/MED/43147435)

- **Selection:** New article
- **Authors:** Peng S, Yang Y, Li J, Wang M, Lv Z
- **Venue/source:** Journal of computer-aided molecular design
- **Publication date:** 2026-12-07
- **DOI:** 10.1007/s10822-026-00992-2

### Abstract-only interpretation

- **Prior limitation:** Not stated in the available abstract.
- **Methodological contribution:** In this study, we propose iTP-AGN-XGB, a method for identifying therapeutic peptides that integrates feature-space Gaussian noise augmentation with XGBoost.
- **What becomes possible:** Overall, this study provides a simple yet effective computational framework for therapeutic peptide identification and demonstrates the potential of feature-space augmentation for high-dimensional biological sequence classification tasks.
- **Why it matters:** This method extracts eight types of handcrafted sequence descriptors from peptide sequences and constructs fused feature representations.

- **Relevance score:** 30/100 — PK 10, AI 10, method 10, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Therapeutic peptides have emerged as promising drug candidates owing to their favorable biological activities and high target specificity. As more peptide sequence data become available, machine learning-based methods have become important computational tools for the rapid screening and identification of therapeutic peptides. In this study, we propose iTP-AGN-XGB, a method for identifying therapeutic peptides that integrates feature-space Gaussian noise augmentation with XGBoost. This method extracts eight types of handcrafted sequence descriptors from peptide sequences and constructs fused feature representations. It generates augmented training samples by additive Gaussian noise (AGN) in feature space and uses XGBoost for classification. Furthermore, soft-voting ensembles of different sizes were constructed to assess the additional benefit of combining prediction probabilities. Experimental results show that the mean values of all eight evaluation metrics across tasks are higher for the AGN-augmented model than for the unaugmented model, with MCC increasing from 0.696 to 0.749 and ROC-AUC increasing from 0.877 to 0.911. AGN augmentation yielded larger average performance gains than those obtained by expanding the soft-voting ensemble, with the single XGBoost model trained with AGN-augmented features achieving the best performance among all configurations examined. Among the…
- **PopPK/pharmacometrics terms:** qsp
- **AI/ML terms:** machine learning
- **Method terms:** framework

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

<!-- poppk-ai-selection -->

# PopPK × AI Methodology Literature Report

Run time: 2026-12-08 16:22 JST
Source retrieval: **Complete**
New articles: **0**
Archive selections: **1** (unreported papers published since 2020)

Evidence basis: titles and abstracts are used for screening; all interpretations use the abstract only. Full text is not fetched.

Source counts and warnings describe this run. Daily selections are retained when a later retry refreshes the report status.

Recent-search records: Crossref 5206, Europe PMC 2, arXiv 0

## Selection and search coverage

Selection outcome: **selected**
Papers selected in this run: **1**
Retrieval success does not mean that a paper was selected or that all literature was searched.

- Europe PMC: 1 pages; 0 capped queries; 0 failed queries.
- Crossref: 35 pages; 16 capped queries; 0 failed queries.
- arXiv: 1 pages; 0 capped queries; 0 failed queries.

Recent screening (one exclusion reason per unique record):
- retrieved: 5208
- unique: 2780
- duplicates: 2428
- excluded publication type: 139
- missing method evidence: 1
- missing pk evidence: 2624
- missing ai evidence: 16

Archive candidates available: 19; unvisited/unfinished windows: 1081; completed windows: 2.
Unfinished date windows are resumed on the next eligible run. API cursors are not stored across days.


## 1. [Leveraging large language models in pharmacometrics: evaluation of NONMEM output interpretation and simulation capabilities.](https://europepmc.org/article/MED/40464844)

- **Selection:** Archive article (2020+ fallback)
- **Authors:** Cha HJ, Choe K, Shin E, Ramanathan M, Han S
- **Venue/source:** Journal of pharmacokinetics and pharmacodynamics
- **Publication date:** 2025-06-04
- **DOI:** 10.1007/s10928-025-09982-7

### Abstract-only interpretation

- **Prior limitation:** ChatGPT demonstrated simulation capabilities but revealed limitations with complex PK/PD models.
- **Methodological contribution:** This study investigated the performance of LLM for generating structure diagrams, publication-ready tables, analysis reports, and conducting simulations using output files from pharmacometrics models.
- **What becomes possible:** Not stated in the available abstract.
- **Why it matters:** LLMs have the potential to enhance key pharmacometrics modeling tasks.

- **Relevance score:** 50/100 — PK 30, AI 10, method 10, title intersection 0
- **Summary method:** Abstract-only extractive summary

<details>
<summary>Abstract and screening evidence</summary>

- **Abstract:** Advancements in large language models (LLMs) have suggested their potential utility for diverse pharmacometrics tasks. This study investigated the performance of LLM for generating structure diagrams, publication-ready tables, analysis reports, and conducting simulations using output files from pharmacometrics models. Forty-four NONMEM output files were obtained from the GitHub software repository. The performance of Claude 3.5 Sonnet (Claude) and ChatGPT 4o was compared with two other candidate LLMs: Gemini 1.5 Pro and Llama 3.2. Prompt engineering was conducted for Claude for pharmacometrics tasks such as generating model structure diagrams, parameter tables, and analysis reports. Simulations were conducted using ChatGPT. Claude Artifacts was used to visualize model structure diagrams, parameter tables, and analysis reports. A web-based R Shiny application was implemented to provide an accessible interface for automating pharmacometric model structure diagrams, parameter tables, and analysis reports tasks. Claude was selected for investigation following performance comparisons with ChatGPT 4o, Gemini 1.5 Pro, and Llama on model structure diagram and parameter table generation tasks. Claude successfully generated the model structure diagrams for 40 (90.9%) of the 44 NONMEM output files with the initial prompts, and the remaining were resolved with an additional prompt. Claude…
- **PopPK/pharmacometrics terms:** pharmacometrics, pharmacometric
- **AI/ML terms:** llm
- **Method terms:** software

</details>

---
The relevance score measures topical and methodological alignment, not scientific quality, validity, or clinical utility.

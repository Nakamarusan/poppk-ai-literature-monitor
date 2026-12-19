# PopPK × AI Literature Monitor

This repository is a vibe-coded proof of concept for automated literature monitoring.

## Watch the overview

[![Watch the 45-second illustrated overview: two medicine characters in white lab coats introduce the PopPK × AI Methodology Atlas](docs/media/atlas-explainer-poster.jpg)](https://nakamarusan.github.io/poppk-ai-literature-monitor/explainer.html)

**[Play the video](https://nakamarusan.github.io/poppk-ai-literature-monitor/explainer.html)** · [MP4](https://nakamarusan.github.io/poppk-ai-literature-monitor/media/atlas-explainer.mp4) · [English transcript](docs/media/transcript.md)

A 45-second illustrated walkthrough with English captions. The left capsule speaks in a low, measured male voice; the right tablet answers in a bright female voice. Both are stock synthetic voices, not imitations of real people. Click the thumbnail to open the video player. [Production and source notes](docs/media/README.md).

## What it does

The monitor aims to start searching at 07:00 JST each day. It searches Europe PMC, Crossref, and optionally arXiv for methodology papers connecting population pharmacokinetics, pharmacometrics, and AI or machine learning. When there is no new eligible paper, the monitor tries to select one previously unreported, abstract-bearing paper published in 2020 or later.

Titles and abstracts support screening and the 0–100 relevance score. Interpretations use the available abstract only; the program does not fetch or analyze full text. New selections require an available abstract and an in-range publication date. The score measures scope alignment, not scientific quality, validity, novelty, or clinical usefulness.

For each selection, the workflow writes a report in `reports/`, updates `data/articles.json`, queues a GitHub Issue, and rebuilds `docs/articles.json`. After a successful monitor run on `main`, a separate `workflow_run` deployment checks out the latest `main` and publishes `docs/`, including commits made with `GITHUB_TOKEN`.

## Timing and retries

GitHub can deliver scheduled events hours late. `monitor-clock.yml` checks the runner's Japan time and the saved delivery state at minute 43 of each hour, with an extra check scheduled for 07:20 JST. These checks do not search literature or publish the site. A check arriving between 06:00 and 06:58 waits until 06:58 before starting the monitor through `workflow_dispatch`. A later check starts the monitor immediately if a scan is due.

The monitor syncs `main`, runs its tests and checks the date and delivery state again. It waits until 07:00 if ready early. If the first check or runner arrives late, the search starts as soon as possible. The dashboard shows the actual start of the most recent scan in JST. Results and notifications follow after retrieval.

The clock uses the repository's built-in `GITHUB_TOKEN` with `actions: write` to start the monitor. Manual runs remain available under **Daily PopPK × AI literature monitor**. Leave `scheduled_date` blank to run immediately, independently of the automated schedule.

## Recovery and empty days

Archive retrieval uses publication dates rather than registration dates. `src/archive.py` retains eligible candidates and unfinished source/query/date partitions in `state/archive.json`. API pagination follows cursors within each bounded session. Full date partitions are split and resumed instead of repeatedly requesting the same first page. Cross-run coverage uses date partitions rather than depending on a provider's cursor lifetime. Completed archive coverage is periodically rechecked when the candidate queue is empty, to pick up later metadata improvements.

Retrieval success, paper selection, and notification delivery are separate states. After a successful search and paper delivery with no pending notices, subsequent checks skip the day. Otherwise, the next eligible check can start one retry at least 20 minutes after the first scan on the same JST date. An empty day produces one status Issue with screening counts and search coverage. A failed Issue request stays in a durable outbox for retry.

Default archive refill limits are eight requests, two pages per date window, 200 records per page, and an approximately eight-minute budget between request starts. Pending windows and eligible cached candidates are retained for later runs. API limits, missing abstracts, and keyword screening mean that one eligible paper per day cannot be guaranteed. Optional arXiv errors remain internal.

**[Open the dashboard](https://nakamarusan.github.io/poppk-ai-literature-monitor/)** · **[Check the latest run](https://nakamarusan.github.io/poppk-ai-literature-monitor/run-status.html)** · [Program and selection methods](https://nakamarusan.github.io/poppk-ai-literature-monitor/method.html)

The interface uses system typography, readable spacing, light/dark support, and optional geometric motion. All graphics are original; no third-party product imagery or brand assets are embedded.

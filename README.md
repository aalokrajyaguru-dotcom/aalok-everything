# The Reading Ledger

A source-led, chronological index of public work **by and featuring** 20 investors, thinkers, researchers and writers. Curated by Aalok Rajyaguru.

**Live site:** https://aalokrajyaguru-dotcom.github.io/aalok-everything/

## Editorial principles
- Link to the original publisher, author, platform or legitimate purchase page.
- Record a date only when a credible source supports it; distinguish publication date from event/recording date.
- Label access honestly (for example: free, registration, paywalled, purchase, unavailable, or not checked).
- Do not upload or mirror copyrighted books, articles, newsletters, audio or video. Host copies only when public-domain status or an applicable open licence is established.
- Treat automated discoveries as leads. A human must verify title, person, date, original URL, format and access before an item enters `data/entries.json`.
- Coverage is necessarily incomplete; never imply that an empty timeline means no work exists.

## People
The initial directory covers Charlie Munger, Warren Buffett, Michael Mauboussin, Aswath Damodaran, Samir Arora, Rajeev Thakkar, Sunil Singhania, Daniel Kahneman, Robert Shiller, Sanjay Bakshi, Nassim Nicholas Taleb, Robert Cialdini, Tim Urban, Devina Mehra, Nick Sleep, Benjamin Graham, Seth Klarman, Ramesh Damani, Shane Parrish and Nate Silver.

## Repository layout
- `index.html` — responsive searchable website.
- `data/people.json` — directory and profile descriptors.
- `data/entries.json` — human-verified archive records.
- `data/sources.json` — curated RSS/Atom feeds to monitor.
- `data/review-queue.json` — automated discoveries awaiting review.
- `scripts/discover.py` — RSS/Atom metadata collector; never auto-publishes.
- `.github/workflows/daily-discovery.yml` — scheduled workflow.

## Daily discovery
GitHub Actions is scheduled for **13:00 UTC / 18:30 IST**. GitHub may delay scheduled jobs, and the workflow only scans feeds explicitly listed in `data/sources.json`; it cannot comprehensively crawl the entire internet. Add source feeds only after checking their ownership, relevance and stability. Candidates are deduplicated by URL and placed in the review queue. Verify them before adding records to `entries.json`.

To run manually: GitHub → Actions → Daily archive discovery → Run workflow.

## Archive record shape
```json
{
  "id": "stable-id",
  "title": "Original title",
  "people": ["warren-buffett"],
  "creator": "Warren Buffett",
  "date": "1998-02-01",
  "date_type": "publication",
  "format": "Interview",
  "url": "https://example.org/original-item",
  "access": "free",
  "description": "Short factual description.",
  "sources": ["https://example.org/source-confirming-date-and-title"],
  "verified": true
}
```

## Enable GitHub Pages
In the repository: **Settings → Pages → Build and deployment → Deploy from a branch → main → /(root) → Save**. The public site should then be available at the Live site URL above. First deployment can take a few minutes.

## Notifications
Enable repository **Watch → Custom → Actions** (or Actions notifications) in GitHub to receive workflow-related notifications where supported. A scheduled workflow is not a guarantee of a daily email; GitHub controls notification delivery.

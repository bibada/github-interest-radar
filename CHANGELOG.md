# Changelog

## 0.2.0 — 2026-12-30

### Interactive reports and publishing

- Added eight HTML interface languages with browser language detection, a persistent selector, localized numbers, dates and metadata-based selection reasons.
- Preserved original project descriptions and custom collection labels; CLI messages and Markdown digests remain Chinese.
- Added a static online digest and a separate clearly labeled demo. Neither page requests a visitor token or performs new API searches.
- Added a Pages workflow and a reusable publishing job after successful weekly collection.
- Added six checks for language pack completeness, placeholders, site outputs and live/demo isolation, bringing the test suite to 24.
- Kept downloaded HTML reports self-contained, with no external scripts or translation service.

### Documentation and community

- English project homepage with eight linked introductions: English, Simplified Chinese, Japanese, French, Spanish, German, Brazilian Portuguese and Korean.
- Preserved the full Chinese setup and troubleshooting guide.
- Added direct links to real and demo digests, a ZIP download and workflow status badges.
- Added contribution guidance, issue forms and a pull request template.
- Distinguished the eight-language HTML interface from the still-Chinese CLI messages and Markdown digests.

## 0.1.0 — 2026-12-30

### Available features

- Interest-based GitHub repository discovery with configurable filters.
- Cross-topic deduplication and balanced selection.
- Markdown, HTML and JSON digests with source links and selection reasons.
- Browser-local favorites and a clearly labeled offline demo.
- Historical Star comparisons with explicit observation intervals.
- Scheduled GitHub Actions collection and automatic report commits.
- UTF-8 console output on Windows, including a regression test for Western code pages.

### Validation

- Eighteen automated tests; Windows and Ubuntu, Python 3.11 and 3.14.
- First live run: 83 unique candidates, 10 recommendations, no collection warnings.

See [the validation record](docs/VALIDATION.md) for evidence and environment limits. This file records source changes; it does not imply a GitHub Release or version tag has been published.

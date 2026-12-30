# GitHub Interest Radar

**Turn your interests into your next GitHub discovery.**

[English](README.md) · [简体中文](docs/README.zh-CN.md) · [日本語](docs/README.ja.md) · [Français](docs/README.fr.md) · [Español](docs/README.es.md) · [Deutsch](docs/README.de.md) · [Português (Brasil)](docs/README.pt-BR.md) · [한국어](docs/README.ko.md)

[![Tests](https://github.com/bibada/github-interest-radar/actions/workflows/ci.yml/badge.svg)](https://github.com/bibada/github-interest-radar/actions/workflows/ci.yml)
[![Weekly digest](https://github.com/bibada/github-interest-radar/actions/workflows/weekly.yml/badge.svg)](https://github.com/bibada/github-interest-radar/actions/workflows/weekly.yml)
[![Interactive report](https://github.com/bibada/github-interest-radar/actions/workflows/pages.yml/badge.svg)](https://github.com/bibada/github-interest-radar/actions/workflows/pages.yml)

Discover active GitHub projects matching your interests and turn them into a weekly digest in **Markdown, HTML and JSON**. Run this small Python tool locally, or let GitHub Actions collect and commit a new digest every week.

**Python 3.11+ · No third-party runtime dependencies · Windows, macOS and Linux · MIT**

[Open the interactive digest](https://bibada.github.io/github-interest-radar/) · [Try the online demo](https://bibada.github.io/github-interest-radar/demo.html) · [Read the Markdown digest](reports/latest.md) · [Download the project](https://github.com/bibada/github-interest-radar/archive/refs/heads/main.zip) · [Report an issue](https://github.com/bibada/github-interest-radar/issues/new/choose)

## Why use it?

| Follow your interests | Understand each recommendation | Keep a useful record |
| --- | --- | --- |
| Choose topics, keywords, programming languages and activity thresholds. | Every entry links to its source and explains why it was selected. | Archive readable digests and compare actual Star observations over time. |

- **Balanced discovery:** deduplicate across topics and select in rounds so one topic cannot fill the entire digest.
- **A report you can explore:** search, filter by interest and save favorites in the HTML report.
- **Eight interface languages:** switch English, Chinese, Japanese, French, Spanish, German, Brazilian Portuguese and Korean without reloading the data.
- **Honest history:** the first run shows no Star delta; later runs label the actual observation interval.
- **A weekly routine:** an included Actions workflow collects data and commits reports in your repository.
- **An offline first look:** try a clearly labeled demo without a token or network access.

## Try it in three commands

Install Python 3.11+ and Git, then:

```console
git clone https://github.com/bibada/github-interest-radar.git
cd github-interest-radar
python radar.py --demo --open
```

Downloaded the ZIP? Extract it, open a terminal in the project folder and run the last command. Windows users can double-click `demo.bat`.

The demo uses synthetic Star counts, dates and repository IDs; links point to real projects. It writes to `demo-output/` and keeps production history separate.

**Documentation and the interactive HTML report are available in eight languages.** Use the language selector at the top of the report; the browser remembers your choice when storage is available. Recommendation explanations, dates and numbers follow the selected language. Repository descriptions, custom titles and custom topic names retain their original text. CLI messages and Markdown digests currently remain in Chinese.

The [live page](https://bibada.github.io/github-interest-radar/) displays the latest recorded capture, with its timestamp. The [demo page](https://bibada.github.io/github-interest-radar/demo.html) uses explicitly labeled synthetic data. Both run entirely in the browser and require no visitor token. They do not start new GitHub API searches from the page. See [online demo and publishing](docs/ONLINE.md).

## Generate your own digest

Edit the existing `config.json`, then run:

```console
python radar.py --open
```

Use this full configuration, or edit the corresponding fields in the existing file:

```json
{
  "title": "My GitHub interest digest",
  "interests": [
    {"name": "AI tools", "query": "topic:ai"},
    {"name": "Developer tools", "query": "topic:developer-tools"},
    {"name": "Automation", "query": "topic:automation"}
  ],
  "language": "",
  "min_stars": 100,
  "active_days": 90,
  "max_items": 10,
  "candidates_per_interest": 30,
  "exclude_seen": false,
  "exclude_repos": []
}
```

`language` filters a repository's primary programming language, such as `Python`; it does not select a report translation. Use `exclude_seen: true` to skip previously featured projects.

Temporary overrides:

```console
python radar.py --topic topic:python --topic topic:cli --language Python --limit 10
python radar.py --exclude-seen
```

## What you get

| Output | Use |
| --- | --- |
| `reports/latest.md` | Read the latest digest directly on GitHub. |
| `reports/latest.html` | Open locally to search, filter and favorite projects. |
| `reports/latest.json` | Reuse structured recommendations in other tools. |
| `reports/YYYY-MM-DD.*` | Keep an archive by collection date, shown in UTC+8. |
| `reports/capture.json` | Replay the last capture without another API request. |
| `data/history.json` | Retain Star observations and IDs of featured projects. |

HTML favorites stay in the current browser. They do not add GitHub Stars or sync across devices; local-file browser restrictions may limit persistence.

## Make it a weekly habit

1. Fork this repository and edit `config.json`.
2. Open **Actions → Weekly Interest Radar**. If GitHub asks, enable workflows in your fork.
3. Select **Run workflow** to generate the first digest.
4. The workflow uses GitHub's built-in `GITHUB_TOKEN`, commits reports and observations, and calls the Pages publishing workflow after collection succeeds. For your own fork, enable **Settings → Pages → Source: GitHub Actions** first.

The schedule is **Monday 01:17 UTC / 09:17 UTC+8**. Scheduled runs may be delayed. Repository policies or branch protection may block automated commits; prolonged inactivity in a public repository may disable scheduled workflows.

For local collection, try public searches without a token first. If needed, set `GITHUB_TOKEN` or `GH_TOKEN` in your terminal. No LLM service is called by this version.

See the [full setup and troubleshooting guide, in Chinese](docs/guide.zh-CN.md) for tokens, the optional local HTTP proxy, replay and advanced settings.

## How selection works

Candidates come from **GitHub Search**, not the official Trending list. Each interest contributes one page sorted by recent updates. The tool applies your filters, deduplicates by repository ID, scores candidates and selects across topics in rounds.

```text
score = 45 × min(log10(total_stars + 1) / 6, 1)
      + 35 × max(0, 1 - days_since_push / active_days)
      + 20 × matched_interests / total_interests
```

This is a discovery heuristic, not a quality assessment or an exhaustive ranking. Star deltas do not affect the score. Observations closest to seven days ago within a 6–8 day window are preferred; otherwise, the most recent earlier UTC date is used. Each change states its actual interval. The first run never estimates a weekly increase.

## Contribute

Translations, reproducible bug reports and small improvements are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md), use an [issue template](https://github.com/bibada/github-interest-radar/issues/new/choose), or propose a focused pull request.

```console
python -m unittest discover -s tests -v
```

CI covers Windows and Ubuntu with Python 3.11 and 3.14. The [validation record](docs/VALIDATION.md) links verified runs and documents current limits.

## Next improvements

- [x] Localize the HTML report interface and provide an online interactive demo.
- [ ] Localize CLI messages and Markdown digests.
- [ ] Add an editable browser form for interest settings.
- [ ] Export and import browser favorites.

These are planned improvements, not features in the current release. See [CHANGELOG.md](CHANGELOG.md) for what is available today.

## License

[MIT](LICENSE). Referenced projects and their metadata remain subject to their respective licenses.

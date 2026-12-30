# Interactive reports and GitHub Pages

[Live recorded digest](https://bibada.github.io/github-interest-radar/) · [Interactive demo](https://bibada.github.io/github-interest-radar/demo.html) · [Project](../README.md)

## What the two pages do

- `index.html` displays the latest recorded GitHub Search capture and its collection timestamp.
- `demo.html` uses explicitly labeled synthetic metadata from the offline fixture.
- Both pages provide search, topic filters, browser-local favorites and eight interface languages.
- Interface text, metadata-based reasons, dates and number formatting change together. Original descriptions, custom titles and custom topic labels are not automatically translated.
- Neither page performs new GitHub API requests or asks a visitor for a token. Interest configuration and data collection remain in the Python tool and scheduled workflow.

Your browser language is used initially, with English as a fallback. A language choice is saved when browser storage is available, and is shared between the live and demo pages on this site. Favorites are also local to the browser; they do not create GitHub Stars or sync to another device.

CLI messages and Markdown digests remain Chinese in this version. HTML reports downloaded from the repository also include the language selector and all interface translations; they need no external script or translation service.

## Build without collecting new data

```console
python scripts/build_site.py
```

The default output is `_site/index.html` and `_site/demo.html`. The builder reads `reports/latest.json` and the demo fixture. It does not update production history, read a visitor token or make API requests. Demo data is rejected as the source of the live page.

For a fork, set the source-code link during the build:

```console
python scripts/build_site.py --repository YOUR-ACCOUNT/YOUR-REPOSITORY
```

The generated folder is ignored by Git. Publishing uploads only this folder, not your working directory or environment files.

## Enable publishing in your own fork

1. Open **Settings → Pages → Build and deployment**.
2. Select **GitHub Actions** as the publishing source.
3. Open **Actions → Publish interactive report → Run workflow**.
4. Read the deployment URL in the workflow's `github-pages` environment.

The workflow needs `contents: read`, `pages: write` and `id-token: write` for a Pages deployment. No personal token is required by the included workflow. A repository or organization policy can prevent deployment; the project does not change those policies automatically.

On pushes that change the report renderer, saved report data or publishing workflow, the site is rebuilt. After **Weekly Interest Radar** collects and commits a digest, it explicitly calls the reusable publishing workflow. This is necessary because pushes made with the built-in `GITHUB_TOKEN` do not trigger a new Pages build on their own.

The published site reflects the last successful collection, not a continuous feed. A deployment may take a few minutes to become visible.

## Verification

```console
python -m unittest discover -s tests -v
node --check assets/report.js
```

Python is the only runtime requirement for the collector and site builder. Node is used here only for the JavaScript syntax check in development and CI. The Python checks include all eight language packs, placeholder consistency, self-contained HTML, invalid live data and production-history isolation.

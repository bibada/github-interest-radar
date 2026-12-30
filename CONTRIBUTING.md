# Contributing / 参与贡献

Thanks for helping people discover useful open source projects. Translation fixes, reproducible bug reports and focused improvements are welcome. You can write an issue in your preferred language; include commands, versions and an example when possible.

欢迎改进翻译、提交可复现的问题或提出小范围改进。反馈可使用你熟悉的语言；请尽量附上运行命令、版本和示例。

## Choose a useful first contribution

- Improve one language version under `docs/README.*.md`.
- Explain an unclear setup step or add a troubleshooting example.
- Report a specific discovery or report-rendering problem.
- Propose one of the next improvements listed in the [README](README.md#next-improvements).

For larger changes, open an [issue](https://github.com/bibada/github-interest-radar/issues/new/choose) with the user problem and a small proposed scope before spending time on implementation.

## Work locally

```console
git clone https://github.com/bibada/github-interest-radar.git
cd github-interest-radar
python radar.py --demo --open
python -m unittest discover -s tests -v
```

Python 3.11+ is required. No third-party runtime dependency is needed. Code changes should include focused regression coverage when fixing a meaningful bug. For documentation-only changes, check links, command examples and factual consistency.

## Translation checklist

- Keep all eight language links at the top of every introduction.
- Preserve literal CLI flags, JSON field names and GitHub query syntax.
- Explain that `language` filters programming languages, not the report interface.
- The HTML report and its rule-based reasons support eight interface languages. CLI messages and Markdown digests are still Chinese. Keep original project descriptions and custom content distinct from translated interface labels.
- When changing the report UI, update every pack in `assets/translations.json`; placeholder keys must match the English pack.
- Keep synthetic demo data distinct from real captures and use the same schedule: Monday 01:17 UTC. Localize time conversions accurately.
- If a behavior changes, update affected translations in the same pull request when possible.

## Reports and history

Use `--demo` when checking presentation; it keeps its history separate. A real run writes production reports and observations. Do not manually invent Star observations or relabel sample data as a real capture.

The included reports are generated output. When proposing a change, keep unrelated generated files out of the diff. Browser favorites are local to the browser and are not GitHub Stars.

## Pull requests

Explain the user-visible change, link any related issue and summarize how you verified it. Keep one main purpose per pull request. The [pull request template](.github/pull_request_template.md) provides a starting point.

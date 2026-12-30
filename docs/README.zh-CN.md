# GitHub 兴趣周报

**让兴趣变成下一次开源探索。**

[English](../README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Français](README.fr.md) · [Español](README.es.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [한국어](README.ko.md)

按兴趣发现近期活跃的 GitHub 项目，自动输出 Markdown、HTML 和 JSON 周报。可在本机运行，也可由 GitHub Actions 每周采集并提交到自己的仓库。

**Python 3.11+ · 无第三方运行依赖 · Windows / macOS / Linux · MIT**

[阅读最新真实周报](../reports/latest.md) · [查看演示周报](../examples/demo-report.md)

## 为什么使用它

- 按主题、关键词、主要编程语言、最低 Star 和活跃时间筛选。
- 跨主题去重并轮流选取，让不同兴趣都有展示机会。
- 每个项目保留原始链接、原文简介，HTML 入选理由可随界面语言切换。
- HTML 报告支持搜索、主题筛选和浏览器本地收藏。
- 历史 Star 变化标注真实比较间隔；首次运行不推算周增星。

## 先体验，再配置

安装 Python 3.11+ 和 Git，然后执行：

```console
git clone https://github.com/bibada/github-interest-radar.git
cd github-interest-radar
python radar.py --demo --open
```

Windows 用户也可以双击 demo.bat。演示中的 Star、日期和仓库 ID 为合成数据，链接指向真实项目；演示使用独立目录和历史，不代表实时热度。

**文档与交互式 HTML 报告现已支持八种语言。** 可在报告顶部切换语言，浏览器会在存储可用时记住选择；推荐理由、日期和数字也会随之切换。项目简介、自定义标题和自定义主题名称保留原文。命令行提示和 Markdown 周报目前仍为中文。

[在线真实周报](https://bibada.github.io/github-interest-radar/) · [在线交互演示](https://bibada.github.io/github-interest-radar/demo.html) · [站点说明与发布配置（英语）](ONLINE.md)

在线页面展示标明采集时间的数据快照；演示页面会明确提示合成数据。搜索、筛选、收藏和语言切换均在浏览器内完成，无需访客令牌，也不会从页面发起新的 GitHub 搜索。

## 生成自己的周报

替换 config.json 的完整内容，或修改现有文件中的对应字段：

```json
{
  "title": "我的 GitHub 兴趣周报",
  "interests": [
    {
      "name": "AI 工具",
      "query": "topic:ai"
    },
    {
      "name": "开发效率",
      "query": "topic:developer-tools"
    },
    {
      "name": "自动化",
      "query": "topic:automation"
    }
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

language 用于筛选主要编程语言，例如 Python，不是界面语言。exclude_seen 设为 true 可排除曾经推荐的项目。

```console
python radar.py --open
```

## 输出文件

| 文件 | 用途 |
| --- | --- |
| `reports/latest.md` | 在 GitHub 直接阅读 |
| `reports/latest.html` | 下载后在浏览器中搜索、筛选和收藏 |
| `reports/latest.json` | 供其他工具使用的结构化数据 |
| `data/history.json` | 真实 Star 观测和已推荐项目 ID |

收藏仅保存在当前浏览器，不会同步到 GitHub Star 或其他设备；本地文件模式可能受到浏览器存储限制。

## 每周自动运行

1. Fork 本仓库并修改 config.json。
2. 进入 Actions → Weekly Interest Radar；如提示，先启用 Fork 中的工作流，再选择 Run workflow。
3. 工作流使用 GitHub 自带的 GITHUB_TOKEN，自动提交周报和观测记录。

定时安排：每周一 01:17 UTC，即北京时间 09:17。GitHub 调度可能延迟，仓库策略或分支保护可能阻止自动提交。

候选来自 GitHub Search，每个主题只取按更新时间排序的第一页；这不是官方 Trending 榜。评分参考累计 Star、近期推送和兴趣覆盖，再按主题轮流选取。Star 变化来自真实历史观测，并标明实际间隔；无历史时不估算。

## 说明与参与

[完整筛选方法（英语）](../README.md#how-selection-works) · [完整使用指南（中文）](guide.zh-CN.md)

欢迎改进翻译、报告可复现问题或提交小范围改进。

[贡献说明](../CONTRIBUTING.md) · [反馈问题或提出建议](https://github.com/bibada/github-interest-radar/issues/new/choose)

[MIT](../LICENSE). 代码使用 MIT 许可证；引用项目及其元数据遵循各自的许可。

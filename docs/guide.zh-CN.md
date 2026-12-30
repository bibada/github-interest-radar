# 完整使用指南

[English overview](../README.md) | [Chinese overview](README.zh-CN.md)

v0.2 新增了[在线交互报告](https://bibada.github.io/github-interest-radar/)和[演示页面](https://bibada.github.io/github-interest-radar/demo.html)。HTML 报告顶部可切换八种语言，并在浏览器存储可用时记住选择。命令行提示和 Markdown 周报仍为中文；[在线站点说明](ONLINE.md)包含部署步骤。

## 项目概览

[![Tests](https://github.com/bibada/github-interest-radar/actions/workflows/ci.yml/badge.svg)](https://github.com/bibada/github-interest-radar/actions/workflows/ci.yml)

把「今天看什么开源项目」变成一份可追溯、可收藏的中文周报。

输入兴趣主题，筛选近期活跃的 GitHub 项目，自动输出 **Markdown、HTML 和 JSON**。为 bibada 的第一个完整开源作品设计。

**Python 3.11+ · 无第三方运行依赖 · Windows / macOS / Linux**

[阅读最新真实周报](../reports/latest.md) · [查看演示周报](../examples/demo-report.md) · [HTML 示例（下载后打开）](../examples/demo-report.html)

## 功能

- 按主题或关键词发现项目，支持语言、最低 Star、最近活跃时间、排除名单。
- 跨主题去重，并按主题轮流选取，避免单一主题占满全部推荐。
- 每条推荐带原始链接、项目原文简介、中文入选理由、语言和许可证。
- HTML 报告支持搜索、主题筛选和浏览器本地收藏；也可以打印或存成 PDF。
- 每个采集日保留一份候选 Star 快照，逐项标注比较区间；同一天重跑不会伪造增星。
- 可选排除往期推荐；内置每周生成并提交报告的 GitHub Actions 工作流。
- 网络失败明确报错，部分主题失败会在报告中提示。离线演示使用独立历史。

## 先体验，再改主题

在项目目录打开终端：

```console
python radar.py --demo --open
```

Windows 可以直接双击 `demo.bat`。演示报告放在 `demo-output/`。

**演示中的 Star、时间和仓库 ID 为合成数据；链接指向真实开源项目。它只展示操作流程，不代表项目当前状态。** 演示不会访问网络或令牌，也不会写入正式 `data/history.json`。

## 生成自己的第一期

编辑 `config.json` 的三个兴趣主题，然后运行：

```console
python radar.py --open
```

Windows 也可以双击 `start.bat`。

输出文件：

| 文件 | 用途 |
| --- | --- |
| `reports/latest.md` | 适合在 GitHub 直接阅读的最新周报 |
| `reports/latest.html` | 可搜索、筛选、收藏的报告页面 |
| `reports/latest.json` | 便于二次开发的结构化周报 |
| `reports/YYYY-MM-DD.*` | 按 UTC+8 采集日期归档 |
| `reports/capture.json` | 最近一次原始候选快照，供离线重现 |
| `data/history.json` | 真实历史 Star 观测和曾推荐仓库 ID |

报告页面的收藏只保存在当前浏览器，不会同步到 GitHub Star；清理浏览数据或更换浏览器后可能丢失。浏览器可能限制直接打开本地文件时的存储。

## 修改兴趣

```json
{
  "title": "我的 GitHub 兴趣周报",
  "interests": [
    {"name": "AI 工具", "query": "topic:ai"},
    {"name": "开发效率", "query": "topic:developer-tools"},
    {"name": "自动化", "query": "topic:automation"}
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

- `name` 是报告中的中文分类，`query` 是 GitHub 仓库搜索表达式。可用 `topic:python`、`cli in:name,description`、`image-processing in:topics` 等。
- 程序自动追加公开、非归档、非 Fork、最低 Star 和最近推送日期条件；主题表达式不要追加与这些相反的条件。
- 主要语言留空表示不限。最多配置 5 个主题，每个主题取按更新时间降序排列的第一页 10–100 个候选。
- `max_items` 是上限；结果不足时按实际数量输出。
- `exclude_seen: true` 排除曾经推荐的仓库。仓库 ID 用于去重，仓库改名不会重新推荐。
- 每次请求间隔 7 秒；GitHub 配额仍可能被同一网络的其他请求占用。

临时覆盖配置：

```console
python radar.py --topic topic:python --topic topic:cli --language Python --limit 10
python radar.py --exclude-seen
```

从自己的采集快照离线重现，建议用独立历史文件避免影响正式状态：

```console
python radar.py --input reports/capture.json --output replay --state replay/history.json
```

导入快照只会处理当时已采集的候选，不能补出其他主题或更宽条件下的新结果。

## 令牌与代理

少量公开仓库搜索可以先尝试不设置令牌。遇到 GitHub 限流，可在运行终端设置 `GITHUB_TOKEN` 或 `GH_TOKEN`。令牌只通过环境变量读取，不写入配置、报告或历史；不要把令牌提交到仓库。

若本机代理监听 HTTP 端口 7892，可仅在当前 PowerShell 终端设置：

```powershell
$env:HTTP_PROXY = 'http://127.0.0.1:7892'
$env:HTTPS_PROXY = 'http://127.0.0.1:7892'
python radar.py --open
```

代理客户端需要运行且端口支持 HTTP 代理。端口若只支持 SOCKS，请使用客户端提供的 HTTP / 混合端口。程序遵循 Python 标准库的系统代理和环境变量规则，不修改系统设置。

Windows 用户也可以双击 `start-with-proxy.bat`，它只为当前运行设置 `127.0.0.1:7892`，不修改系统代理。

## 每周自动生成

1. 在你的 GitHub 账号创建 `github-interest-radar` 仓库，上传项目文件，保留 `.github/workflows/`。
2. 工作流必须放在默认分支。进入 **Actions → Weekly Interest Radar → Run workflow**，先手动验证一次。
3. 工作流使用 GitHub 自动提供的 `GITHUB_TOKEN` 搜索公开项目，不需要添加自己的令牌。
4. 此后按配置在 **每周一北京时间 09:17** 请求运行，生成周报和快照，并提交回仓库。GitHub 调度可能延迟。
5. 结果可在 `reports/latest.md` 和工作流 Summary 中阅读；HTML 下载后可直接打开。

仓库或组织策略、分支保护可能阻止机器人直接提交；此时需由仓库所有者调整相应权限或改用人工提交。工作流不会自动解除这些保护。公开仓库长时间无活动时，GitHub 可能停用定时任务，可在 Actions 中重新启用。

这里只提供定时工作流文件；上传并启用前不会自动运行或修改你的 GitHub 账号。

## 推荐和热度的口径

这份报告是兴趣推荐，**不是 GitHub 官方 Trending 榜，也不声称穷举全站热门项目**。

候选先满足你配置的门槛，计算下面的分数，然后按兴趣分类轮流取候选：

```text
得分 = 45 × min(log10(累计Star+1)/6, 1)
     + 35 × max(0, 1 - 距上次推送天数/active_days)
     + 20 × 匹配主题数/总主题数
```

分数用来排序候选，不是质量评测。Star 变化不参与本版本评分。每个主题只取第一页候选，所以这个分数不是全站排名。

Star 对比优先选择距采集时间约 7 天（6–8 天范围）且最接近 7 天的历史观测；否则使用最近一个更早 UTC 日期的观测。逐项展示实际间隔，例如「+42，对比 2 天前快照」。同 UTC 日期重跑只更新当天观测。历史观测保留 90 天。

首次采集显示「暂无历史对比」。历史中没有的数值不会推算，Star 净变化可以为负数。采集时间保存为 UTC，报告日期和显示时间使用 UTC+8。

中文入选理由由元数据规则生成，项目简介保留原文；本版不调用大模型，没有模型费用。它不会替你验证第三方项目功能。

## 测试

```console
python -m unittest discover -s tests -v
```

覆盖跨主题去重、首次快照、比较区间、负增星、重复运行、排除历史推荐、输入转义、限流与网络错误、部分采集失败及端到端离线输出。CI 配置在 Windows / Ubuntu、Python 3.11 / 3.14 上运行。

## 下一步

- [ ] 为主题提供可编辑的浏览器表单。
- [ ] 增加订阅与邮件发送，明确用户授权和费用。
- [ ] 增加收藏导出与导入。
- [ ] 提供可选的中文摘要，并保留原始简介及来源。

欢迎先提交一个具体使用场景，或附带复现步骤的问题报告。

## 参考文档

- [GitHub 仓库搜索 API](https://docs.github.com/en/rest/search/search#search-repositories)
- [GitHub 搜索语法](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories)
- [GitHub API 配额](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api)
- [GitHub Actions 定时事件](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

项目代码按 [MIT License](../LICENSE) 发布。第三方项目与元数据仍遵循各自许可。

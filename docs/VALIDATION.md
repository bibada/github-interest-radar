# v0.2.0 验证记录

验证日期：2026-12-30。此记录只描述实际完成的检查。

| 检查 | 结果 |
| --- | --- |
| Windows / Python 3.14 本地自动测试 | 24 项通过，包含英文控制台编码、八种语言文案与占位符、独立 HTML、站点构建与生产历史隔离 |
| 离线端到端运行 | 从 12 个去重候选生成 10 条推荐，输出 Markdown / HTML / JSON |
| HTML 报告中的 JavaScript | `node --check assets/report.js` 通过；报告内嵌脚本与全部翻译，无外部脚本依赖 |
| 历史快照与重复运行 | 首次不推算增星，同日观测幂等，支持负变化及真实比较间隔 |
| 故障处理 | 模拟验证限流、认证失败、连接失败、部分主题失败和全部失败 |
| 输入处理 | 仓库元数据通过 HTML 文本节点与 JSON 转义呈现，Markdown 特殊字符转义 |
| 本机直接在线采集 | GitHub API 连接超时，未完成端到端验证 |
| 本机 HTTP 代理 127.0.0.1:7892 | 连接超时，未完成在线验证 |
| 远程 GitHub Actions CI | Windows / Ubuntu，Python 3.11 / 3.14 四组任务全部通过 |
| 真实周报端到端运行 | 2026-12-30 15:37（UTC+8）GitHub 云端采集 86 个去重候选，输出 10 个推荐，无采集警告；报告与历史已自动提交 |
| GitHub Pages 独立发布 | 测试、构建、上传与部署全部成功；真实周报与演示各为独立 HTML |
| 周报更新后发布 | 手动运行 Weekly Interest Radar，`generate` 与 `publish / publish` 两个任务全部成功；验证了定时任务使用的同一条采集、提交、发布链路 |
| 八种界面语言 | 在线检查英语、简体中文、日语、法语、西班牙语、德语、巴西葡萄牙语、韩语；标题、控件、推荐理由与数字格式切换正常 |
| 在线交互 | 搜索 `n8n` 显示 1 / 10；自动化筛选显示 4 / 10；收藏及已收藏筛选有效，刷新后语言与收藏保留；测试收藏已清理 |
| 演示与真实数据区分 | 演示页显示合成 Star、日期和 ID 的提示；真实页显示实际采集时间和 GitHub Search 来源 |
| 手机宽度布局 | 390 × 844 视口设置下人工检查，文档内容宽度与可视宽度均为 375 CSS px，没有横向溢出；测试后已恢复视口 |

演示数据不用于证明在线采集或实时热度。24 项自动测试中的网络响应使用模拟对象；真实在线链路另由 GitHub 云端工作流验证。浏览器验收使用 ChatGPT 内置浏览器，未覆盖所有浏览器、真实手机或辅助技术。

- [v0.2.0 四组 CI 测试结果](https://github.com/bibada/github-interest-radar/actions/runs/52702122798)
- [首次 Pages 发布结果](https://github.com/bibada/github-interest-radar/actions/runs/52702122891)
- [真实采集与自动发布运行结果](https://github.com/bibada/github-interest-radar/actions/runs/52704467449)
- [在线真实周报](https://bibada.github.io/github-interest-radar/)
- [在线交互演示](https://bibada.github.io/github-interest-radar/demo.html)
- [最新真实周报](../reports/latest.md)

首次远程运行发现英文 Windows 控制台使用 CP1252 编码时无法输出中文，现已在命令行入口统一配置 UTF-8，并加入回归测试。云端运行不依赖本机 7892 代理端口；本机网络限制仍保留为单独的环境说明。

当前多语言覆盖 HTML 界面与基于元数据生成的推荐理由。CLI 提示和 Markdown 周报仍为中文；原始项目简介、自定义标题与自定义主题标签保持原文。站点展示最近一次成功采集的快照，不提供浏览器内的实时 GitHub 搜索。

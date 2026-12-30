"""GitHub Interest Radar — Python 3.11+, standard library only."""

from __future__ import annotations

import argparse
import copy
import html
import json
import math
import os
from pathlib import Path
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
import webbrowser

ROOT = Path(__file__).resolve().parent
UTC = timezone.utc
DISPLAY_TZ = timezone(timedelta(hours=8))
VERSION = "0.2.0"
FIELDS = ("id", "full_name", "description", "language", "stargazers_count",
          "forks_count", "created_at", "pushed_at", "topics", "license",
          "archived", "fork", "private", "disabled")


class RadarError(Exception):
    """An actionable, safe-to-display error."""


def parse_date(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(UTC)


def stamp(value):
    return value.astimezone(UTC).isoformat(timespec="seconds").replace("+00:00", "Z")


def read_json(path):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError) as exc:
        raise RadarError(f"无法读取 JSON 文件：{path}（{exc}）") from exc


def write_text(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(value, encoding="utf-8", newline="\n")
    temporary.replace(path)


def write_json(path, value):
    write_text(path, json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def validate_config(config):
    if not isinstance(config, dict):
        raise RadarError("配置必须是 JSON 对象。")
    if not isinstance(config.get("title"), str) or not config["title"].strip():
        raise RadarError("title 必须是非空文本。")
    interests = config.get("interests")
    if not isinstance(interests, list) or not 1 <= len(interests) <= 5:
        raise RadarError("请配置 1–5 个兴趣主题。")
    names = []
    for interest in interests:
        if not isinstance(interest, dict):
            raise RadarError("每个兴趣主题需要 name 和 query。")
        for key in ("name", "query"):
            value = interest.get(key)
            if not isinstance(value, str) or not value.strip() or len(value) > 150:
                raise RadarError(f"兴趣主题的 {key} 必须是 1–150 字符的文本。")
            if any(ord(c) < 32 for c in value):
                raise RadarError("主题中不能包含换行或控制字符。")
        names.append(interest["name"])
    if len(set(names)) != len(names):
        raise RadarError("兴趣主题名称不能重复。")
    for key, low, high in (("min_stars", 0, 10000000), ("active_days", 1, 365),
                           ("max_items", 1, 50), ("candidates_per_interest", 10, 100)):
        value = config.get(key)
        if type(value) is not int or not low <= value <= high:
            raise RadarError(f"{key} 必须是 {low}–{high} 之间的整数。")
    language = config.get("language", "")
    if not isinstance(language, str) or not re.fullmatch(r"[A-Za-z0-9+#. -]{0,40}", language):
        raise RadarError("language 请使用 GitHub 语言名，例如 Python、TypeScript 或 C++。")
    if type(config.get("exclude_seen")) is not bool:
        raise RadarError("exclude_seen 必须为 true 或 false。")
    if not isinstance(config.get("exclude_repos"), list) or any(
        not isinstance(x, str) for x in config["exclude_repos"]
    ):
        raise RadarError("exclude_repos 必须是仓库名称列表。")
    return config


def build_query(interest, config, now):
    since = (now - timedelta(days=config["active_days"])).date().isoformat()
    parts = [interest["query"], "is:public", "archived:false", "fork:false",
             f"stars:>={config['min_stars']}", f"pushed:>={since}"]
    if config.get("language"):
        parts.append('language:"' + config["language"] + '"')
    return " ".join(parts)


class GitHubClient:
    def __init__(self, token=None, opener=urlopen, sleeper=time.sleep):
        self.token = token or ""
        self.opener = opener
        self.sleeper = sleeper

    def search(self, query, per_page):
        params = urlencode({"q": query, "sort": "updated", "order": "desc",
                            "per_page": per_page, "page": 1})
        headers = {"Accept": "application/vnd.github+json",
                   "User-Agent": f"github-interest-radar/{VERSION}",
                   "X-GitHub-Api-Version": "2026-03-10"}
        if self.token:
            headers["Authorization"] = "Bearer " + self.token
        request = Request("https://api.github.com/search/repositories?" + params, headers=headers)
        for attempt in range(3):
            try:
                with self.opener(request, timeout=25) as response:
                    result = json.load(response)
                if not isinstance(result, dict) or not isinstance(result.get("items"), list):
                    raise RadarError("GitHub 返回的数据格式不符合预期。")
                return result
            except HTTPError as exc:
                exc.close()
                if exc.code in (403, 429):
                    reset = exc.headers.get("X-RateLimit-Reset", "")
                    suffix = ""
                    if reset.isdigit():
                        when = datetime.fromtimestamp(int(reset), UTC).astimezone(DISPLAY_TZ)
                        suffix = f"，配额可能于北京时间 {when:%H:%M} 重置"
                    raise RadarError("GitHub 请求受限或无权限；请稍后重试，或设置有效的 GITHUB_TOKEN" + suffix + "。") from exc
                if exc.code == 401:
                    raise RadarError("GITHUB_TOKEN 无效或已过期；请移除或更新环境变量。") from exc
                if exc.code >= 500 and attempt < 2:
                    self.sleeper(2 ** attempt)
                    continue
                raise RadarError(f"GitHub 请求失败（HTTP {exc.code}）；请检查主题查询语法。") from exc
            except (URLError, TimeoutError, OSError) as exc:
                if attempt < 2:
                    self.sleeper(2 ** attempt)
                    continue
                raise RadarError("无法连接 GitHub API；请检查网络或 HTTPS_PROXY，亦可先运行 --demo。") from exc
            except (ValueError, UnicodeError) as exc:
                raise RadarError("GitHub 返回的内容无法解析为 JSON。") from exc


def collect(config, now, client):
    batches, warnings = [], []
    for index, interest in enumerate(config["interests"]):
        if index:
            client.sleeper(7)  # At most five searches, paced for the unauthenticated search quota.
        query = build_query(interest, config, now)
        try:
            response = client.search(query, config["candidates_per_interest"])
        except RadarError as exc:
            warnings.append(f"「{interest['name']}」采集失败：{exc}")
            continue
        if response.get("incomplete_results"):
            warnings.append(f"「{interest['name']}」GitHub 搜索结果不完整。")
        batches.append({"interest": interest["name"], "query": query,
                        "items": [{k: item.get(k) for k in FIELDS} for item in response["items"]]})
    if not batches:
        raise RadarError("所有主题都采集失败；未生成周报，也未更改历史。\n" + "\n".join(warnings))
    return {"schema_version": 1, "source": "github_search_api", "fetched_at": stamp(now),
            "batches": batches, "warnings": warnings}


def validate_capture(capture):
    try:
        if capture["schema_version"] != 1 or not isinstance(capture["batches"], list):
            raise ValueError
        parse_date(capture["fetched_at"])
        for batch in capture["batches"]:
            if not isinstance(batch["interest"], str) or not isinstance(batch["items"], list):
                raise ValueError
        if capture.get("source") not in ("github_search_api", "demo"):
            raise ValueError
    except (KeyError, TypeError, ValueError, AttributeError) as exc:
        raise RadarError("输入快照格式不正确；应为本工具的 capture.json 格式。") from exc
    return capture


def normalize(capture, config):
    now = parse_date(capture["fetched_at"])
    cutoff = now - timedelta(days=config["active_days"])
    by_id, skipped = {}, 0
    excluded = {x.casefold() for x in config["exclude_repos"]}
    allowed = {x["name"] for x in config["interests"]}
    for batch in capture["batches"]:
        if batch["interest"] not in allowed:
            continue
        for raw in batch["items"]:
            try:
                name, stars, repo_id = raw["full_name"], raw["stargazers_count"], raw["id"]
                if (not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", name)
                        or type(stars) is not int or type(repo_id) is not int or stars < 0):
                    raise ValueError
                pushed = parse_date(raw["pushed_at"])
                created = parse_date(raw["created_at"])
                if (raw.get("private") or raw.get("archived") or raw.get("fork") or raw.get("disabled")
                        or stars < config["min_stars"] or pushed < cutoff or name.casefold() in excluded):
                    continue
                if config.get("language") and str(raw.get("language", "")).casefold() != config["language"].casefold():
                    continue
                key = str(repo_id)
                if key not in by_id:
                    license_value = raw.get("license")
                    license_name = license_value.get("spdx_id") if isinstance(license_value, dict) else None
                    by_id[key] = {"id": repo_id, "full_name": name,
                        "url": "https://github.com/" + name,
                        "description": str(raw.get("description") or "项目尚未填写简介。"),
                        "language": str(raw.get("language") or "未标注"), "stars": stars,
                        "forks": raw.get("forks_count") or 0,
                        "pushed_at": stamp(pushed), "created_at": stamp(created),
                        "license": license_name or "未标注", "interests": [],
                        "topics": [str(x) for x in (raw.get("topics") or [])[:8]],
                        "days_since_push": max(0, int((now - pushed).total_seconds() // 86400))}
                if batch["interest"] not in by_id[key]["interests"]:
                    by_id[key]["interests"].append(batch["interest"])
            except (KeyError, TypeError, ValueError, AttributeError):
                skipped += 1
    return list(by_id.values()), skipped


def load_history(path):
    if not Path(path).exists():
        return {"schema_version": 1, "observations": {}, "featured": []}
    history = read_json(path)
    if (not isinstance(history, dict) or history.get("schema_version") != 1
            or not isinstance(history.get("observations"), dict)
            or not isinstance(history.get("featured"), list)
            or any(not isinstance(x, str) for x in history["featured"])):
        raise RadarError("历史文件格式有误；请保留备份后修复，不会覆盖此文件。")
    try:
        for observations in history["observations"].values():
            if not isinstance(observations, list):
                raise ValueError
            for point in observations:
                parse_date(point["at"])
                if type(point["stars"]) is not int or point["stars"] < 0:
                    raise ValueError
    except (KeyError, TypeError, ValueError, AttributeError) as exc:
        raise RadarError("历史快照数据有误；不会覆盖此文件。") from exc
    return history


def annotate(repos, history, now, config):
    for repo in repos:
        prior = [p for p in history["observations"].get(str(repo["id"]), [])
                 if parse_date(p["at"]).date() < now.date()]
        repo["star_change"] = None
        repo["baseline_at"] = None
        repo["baseline_days"] = None
        if prior:
            # Prefer an observation close to a week ago; otherwise label the actual interval.
            weekly = [p for p in prior if 6 <= (now - parse_date(p["at"])).total_seconds() / 86400 <= 8]
            base = min(weekly, key=lambda p: abs((now - parse_date(p["at"])).total_seconds() / 86400 - 7)) if weekly else max(prior, key=lambda p: p["at"])
            repo["star_change"] = repo["stars"] - base["stars"]
            repo["baseline_at"] = base["at"]
            repo["baseline_days"] = round((now - parse_date(base["at"])).total_seconds() / 86400, 1)
        popularity = min(math.log10(repo["stars"] + 1) / 6, 1)
        freshness = max(0, 1 - repo["days_since_push"] / config["active_days"])
        matches = min(len(repo["interests"]) / len(config["interests"]), 1)
        repo["score"] = round(45 * popularity + 35 * freshness + 20 * matches, 2)
        repo["seen_before"] = str(repo["id"]) in history["featured"]
        repo["reason"] = "匹配「" + " / ".join(repo["interests"]) + f"」；近 {repo['days_since_push']} 天有代码推送；累计 {repo['stars']:,} Star。"


def select_repos(repos, config):
    ranked = sorted(repos, key=lambda r: (-r["score"], r["full_name"].casefold()))
    if config["exclude_seen"]:
        ranked = [r for r in ranked if not r["seen_before"]]
    chosen, ids = [], set()
    # Round-robin keeps one large interest from crowding all other interests out.
    while len(chosen) < config["max_items"]:
        changed = False
        for interest in config["interests"]:
            candidate = next((r for r in ranked if r["id"] not in ids and interest["name"] in r["interests"]), None)
            if candidate:
                chosen.append(candidate)
                ids.add(candidate["id"])
                changed = True
                if len(chosen) == config["max_items"]:
                    break
        if not changed:
            break
    return chosen


def update_history(history, repos, featured, now):
    result = copy.deepcopy(history)
    cutoff = now - timedelta(days=90)
    observations = result["observations"]
    for key in list(observations):
        observations[key] = [p for p in observations[key] if parse_date(p["at"]) >= cutoff]
        if not observations[key]:
            del observations[key]
    for repo in repos:
        key = str(repo["id"])
        points = observations.get(key, [])
        points = [p for p in points if parse_date(p["at"]).date() != now.date()]
        points.append({"at": stamp(now), "stars": repo["stars"]})
        observations[key] = sorted(points, key=lambda p: p["at"])
    result["featured"] = sorted(set(result["featured"]) | {str(r["id"]) for r in featured})
    return result


def md_escape(value):
    value = html.escape(str(value), quote=False).replace("\r", " ").replace("\n", " ")
    return re.sub(r"([\\`*_{}\[\]()#+.!|>~-])", r"\\\1", value)


def growth_text(repo):
    if repo["star_change"] is None:
        return "暂无历史对比"
    return f"{repo['star_change']:+,}（对比 {repo['baseline_days']:g} 天前快照）"


def render_markdown(report):
    local = parse_date(report["fetched_at"]).astimezone(DISPLAY_TZ)
    lines = [f"# {md_escape(report['title'])}", "", f"采集时间：{local:%Y-%m-%d %H:%M}（UTC+8）", "",
        f"模式：{'演示数据，不代表实时热度' if report['demo'] else 'GitHub Search API 采集快照'}", "",
        f"从 {report['candidate_count']} 个去重候选中选出 {len(report['repositories'])} 个项目。", "",
        "> 这是兴趣推荐周报，不是 GitHub 官方 Trending 榜。排序参考累计 Star、近期推送和兴趣覆盖，"
        "并按主题轮流选取。Star 变化只来自本地历史快照，区间会逐项标注；首次采集不推算周增星。", ""]
    for warning in report["warnings"]:
        lines.extend(["> 提示：" + md_escape(warning), ""])
    if not report["repositories"]:
        lines.extend(["本次没有符合条件的项目。可调整兴趣、Star 门槛或关闭 exclude_seen 后重试。", ""])
    for index, repo in enumerate(report["repositories"], 1):
        lines.extend([f"## {index}. [{md_escape(repo['full_name'])}]({repo['url']})", "",
            md_escape(repo["description"]), "", "- 入选理由：" + md_escape(repo["reason"]),
            f"- 语言：{md_escape(repo['language'])} · 许可证：{md_escape(repo['license'])}",
            f"- 累计 Star：{repo['stars']:,} · Star 变化：{md_escape(growth_text(repo))}",
            f"- 最近代码推送：{repo['pushed_at']} · {'曾经推荐' if repo['seen_before'] else '首次推荐'}", ""])
    lines.extend(["## 采集口径", "", "每个主题只取按更新时间排序的第一页候选；结果不是对全站的穷举。", "",
        "简介保留项目原文；中文入选理由由规则生成，未调用大模型，也不代表功能验证或质量背书。", "",
        "### 本次查询", ""])
    for query in report["queries"]:
        lines.append("- " + md_escape(query["interest"] + "：" + query["query"]))
    return "\n".join(lines) + "\n"


def render_html(report):
    template = (ROOT / "assets" / "report.html").read_text(encoding="utf-8")
    translations = read_json(ROOT / "assets" / "translations.json")
    script = (ROOT / "assets" / "report.js").read_text(encoding="utf-8")
    def safe_json(value):
        return json.dumps(value, ensure_ascii=False).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    payload = safe_json({**report, "app_version": VERSION})
    return (template.replace("__RADAR_DATA__", payload)
            .replace("__RADAR_TRANSLATIONS__", safe_json(translations))
            .replace("__RADAR_SCRIPT__", script))


def make_report(config, capture, history):
    repos, skipped = normalize(capture, config)
    now = parse_date(capture["fetched_at"])
    annotate(repos, history, now, config)
    chosen = select_repos(repos, config)
    warnings = list(capture.get("warnings", []))
    if skipped:
        warnings.append(f"已跳过 {skipped} 条格式异常的候选记录。")
    if len(chosen) < config["max_items"]:
        warnings.append(f"符合条件且未被过滤的项目不足 {config['max_items']} 个，本次按实际数量输出。")
    return {"schema_version": 1, "title": config["title"], "fetched_at": capture["fetched_at"],
        "source": capture["source"], "demo": capture["source"] == "demo", "warnings": warnings,
        "candidate_count": len(repos), "interests": [x["name"] for x in config["interests"]],
        "queries": [{"interest": b["interest"], "query": b.get("query", "导入快照")} for b in capture["batches"]],
        "repositories": chosen}, repos


def main(argv=None):
    # Windows runners and redirected consoles may default to a Western code page.
    # Reports and CLI messages use UTF-8 consistently, including help and errors.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = argparse.ArgumentParser(description="GitHub 兴趣周报：按主题发现项目，生成 Markdown / HTML / JSON。")
    parser.add_argument("--config", type=Path, default=ROOT / "config.json", help="配置文件路径")
    parser.add_argument("--output", type=Path, default=ROOT / "reports", help="报告目录")
    parser.add_argument("--state", type=Path, help="历史文件，默认 data/history.json；演示默认独立历史")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--demo", action="store_true", help="离线演示，不读取令牌、不更改正式历史")
    source.add_argument("--input", type=Path, help="从已保存的 capture.json 重现周报，不访问网络")
    parser.add_argument("--topic", action="append", help="临时主题，可重复；例如 --topic topic:python")
    parser.add_argument("--language", help="限制主要编程语言，例如 Python")
    parser.add_argument("--limit", type=int, help="本次推荐数量，1–50")
    parser.add_argument("--exclude-seen", action="store_true", help="排除历史推荐过的仓库")
    parser.add_argument("--open", action="store_true", help="生成后在默认浏览器中打开")
    args = parser.parse_args(argv)
    try:
        config = read_json(args.config)
        validate_config(config)
        if args.topic:
            config["interests"] = [{"name": t, "query": t} for t in args.topic]
        if args.language is not None:
            config["language"] = args.language
        if args.limit is not None:
            config["max_items"] = args.limit
        if args.exclude_seen:
            config["exclude_seen"] = True
        validate_config(config)
        if args.demo:
            capture = validate_capture(read_json(ROOT / "examples" / "demo-capture.json"))
        elif args.input:
            capture = validate_capture(read_json(args.input))
        else:
            token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
            capture = collect(config, datetime.now(UTC), GitHubClient(token))
        is_demo = capture["source"] == "demo"
        output = args.output
        if is_demo and output.resolve() == (ROOT / "reports").resolve():
            output = ROOT / "demo-output"
        state_path = args.state or (output / "demo-history.json" if is_demo else ROOT / "data" / "history.json")
        if is_demo and state_path.resolve() == (ROOT / "data" / "history.json").resolve():
            raise RadarError("演示模式不能写入正式 data/history.json；请使用独立 --state 路径。")
        history = load_history(state_path)
        report, all_repos = make_report(config, capture, history)
        report_md, report_html = render_markdown(report), render_html(report)
        date = parse_date(capture["fetched_at"]).astimezone(DISPLAY_TZ).date().isoformat()
        for stem in ("latest", date):
            write_text(output / (stem + ".md"), report_md)
            write_text(output / (stem + ".html"), report_html)
            write_json(output / (stem + ".json"), report)
        write_json(output / "capture.json", capture)
        write_json(state_path, update_history(history, all_repos, report["repositories"], parse_date(capture["fetched_at"])))
        print(f"完成：{len(report['repositories'])} 个项目 / {report['candidate_count']} 个候选。")
        print(f"Markdown：{(output / 'latest.md').resolve()}")
        print(f"HTML：{(output / 'latest.html').resolve()}")
        for warning in report["warnings"]:
            print("提示：" + warning, file=sys.stderr)
        if args.open:
            webbrowser.open((output / "latest.html").resolve().as_uri())
        return 0
    except (RadarError, OSError) as exc:
        print("错误：" + str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

"""Build two static, self-contained report pages without collecting new data."""

from __future__ import annotations

import argparse
import copy
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import radar


def validate_live_report(report):
    if (not isinstance(report, dict) or report.get("schema_version") != 1
            or report.get("demo") is not False or report.get("source") != "github_search_api"):
        raise radar.RadarError("The live page requires a real GitHub Search capture, not demo data.")
    try:
        radar.parse_date(report["fetched_at"])
        if not isinstance(report["title"], str):
            raise ValueError
        interests, repos = report["interests"], report["repositories"]
        if (not isinstance(interests, list) or not interests
                or any(not isinstance(value, str) for value in interests)
                or not isinstance(repos, list) or type(report["candidate_count"]) is not int
                or report["candidate_count"] < len(repos)):
            raise ValueError
        for repo in repos:
            if (type(repo["id"]) is not int or type(repo["stars"]) is not int or repo["stars"] < 0
                    or not isinstance(repo["full_name"], str)
                    or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo["full_name"])
                    or not isinstance(repo["interests"], list)
                    or not repo["interests"] or not set(repo["interests"]).issubset(interests)
                    or type(repo["days_since_push"]) is not int or repo["days_since_push"] < 0):
                raise ValueError
        if not isinstance(report.get("warnings", []), list) or any(
                not isinstance(w, str) for w in report.get("warnings", [])):
            raise ValueError
    except (KeyError, TypeError, ValueError, AttributeError) as exc:
        raise radar.RadarError("The latest report has invalid or incomplete metadata.") from exc
    return report


def demo_report():
    capture = radar.validate_capture(radar.read_json(ROOT / "examples" / "demo-capture.json"))
    if capture["source"] != "demo":
        raise radar.RadarError("The demo capture must be explicitly labeled as demo data.")
    config = {
        "title": "Interactive demo", "interests": [
            {"name": b["interest"], "query": "demo"} for b in capture["batches"]],
        "language": "", "min_stars": 100, "active_days": 90, "max_items": 10,
        "candidates_per_interest": 30, "exclude_seen": False, "exclude_repos": []
    }
    radar.validate_config(config)
    history = {"schema_version": 1, "observations": {}, "featured": []}
    return radar.make_report(config, capture, history)[0]


def build_site(output, report_path=None, repository="bibada/github-interest-radar"):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise radar.RadarError("--repository must be in owner/name format.")
    live = validate_live_report(radar.read_json(report_path or ROOT / "reports" / "latest.json"))
    demo = demo_report()
    output = Path(output)
    links = {"live": "index.html", "demo": "demo.html", "source": "https://github.com/" + repository}
    # Build both pages before writing either page. A failed validation leaves prior output intact.
    pages = {}
    for filename, report in (("index.html", live), ("demo.html", demo)):
        value = copy.deepcopy(report)
        value["site_links"] = links
        pages[filename] = radar.render_html(value)
    for filename, content in pages.items():
        radar.write_text(output / filename, content)
    return {"live_projects": len(live["repositories"]), "demo_projects": len(demo["repositories"]),
            "captured_at": live["fetched_at"], "languages": 8}


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = argparse.ArgumentParser(description="Build the static GitHub Pages digest and interactive demo.")
    parser.add_argument("--output", type=Path, default=ROOT / "_site")
    parser.add_argument("--report", type=Path, default=ROOT / "reports" / "latest.json")
    parser.add_argument("--repository", default="bibada/github-interest-radar")
    args = parser.parse_args(argv)
    try:
        result = build_site(args.output, args.report, args.repository)
        print(f"Built {result['live_projects']} live recommendations and {result['demo_projects']} demo recommendations in 8 languages.")
        print(f"Capture: {result['captured_at']}")
        print(f"Output: {args.output.resolve()}")
        return 0
    except (radar.RadarError, OSError) as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

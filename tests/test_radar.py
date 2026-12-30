import copy
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from urllib.error import HTTPError, URLError

import radar


class RadarTests(unittest.TestCase):
    def setUp(self):
        self.config = radar.read_json(radar.ROOT / "config.json")
        self.capture = radar.read_json(radar.ROOT / "examples/demo-capture.json")
        self.now = radar.parse_date(self.capture["fetched_at"])
        self.empty = {"schema_version": 1, "observations": {}, "featured": []}

    def test_deduplicates_and_preserves_all_interest_matches(self):
        repos, skipped = radar.normalize(self.capture, self.config)
        self.assertEqual(skipped, 0)
        self.assertEqual(len(repos), 12)
        horizon = next(r for r in repos if r["full_name"] == "Thysrael/Horizon")
        self.assertEqual(horizon["interests"], ["AI 工具", "自动化"])

    def test_filters_archived_private_forks_stale_stars_and_exclusions(self):
        for key, value in (("archived", True), ("fork", True), ("private", True),
                           ("disabled", True), ("stargazers_count", 1),
                           ("pushed_at", "2020-01-01T00:00:00Z")):
            with self.subTest(key=key):
                capture = copy.deepcopy(self.capture)
                for batch in capture["batches"]:
                    for item in batch["items"]:
                        item[key] = value
                self.assertEqual(radar.normalize(capture, self.config)[0], [])
        self.config["exclude_repos"] = ["thysrael/horizon"]
        repos, _ = radar.normalize(self.capture, self.config)
        self.assertNotIn("Thysrael/Horizon", [r["full_name"] for r in repos])

    def test_language_filter(self):
        self.config["language"] = "python"
        repos, _ = radar.normalize(self.capture, self.config)
        self.assertTrue(repos)
        self.assertTrue(all(r["language"] == "Python" for r in repos))

    def test_first_run_does_not_invent_growth(self):
        report, _ = radar.make_report(self.config, self.capture, self.empty)
        self.assertEqual(len(report["repositories"]), 10)
        self.assertTrue(all(r["star_change"] is None for r in report["repositories"]))
        self.assertIn("暂无历史对比", radar.render_markdown(report))
        self.assertEqual(len({r["id"] for r in report["repositories"]}), 10)
        matches = {x for r in report["repositories"] for x in r["interests"]}
        self.assertEqual(matches, set(report["interests"]))

    def test_growth_is_signed_and_records_actual_interval(self):
        repos, _ = radar.normalize(self.capture, self.config)
        first = repos[0]
        history = {"schema_version": 1, "featured": [], "observations": {
            str(first["id"]): [{"at": "2026-12-28T02:00:00Z", "stars": first["stars"] + 7}]}}
        radar.annotate(repos, history, self.now, self.config)
        self.assertEqual(first["star_change"], -7)
        self.assertEqual(first["baseline_days"], 2)
        self.assertIn("2 天前", radar.growth_text(first))

    def test_prefers_weekly_baseline_but_never_same_day(self):
        repos, _ = radar.normalize(self.capture, self.config)
        r = repos[0]
        self.empty["observations"][str(r["id"])] = [
            {"at": "2026-12-23T02:00:00Z", "stars": 800},
            {"at": "2026-12-29T02:00:00Z", "stars": 950},
            {"at": "2026-12-30T01:00:00Z", "stars": 990}]
        radar.annotate(repos, self.empty, self.now, self.config)
        self.assertEqual(r["star_change"], 200)
        self.assertEqual(r["baseline_days"], 7)

    def test_daily_history_is_idempotent_and_does_not_mutate_input(self):
        report, repos = radar.make_report(self.config, self.capture, self.empty)
        first = radar.update_history(self.empty, repos, report["repositories"], self.now)
        second = radar.update_history(first, repos, report["repositories"], self.now)
        self.assertEqual(first, second)
        self.assertEqual(self.empty["observations"], {})
        self.assertTrue(all(len(v) == 1 for v in second["observations"].values()))

    def test_seen_filter_uses_repository_ids(self):
        report, repos = radar.make_report(self.config, self.capture, self.empty)
        history = radar.update_history(self.empty, repos, report["repositories"], self.now)
        self.config["exclude_seen"] = True
        new, _ = radar.make_report(self.config, self.capture, history)
        self.assertEqual(len(new["repositories"]), 2)
        self.assertTrue(all(not r["seen_before"] for r in new["repositories"]))

    def test_untrusted_metadata_cannot_break_html_script_or_markdown(self):
        payload = '</script><script>alert("x")</script><img src=x onerror=alert(1)>'
        for batch in self.capture["batches"]:
            for item in batch["items"]:
                item["description"] = payload
        self.config["title"] = '<img src=x onerror=alert(1)>'
        report, _ = radar.make_report(self.config, self.capture, self.empty)
        rendered = radar.render_html(report)
        self.assertNotIn(payload, rendered)
        self.assertIn("\\u003c/script\\u003e", rendered)
        self.assertNotIn("<img src=x", radar.render_markdown(report))
        self.assertIn("&lt;img", radar.render_markdown(report))
        self.assertIn("\\[", radar.md_escape("[link](javascript:bad)"))

    def test_invalid_config_is_actionable(self):
        for key, value in (("max_items", 0), ("min_stars", True), ("interests", []),
                           ("language", 'Python" malicious'), ("exclude_seen", "yes")):
            with self.subTest(key=key):
                config = copy.deepcopy(self.config)
                config[key] = value
                with self.assertRaises(radar.RadarError):
                    radar.validate_config(config)

    def test_incomplete_and_partial_failures_are_reported(self):
        class Client:
            sleeper = staticmethod(lambda _: None)
            calls = 0
            def search(self, query, count):
                self.calls += 1
                if self.calls == 2:
                    raise radar.RadarError("test outage")
                return {"items": [], "incomplete_results": True}
        captured = radar.collect(self.config, self.now, Client())
        self.assertEqual(len(captured["batches"]), 2)
        self.assertEqual(len(captured["warnings"]), 3)

    def test_all_search_failures_do_not_fall_back_to_demo(self):
        class Client:
            sleeper = staticmethod(lambda _: None)
            def search(self, query, count):
                raise radar.RadarError("test outage")
        with self.assertRaisesRegex(radar.RadarError, "所有主题都采集失败"):
            radar.collect(self.config, self.now, Client())

    def test_http_rate_limit_and_auth_errors_do_not_leak_tokens(self):
        for code in (401, 403, 429):
            with self.subTest(code=code):
                def opener(request, timeout):
                    raise HTTPError(request.full_url, code, "bad", {}, None)
                client = radar.GitHubClient("secret-test-token", opener=opener, sleeper=lambda _: None)
                with self.assertRaises(radar.RadarError) as caught:
                    client.search("topic:python", 10)
                self.assertNotIn("secret-test-token", str(caught.exception))

    def test_network_retry_is_bounded(self):
        calls = []
        waits = []
        def opener(request, timeout):
            calls.append(request)
            raise URLError("test offline")
        client = radar.GitHubClient(opener=opener, sleeper=waits.append)
        with self.assertRaises(radar.RadarError):
            client.search("topic:python", 10)
        self.assertEqual(len(calls), 3)
        self.assertEqual(waits, [1, 2])

    def test_http_request_headers_and_parsing(self):
        def opener(request, timeout):
            self.assertEqual(request.get_header("Authorization"), "Bearer test-token")
            self.assertEqual(request.get_header("X-github-api-version"), "2026-03-10")
            self.assertIn("per_page=30", request.full_url)
            return io.BytesIO(b'{"items": [], "incomplete_results": false}')
        result = radar.GitHubClient("test-token", opener=opener).search("topic:ai", 30)
        self.assertEqual(result["items"], [])

    def test_cli_writes_all_formats_and_keeps_demo_state_isolated(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "report"
            result = subprocess.run([sys.executable, str(radar.ROOT / "radar.py"), "--demo",
                "--output", str(out)], capture_output=True, encoding="utf-8",
                env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
            self.assertEqual(result.returncode, 0, result.stderr)
            for suffix in ("md", "html", "json"):
                self.assertTrue((out / ("latest." + suffix)).exists())
            report = radar.read_json(out / "latest.json")
            self.assertTrue(report["demo"])
            self.assertEqual(len(report["repositories"]), 10)
            self.assertTrue((out / "demo-history.json").exists())
            self.assertTrue((out / "capture.json").exists())

    def test_corrupt_history_is_not_silently_replaced(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "history.json"
            original = '{"schema_version":1,"featured":[],"observations":{"1":[{"at":"bad","stars":1}]}}'
            path.write_text(original, encoding="utf-8")
            with self.assertRaises(radar.RadarError):
                radar.load_history(path)
            self.assertEqual(path.read_text(encoding="utf-8"), original)

    def test_cli_overrides_western_console_encoding(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "western-console"
            result = subprocess.run([sys.executable, str(radar.ROOT / "radar.py"), "--demo",
                "--output", str(out)], capture_output=True, encoding="utf-8",
                env={**__import__("os").environ, "PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0"})
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("完成：10 个项目", result.stdout)
            self.assertIn("演示", result.stderr)
            self.assertTrue((out / "latest.md").exists())


if __name__ == "__main__":
    unittest.main()

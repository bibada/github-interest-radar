import copy
import json
from pathlib import Path
import re
import tempfile
import unittest

import radar
from scripts.build_site import build_site, demo_report, validate_live_report


class SiteTests(unittest.TestCase):
    def test_all_eight_language_packs_have_matching_placeholders(self):
        packs = radar.read_json(radar.ROOT / "assets" / "translations.json")
        self.assertEqual(set(packs), {"en", "zh-CN", "ja", "fr", "es", "de", "pt-BR", "ko"})
        reference = packs["en"]["messages"]
        for code, pack in packs.items():
            with self.subTest(code=code):
                self.assertEqual(set(reference), set(pack["messages"]))
                self.assertEqual(set(pack["interests"]), {"ai", "developer", "automation"})
                for key, value in pack["messages"].items():
                    self.assertTrue(isinstance(value, str) and value.strip(), key)
                    self.assertEqual(set(re.findall(r"\{\w+\}", value)),
                                     set(re.findall(r"\{\w+\}", reference[key])), key)

    def test_every_static_translation_marker_has_a_message(self):
        template = (radar.ROOT / "assets" / "report.html").read_text(encoding="utf-8")
        messages = radar.read_json(radar.ROOT / "assets" / "translations.json")["en"]["messages"]
        keys = re.findall(r'data-i18n="([^"]+)"', template)
        self.assertTrue(keys)
        self.assertTrue(set(keys).issubset(messages))

    def test_html_is_self_contained_and_includes_language_switcher(self):
        page = radar.render_html(demo_report())
        self.assertIn('id="locale"', page)
        self.assertIn('id="translations-data"', page)
        self.assertIn('"pt-BR"', page)
        self.assertNotIn('__RADAR_', page)
        self.assertNotRegex(page, r'<script[^>]+src=')
        self.assertNotIn('fetch(', page)
        self.assertIn('interest-radar-favorites-v1', page)

    def test_site_build_separates_real_and_demo_and_keeps_history_unchanged(self):
        original = radar.read_json(radar.ROOT / "reports" / "latest.json")
        history = radar.ROOT / "data" / "history.json"
        before = history.read_bytes()
        with tempfile.TemporaryDirectory() as temp:
            result = build_site(temp)
            self.assertEqual(result["live_projects"], len(original["repositories"]))
            self.assertEqual(result["demo_projects"], 10)
            self.assertEqual(set(p.name for p in Path(temp).iterdir()), {"index.html", "demo.html"})
            for filename, is_demo in (("index.html", False), ("demo.html", True)):
                text = (Path(temp) / filename).read_text(encoding="utf-8")
                data = json.loads(re.search(r'<script id="report-data" type="application/json">(.*?)</script>', text, re.S)[1])
                self.assertIs(data["demo"], is_demo)
                self.assertEqual(data["site_links"]["demo"], "demo.html")
                self.assertEqual(len(data["repositories"]), result["demo_projects"] if is_demo else result["live_projects"])
        self.assertEqual(history.read_bytes(), before)

    def test_demo_data_is_rejected_for_the_live_page_before_writing(self):
        with self.assertRaises(radar.RadarError):
            validate_live_report(demo_report())
        with tempfile.TemporaryDirectory() as temp:
            capture = Path(temp) / "report.json"
            radar.write_json(capture, demo_report())
            output = Path(temp) / "site"
            with self.assertRaises(radar.RadarError):
                build_site(output, capture)
            self.assertFalse(output.exists())

    def test_bad_repository_urls_and_inconsistent_counts_are_rejected(self):
        original = radar.read_json(radar.ROOT / "reports" / "latest.json")
        for mutation in ("repository", "count"):
            with self.subTest(mutation=mutation):
                value = copy.deepcopy(original)
                if mutation == "repository":
                    value["repositories"][0]["full_name"] = "javascript:alert(1)"
                else:
                    value["candidate_count"] = -1
                with self.assertRaises(radar.RadarError):
                    validate_live_report(value)


if __name__ == "__main__":
    unittest.main()

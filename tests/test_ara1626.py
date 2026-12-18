import json
import os
import re
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ara1626_pkg.core import analyze, chart_svg, class_index, demo
from ara1626_pkg.server import make_server
from ara1626_pkg.web import PAGE_HTML

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestCore(unittest.TestCase):
    def test_demo_summary(self):
        res = demo()
        self.assertEqual(res["summary"]["count"], 6)
        self.assertAlmostEqual(res["summary"]["average"], 65.0, places=2)
        self.assertEqual(res["summary"]["top"], "Cerebellum")
        self.assertEqual(res["summary"]["lowest"], "Insula")

    def test_class_thresholds(self):
        self.assertEqual(class_index(75), 0)
        self.assertEqual(class_index(55), 1)
        self.assertEqual(class_index(55 - 1), 2)

    def test_example_and_invalid(self):
        with open(os.path.join(ROOT, "exemplo", "exemplo.json"), encoding="utf-8") as f:
            self.assertEqual(analyze(json.load(f))["summary"]["count"], 6)
        with self.assertRaises(ValueError):
            analyze({"items": []})
        with self.assertRaises(ValueError):
            analyze({"items": [{"name": "x"}]})

    def test_chart_matches_asset(self):
        self.assertEqual(chart_svg(), chart_svg())
        with open(os.path.join(ROOT, "assets", "grafico.svg"), encoding="utf-8") as f:
            self.assertEqual(f.read(), chart_svg())


class TestTrilingual(unittest.TestCase):
    def test_page_dictionaries_equal_keys(self):
        for needle in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage"):
            self.assertIn(needle, PAGE_HTML)
        m = re.search(r"/\*I18N_START\*/(.*)/\*I18N_END\*/", PAGE_HTML, re.S)
        self.assertIsNotNone(m)
        d = json.loads(m.group(1))
        self.assertEqual(sorted(d["en"]), sorted(d["pt"]))
        self.assertEqual(sorted(d["en"]), sorted(d["es"]))
        self.assertGreaterEqual(len(d["en"]), 15)

    def test_readmes_cross_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as f:
                text = f.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, text)


class TestServer(unittest.TestCase):
    def test_health_demo_analyze(self):
        srv = make_server(0)
        port = srv.server_address[1]
        t = threading.Thread(target=srv.serve_forever, daemon=True)
        t.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as r:
                self.assertEqual(json.load(r), {"ok": True, "agente": "ara1626", "porta": 16260})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as r:
                self.assertEqual(json.load(r)["summary"]["count"], 6)
            req = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/review",
                data=json.dumps(demo()["input"]).encode(),
                headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as r:
                self.assertEqual(r.status, 200)
        finally:
            srv.shutdown()


if __name__ == "__main__":
    unittest.main()

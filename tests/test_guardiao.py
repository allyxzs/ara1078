import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from guardiao_pontes.core import assess, chart_svg, demo_bridges, level, light, overall
from guardiao_pontes.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestGuardian(unittest.TestCase):
    def test_demo_ranking(self):
        s = assess(demo_bridges())
        self.assertEqual(s["count"], 5)
        self.assertEqual(s["worst"], "Ponte Aurora")
        self.assertEqual(s["critical"], 1)
        self.assertEqual(s["mean_overall"], 5.86)
        self.assertEqual(s["ranking"][0]["overall"], 8.02)
        self.assertEqual(s["ranking"][0]["dominant"], "overload")
        self.assertEqual(s["ranking"][0]["inspect_within_days"], 0)
        self.assertIn("close_and_inspect", s["ranking"][0]["actions"])
        self.assertEqual(s["ranking"][-1]["level"], "low")

    def test_levels_and_lights(self):
        self.assertEqual(level(8.0), "critical")
        self.assertEqual(level(6.0), "high")
        self.assertEqual(level(4.0), "moderate")
        self.assertEqual(level(1.0), "low")
        self.assertEqual(light(7.5), "red")
        self.assertEqual(light(5.0), "amber")
        self.assertEqual(light(2.0), "green")

    def test_weighted_overall(self):
        b = {"name": "x", "corrosion": 10, "cracks": 0, "overload": 0, "flood_exposure": 0}
        self.assertEqual(overall(b), 3.0)

    def test_errors(self):
        with self.assertRaises(ValueError):
            assess([])
        with self.assertRaises(ValueError):
            assess([{"name": "x", "corrosion": 11, "cracks": 0, "overload": 0, "flood_exposure": 0}])
        with self.assertRaises(ValueError):
            assess([{"corrosion": 1, "cracks": 1, "overload": 1, "flood_exposure": 1}])

    def test_example_and_chart(self):
        with open(os.path.join(ROOT, "exemplo", "pontes.json"), encoding="utf-8") as f:
            data = json.load(f)
        self.assertEqual(assess(data["bridges"])["count"], 5)
        self.assertEqual(chart_svg(demo_bridges()), chart_svg(demo_bridges()))
        self.assertIn("Ponte Aurora", chart_svg(demo_bridges()))

    def test_trilingual_page(self):
        for needle in ('"en":{', '"pt":{', '"es":{', "localStorage", "ara1078-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(needle, PAGE)
        for key in ("title", "subtitle", "matrix", "ranking", "analyze", "limits", "corrosion"):
            self.assertEqual(PAGE.count(f'"{key}":"'), 3, key)

    def test_readmes_trilingual(self):
        for fname in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, fname), encoding="utf-8") as f:
                txt = f.read()
            for link in ("README.pt-BR.md", "README.es.md", "assets/demo.gif", "127.0.0.1:10780"):
                self.assertIn(link, txt, f"{fname} missing {link}")


if __name__ == "__main__":
    unittest.main()

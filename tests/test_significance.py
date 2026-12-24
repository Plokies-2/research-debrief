import importlib.util
import pathlib
import unittest
from decimal import Decimal

script = pathlib.Path(__file__).resolve().parents[1] / "research-result-slides" / "scripts" / "significance.py"
spec = importlib.util.spec_from_file_location("significance", script)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class SignificanceTest(unittest.TestCase):
    def test_cutoffs(self):
        for p, marker in [
            ("0", r"\sig{***}"), ("0.0099999", r"\sig{***}"),
            ("0.01", r"\sig{**}"), ("0.0499999", r"\sig{**}"),
            ("0.05", r"\sig{*}"), ("0.0999999", r"\sig{*}"),
            ("0.10", ""), ("1", ""), (Decimal("1e-12"), r"\sig{***}")
        ]:
            with self.subTest(p=p):
                self.assertEqual(mod.tex_stars(p), marker)

    def test_reject_invalid(self):
        for p in [None, "", ".", "NaN", "Infinity", "-0.1", "1.01", True]:
            with self.subTest(p=p), self.assertRaises(ValueError):
                mod.tex_stars(p)


if __name__ == "__main__":
    unittest.main()

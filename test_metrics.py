import tempfile
import unittest
from pathlib import Path

from check import load, validate
from score import alpha, compare, difference, run

root = Path(__file__).parent
demo = root / "eksempler"


class Metrics(unittest.TestCase):
    def setUp(self):
        self.texts = load(demo / "input.jsonl")
        self.a = load(demo / "A.jsonl", self.texts)
        self.b = load(demo / "B.jsonl", self.texts)

    def test_readme(self):
        lines = list(run(demo))
        self.assertIn(
            "\n".join(lines[:3]), (root / "README.md").read_text(encoding="utf-8")
        )
        self.assertIn("modsat retning", lines[2])
        self.assertIn("1.000", list(compare(self.a, self.a))[1])

    def test_catalog_examples(self):
        folder = demo / "katalog"
        texts = load(folder / "input.jsonl")
        answers = load(folder / "svar.jsonl", texts)
        readme = (root / "README.md").read_text(encoding="utf-8")
        self.assertEqual(len(answers), 8)
        for key, text in texts.items():
            self.assertIn(f"| {key} | {text} |", readme)
        self.assertEqual(answers["03"][2][0][3]["forbehold"], "muligvis")
        self.assertEqual(answers["05"][2][0][3]["udfald"], "ikke_paavist")
        self.assertEqual(answers["06"][2], [])
        self.assertEqual(answers["08"][1][0], ["anlaeg", "huset"])
        self.assertEqual(answers["08"][1][1][2]["datering"], "yngre bronzealder")

    def test_repeated_quote(self):
        record = ["d", [["anlaeg", "høj"], ["anlaeg", "høj", {}, 2]], [], []]
        texts = {"d": "En høj ved en høj."}
        validate(record, texts)
        record[1][1].pop()
        with self.assertRaises(ValueError):
            validate(record, texts)

    def test_order(self):
        self.b["demo"][1].reverse()
        validate(self.b["demo"], self.texts)
        self.assertIn("1.000", list(compare(self.a, self.b))[1])

    def test_unknown_quote(self):
        self.a["demo"][1][0][1] = "huset"
        with self.assertRaises(ValueError):
            validate(self.a["demo"], self.texts)

    def test_bad_relation(self):
        for edge in [
            ["kontekst", 1, 2],
            ["kontekst", 2, 3, {"placering": "I gruben"}],
            ["delmaengde", 1, 1],
        ]:
            self.a["demo"][2] = [edge]
            with self.assertRaises(ValueError):
                validate(self.a["demo"], self.texts)

    def test_category(self):
        self.a["demo"][1][0].append({"bevaring": "måske"})
        with self.assertRaises(ValueError):
            validate(self.a["demo"], self.texts)

    def test_file_coverage(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "svar.jsonl"
            line = (demo / "A.jsonl").read_text(encoding="utf-8")
            for content in ["", line, line * 2]:
                path.write_text(content, encoding="utf-8")
                with self.assertRaises(ValueError):
                    load(path, dict(self.texts, ekstra="En tekst."))

    def test_missing_relation(self):
        edge = ("kontekst", "a", "b")
        nodes = {"a", "b"}
        self.assertEqual(difference(edge, ({"a"}, {}, {})), "endpoint")
        self.assertEqual(
            difference(edge, (nodes, {("kontekst", "b", "a")}, {})), "direction"
        )
        self.assertEqual(
            difference(edge, (nodes, {("delmaengde", "a", "b")}, {})), "type"
        )
        self.assertEqual(difference(edge, (nodes, {}, {})), "absent")

    def test_alpha(self):
        self.assertEqual(alpha([("a", "a"), ("b", "b")]), 1)
        self.assertEqual(alpha([("a", "b"), ("b", "a")]), -0.5)
        self.assertIsNone(alpha([("a", "a")]))

    def test_empty_sets_and_flags(self):
        record = ["demo", [], [], [["unsure", "skår", "Tvivl om typen"]]]
        validate(record, self.texts)
        data = {"demo": record}
        lines = list(compare(data, data))
        self.assertIn("F1 = -", lines[0])
        self.assertIn("unsure 1", lines[-1])

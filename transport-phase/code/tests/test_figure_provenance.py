import csv
import hashlib
import unittest
from collections import Counter
from xml.etree import ElementTree

import generate_figures as figures


class FigureProvenanceTests(unittest.TestCase):
    def setUp(self):
        with (figures.CODE_DIR / "provenance.csv").open(encoding="utf-8", newline="") as source:
            self.rows = [row for row in csv.DictReader(source) if row["record_type"] == "figure"]

    def test_all_legacy_figures_are_classified_and_unchanged(self):
        legacy = (figures.CODE_DIR.parent / "figures").glob("*.svg")
        self.assertEqual({path.stem for path in legacy}, {row["id"] for row in self.rows})
        self.assertEqual(len(self.rows), 35)
        categories = Counter(row["original_figure_category"] for row in self.rows)
        self.assertEqual(categories, {
            "static_concept": 16, "formula_quantitative": 9,
            "educational_numerical": 5, "reported_results": 5,
        })
        for row in self.rows:
            with self.subTest(id=row["id"]):
                original = (figures.CODE_DIR / row["original_path"]).read_bytes()
                self.assertEqual(hashlib.sha256(original).hexdigest(), row["original_sha256"])

    def test_generated_svg_set_matches_provenance_and_parses(self):
        declared = {
            row["id"]: (row["output_path"], row["classification"])
            for row in self.rows if row["output_path"]
        }
        self.assertEqual(set(declared), set(figures.FIGURES))
        self.assertEqual(len(declared), 25)
        outputs = {path for path in figures.DEFAULT_OUTPUT.glob("*.svg")}
        self.assertEqual(outputs, {figures.CODE_DIR / relative for relative, _ in declared.values()})
        for stem, (relative, classification) in declared.items():
            with self.subTest(figure=stem):
                self.assertEqual(figures.FIGURES[stem][0], classification)
                svg = ElementTree.parse(figures.CODE_DIR / relative).getroot()
                self.assertEqual(svg.tag, "{http://www.w3.org/2000/svg}svg")
                self.assertTrue(svg.get("viewBox"))
                self.assertEqual(svg.find("{http://www.w3.org/2000/svg}title").text,
                                 f"{stem} ({classification})")

    def test_generator_rejects_original_output_directory(self):
        with self.assertRaises(ValueError):
            figures.generate(figures.CODE_DIR.parent / "figures")

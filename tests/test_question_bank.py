import json
import unittest
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BANK = json.loads((ROOT / "data/question-bank.json").read_text(encoding="utf-8"))
QUESTIONS = BANK["questions"]
SCALES = BANK["scales"]


class QuestionBankTests(unittest.TestCase):
    def test_pilot_coverage(self):
        for axis, topics in {
            "economic": ["taxation", "markets", "provision", "distribution"],
            "social": ["privacy", "expression", "authority", "state_power"],
        }.items():
            actual = Counter(q["topic"] for q in QUESTIONS if q["axis"] == axis)
            self.assertEqual(actual, Counter(topics * 2))
        self.assertCountEqual(
            [q["id"] for q in QUESTIONS],
            [f"{prefix}{n}" for prefix in "ES" for n in range(1, 9)],
        )

    def test_sources_and_prompts(self):
        items = set()
        for question in QUESTIONS:
            with self.subTest(question=question["id"]):
                source = question["source"]
                local = question["adaptation"]
                follow_up = local["follow_up"]
                self.assertRegex(source["url"], r"^https://.+\.pdf#page=\d+$")
                for field in ("survey", "item", "location", "summary"):
                    self.assertTrue(source[field].strip())
                items.add((source["survey"], source["item"]))
                self.assertIn(source["scale"], SCALES)
                self.assertTrue(question["concept"].strip())
                self.assertTrue(local["interpretation_limit"].strip())
                self.assertTrue(follow_up["trigger"].strip())
                self.assertTrue(local["prompt"].endswith("?"))
                self.assertTrue(follow_up["prompt"].endswith("?"))
        self.assertEqual(len(items), len(QUESTIONS))

    def test_response_codes(self):
        for name, scale in SCALES.items():
            with self.subTest(scale=name):
                if "options" in scale:
                    codes = {int(code) for code in scale["options"]}
                    self.assertEqual(codes, set(range(1, len(codes) + 1)))
                else:
                    self.assertEqual(scale["range"], [1, 10])
                    self.assertEqual(set(scale["anchors"]), {"1", "10"})
                    codes = set(range(1, 11))
                self.assertTrue(codes.isdisjoint(map(int, scale["nonresponse"])))

    def test_survey_scale_assignments(self):
        expected = {
            "tax_share": ["HiLowTax"],
            "ownership": ["Q107"],
            "responsibility": ["Q108"],
            "agreement": ["Redistrb", "MoreWelf", "WrongLaw", "Censor", "StifSent", "Obey"],
            "incentives": ["Q106"],
            "competition": ["Q109"],
            "health_funding": ["NHSstax"],
            "government_right": ["Q196", "Q198"],
            "permission": ["Protest1"],
            "government_system": ["Q235"],
        }
        self.assertEqual(
            {q["source"]["item"]: q["source"]["scale"] for q in QUESTIONS},
            {item: scale for scale, items in expected.items() for item in items},
        )

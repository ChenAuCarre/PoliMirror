import json
import unittest
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
QUESTIONS = json.loads((ROOT / "data/question-bank.json").read_text(encoding="utf-8"))
SCALES = json.loads((ROOT / "data/measurement-scales.json").read_text(encoding="utf-8"))


class QuestionBankTests(unittest.TestCase):
    def test_ids_and_axes(self):
        expected = [f"{prefix}{n}" for prefix in "ES" for n in range(1, 9)]
        self.assertCountEqual([q["id"] for q in QUESTIONS], expected)
        for q in QUESTIONS:
            axis = "economic" if q["id"].startswith("E") else "social"
            self.assertEqual(q["axis"], axis, q["id"])

    def test_topic_coverage(self):
        for axis, topics in {
            "economic": ["taxation", "markets", "provision", "distribution"],
            "social": ["privacy", "expression", "authority", "state_power"],
        }.items():
            actual = Counter(q["topic"] for q in QUESTIONS if q["axis"] == axis)
            self.assertEqual(actual, Counter(topics * 2))

    def test_question_fields(self):
        fields = {
            "id", "axis", "topic", "prompt", "follow_up", "interpretation_limit", "direction"
        }
        for q in QUESTIONS:
            with self.subTest(question=q["id"]):
                self.assertEqual(set(q), fields)
                self.assertIn(q["direction"], (-1, 1))
                follow_up = q["follow_up"]
                self.assertEqual(set(follow_up), {"trigger", "prompt"})
                self.assertTrue(follow_up["trigger"].strip())
                self.assertTrue(q["interpretation_limit"].strip())
                for prompt in (q["prompt"], follow_up["prompt"]):
                    self.assertRegex(prompt, r"^\S.+\?$")


class MeasurementScaleTests(unittest.TestCase):
    def test_one_scale_per_question(self):
        self.assertCountEqual(SCALES.keys(), [q["id"] for q in QUESTIONS])

    def test_positions_and_descriptions(self):
        five_positions = {"E1", "E2", "E3", "E4", "E6", "E7", "S5"}
        for question_id, scale in SCALES.items():
            with self.subTest(question=question_id):
                count = 5 if question_id in five_positions else 3
                self.assertEqual(set(scale), {str(i) for i in range(1, count + 1)})
                descriptions = {label.strip() for label in scale.values()}
                self.assertNotIn("", descriptions)
                self.assertEqual(len(descriptions), count)

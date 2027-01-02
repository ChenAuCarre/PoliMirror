import unittest

from scoring import ScoringEngine


class ScoringTests(unittest.TestCase):
    def setUp(self):
        self.engine = ScoringEngine()

    def record(self, **positions):
        for question_id, position in positions.items():
            self.engine.update(question_id, position)

    def test_all_positions_and_directions(self):
        for questions, expected in [
            ("E1 E2 E3 E4", [1, 0.5, 0, -0.5, -1]),
            ("E5 E8", [1, 0, -1]),
            ("E6 E7 S5", [-1, -0.5, 0, 0.5, 1]),
            ("S1 S2 S3 S4 S6 S7 S8", [-1, 0, 1]),
        ]:
            for question_id in questions.split():
                for position, score in enumerate(expected, start=1):
                    with self.subTest(question=question_id, position=position):
                        engine = ScoringEngine()
                        engine.update(question_id, position)
                        result = engine.assess()
                        axis = result.economic if question_id.startswith("E") else result.social
                        self.assertEqual(axis.coordinate, score)

    def test_equal_weight_per_question_even_within_one_topic(self):
        self.record(E1=5, E8=3, E7=5, S3=1)
        result = self.engine.assess()
        self.assertAlmostEqual(result.economic.coordinate, -1 / 3)
        self.assertEqual(result.social.coordinate, -1)
        self.assertEqual(result.economic.missing_topics, {"provision", "distribution"})

    def test_midpoint_counts_and_unknown_does_not(self):
        self.record(S1=2, S2=1, S3=None)
        result = self.engine.assess()
        self.assertEqual(result.social.coordinate, -0.5)
        self.assertEqual(result.social.missing_topics, {"authority", "state_power"})
        self.assertIsNone(result.economic.coordinate)
        self.assertIsNone(result.profile)

    def test_repetition_correction_and_withdrawal(self):
        self.record(E1=4, E2=1)
        before = self.engine.assess()
        self.record(E1=4)
        self.assertEqual(self.engine.assess(), before)
        self.record(E1=2)
        self.assertEqual(self.engine.assess().economic.coordinate, 0.75)
        self.record(E1=None)
        result = self.engine.assess()
        self.assertEqual(result.economic.coordinate, 1)
        self.assertIn("taxation", result.economic.missing_topics)

    def test_invalid_update_preserves_previous_measurement(self):
        self.record(S1=2)
        before = self.engine.assess()
        invalid = [
            ("X1", None), ("E1", 6), ("S1", 4), ("S1", 0),
            ("S1", True), ("S1", 1.0), ("S1", "1"),
        ]
        for question, value in invalid:
            with self.subTest(question=question, value=value):
                with self.assertRaises(ValueError):
                    self.engine.update(question, value)
                self.assertEqual(self.engine.assess(), before)

    def test_four_topics_on_each_axis_end_the_conversation(self):
        self.record(E1=4, E2=4, E5=3, E6=4, S1=2, S2=1, S3=2, S5=2)
        result = self.engine.assess()
        self.assertEqual(result.economic.coordinate, -0.375)
        self.assertEqual(result.social.coordinate, -0.375)
        self.assertEqual(result.profile, "estimated")
        self.assertEqual(self.engine.assess(finish_requested=True).profile, "estimated")
        self.record(S5=None)
        self.assertIsNone(self.engine.assess().profile)
        self.record(S8=2)
        self.assertEqual(self.engine.assess().profile, "estimated")

    def test_six_answers_in_three_topics_are_insufficient(self):
        self.record(E1=3, E8=2, E2=3, E7=3, E3=3, E5=2, S1=2, S2=2, S3=2, S5=3)
        result = self.engine.assess()
        self.assertEqual(result.economic.missing_topics, {"distribution"})
        self.assertIsNone(result.profile)
        self.assertEqual(self.engine.assess(questions_remaining=False).profile, "provisional")
        self.record(E4=3)
        self.assertEqual(self.engine.assess().profile, "estimated")

    def test_partial_profile_when_an_axis_is_unknown(self):
        self.assertEqual(self.engine.assess(finish_requested=True).profile, "partial")
        self.record(E1=3)
        result = self.engine.assess(questions_remaining=False)
        self.assertEqual(result.profile, "partial")
        self.assertEqual(result.economic.coordinate, 0)
        self.assertIsNone(result.social.coordinate)

    def test_sample_conversation_includes_final_answer(self):
        self.record(E2=5, E3=None, E5=3, E1=4, S1=2)
        self.record(S2=1)
        result = self.engine.assess(finish_requested=True)
        self.assertEqual(result.profile, "provisional")
        self.assertAlmostEqual(result.economic.coordinate, -5 / 6)
        self.assertEqual(result.social.coordinate, -0.5)

import unittest

from question_bank import QUESTIONS
from ranker import Clarification, QuestionRanker, Selection
from scoring import ScoringEngine


def asked(question_id):
    return Selection(question_id, "question", QUESTIONS[question_id]["prompt"])


class RankerTests(unittest.TestCase):
    def setUp(self):
        self.engine = ScoringEngine()
        self.ranker = QuestionRanker(seed=42)
        self.history = []

    def select(self, clarification=None):
        return self.ranker.select(self.engine.assess(), self.history, clarification)

    def test_one_shuffle_per_session(self):
        order = self.ranker.order
        self.assertCountEqual(order, QUESTIONS.keys())
        self.assertEqual(order, QuestionRanker(seed=42).order)
        self.assertNotEqual(order, QuestionRanker(seed=43).order)
        self.assertEqual(self.select(), asked(order[0]))
        self.assertEqual(self.select(), asked(order[0]))

    def test_clear_answers_cover_eight_topics_in_eight_questions(self):
        for seed in range(32):
            ranker = QuestionRanker(seed=seed)
            engine = ScoringEngine()
            history = []
            for _ in range(8):
                item = ranker.select(engine.assess(), history)
                self.assertEqual(item.kind, "question")
                if history:
                    self.assertNotEqual(item.question_id[0], history[-1].question_id[0])
                history.append(item)
                engine.update(item.question_id, 1)
            result = engine.assess()
            self.assertEqual(result.profile, "estimated")
            self.assertIsNone(ranker.select(result, history))

    def test_coverage_beats_alternation_and_ignores_political_direction(self):
        self.history = [asked("E1"), asked("E2"), asked("S1")]
        self.engine.update("E1", 1)
        self.engine.update("E2", 5)
        first = self.select()
        self.assertEqual(first.question_id[0], "S")
        self.assertNotIn(first.question_id, {"S1", "S6"})
        self.engine.update("E1", 5)
        self.engine.update("E2", 1)
        self.assertEqual(self.select(), first)

    def test_skipped_topic_defers_its_alternative_then_returns_to_it(self):
        self.history = [asked("E1"), asked("S1")]
        self.engine.update("S1", 2)
        expected = next(q for q in self.ranker.order if q.startswith("E") and q not in {"E1", "E8"})
        self.assertEqual(self.select(), asked(expected))
        for q in ("E2", "E3", "E4", "S2", "S3", "S5"):
            self.engine.update(q, 1)
        self.assertEqual(self.select(), asked("E8"))

    def test_covered_topics_and_withdrawals(self):
        self.history = [asked("E1")]
        for q in ("E1", "E2", "E3", "E4", "S1", "S2", "S3", "S5"):
            self.engine.update(q, 1)
        self.assertIsNone(self.select())
        self.engine.update("E1", None)
        self.assertEqual(self.select(), asked("E8"))

    def test_falls_back_to_other_axis_when_preferred_axis_exhausted(self):
        self.history = [asked(q) for q in QUESTIONS if q.startswith("E")]
        self.engine.update("S1", 2)
        self.assertIn(self.select().question_id, {"S2", "S3", "S4", "S5", "S7", "S8"})
        for q in ("S2", "S3", "S5"):
            self.engine.update(q, 1)
        self.assertIsNone(self.select())
        self.assertEqual(self.engine.assess(questions_remaining=False).profile, "partial")

    def test_skipping_every_question_terminates_without_repeats(self):
        for _ in QUESTIONS:
            self.history.append(self.select())
        self.assertCountEqual([item.question_id for item in self.history], QUESTIONS.keys())
        self.assertIsNone(self.select())

    def test_cross_topic_stored_follow_up_and_retry(self):
        self.history = [asked("E5")]
        self.engine.update("E5", 3)
        reply = Clarification("E1", "ambiguous", "tax percentage", trigger_matches=True)
        item = self.select(reply)
        self.assertEqual(item.kind, "stored")
        self.assertEqual(item.prompt, QUESTIONS["E1"]["follow_up"]["prompt"])
        self.assertEqual(self.select(reply), item)
        self.assertEqual(len(self.history), 1)
        self.history.append(item)
        self.assertEqual(self.select().question_id[0], "S")

    def test_progress_allows_three_follow_ups_per_id_including_stored(self):
        self.history = [asked("E2")]
        for detail, matches in [("owner", True), ("depots", False), ("ownership split", False)]:
            reply = Clarification("E2", "ambiguous", detail, trigger_matches=matches, made_progress=True)
            item = self.select(reply)
            self.assertEqual(item.kind, "stored" if matches else "personalized")
            self.assertEqual(item.detail, detail)
            if not matches:
                self.assertIsNone(item.prompt)
            self.history.append(item)
        fourth = Clarification("E2", "ambiguous", "conditions", made_progress=True)
        self.assertEqual(self.select(fourth).kind, "question")
        other = Clarification("S1", "ambiguous", "notification")
        self.assertEqual(self.select(other).kind, "personalized")
        self.history.append(self.select(other))
        self.assertEqual(self.select(fourth).kind, "question")

    def test_stop_on_no_progress_repetition_or_resolved_status(self):
        self.history = [asked("E2")]
        self.history.append(self.select(Clarification("E2", "ambiguous", "owner", trigger_matches=True)))
        for reply in [
            Clarification("E2", "ambiguous", "depots", made_progress=False),
            Clarification("E2", "ambiguous", " OWNER ", made_progress=True),
            Clarification("E2", "ambiguous", "operator ownership", trigger_matches=True, made_progress=True),
            Clarification("E2", "ambiguous", "  ", made_progress=True),
            Clarification("E2", "unresolved", "owner"),
            Clarification("E2", "clear"),
        ]:
            with self.subTest(reply=reply):
                self.assertEqual(self.select(reply), self.select())

    def test_finish_and_full_coverage_override_clarification(self):
        reply = Clarification("S1", "ambiguous", "notice")
        result = self.engine.assess(finish_requested=True)
        self.assertIsNone(self.ranker.select(result, [], reply))
        for q in QUESTIONS:
            self.engine.update(q, 1)
        self.assertIsNone(self.select(reply))

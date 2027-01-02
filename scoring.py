"""Equal-weight compass scores for one conversation."""

from dataclasses import dataclass

from question_bank import QUESTIONS, SCALES


@dataclass(frozen=True)
class AxisScore:
    coordinate: float | None
    missing_topics: frozenset[str]


@dataclass(frozen=True)
class Assessment:
    economic: AxisScore
    social: AxisScore
    profile: str | None  # None means the conversation continues.


class ScoringEngine:
    def __init__(self) -> None:
        self._positions: dict[str, int] = {}

    def update(self, question_id: str, position: int | None) -> None:
        """Replace one measurement. An explicit None withdraws it."""
        if question_id not in QUESTIONS:
            raise ValueError(f"Unknown question: {question_id}")
        if position is None:
            self._positions.pop(question_id, None)
            return
        if type(position) is not int or str(position) not in SCALES[question_id]:
            raise ValueError(f"Invalid position for {question_id}: {position!r}")
        self._positions[question_id] = position

    def _axis_score(self, axis: str) -> AxisScore:
        topics = set()
        covered = set()
        scores = []
        for question_id, question in QUESTIONS.items():
            if question["axis"] != axis:
                continue
            topics.add(question["topic"])
            if question_id not in self._positions:
                continue

            covered.add(question["topic"])
            position = self._positions[question_id]
            size = len(SCALES[question_id])
            normalized = 2 * (position - 1) / (size - 1) - 1
            scores.append(question["direction"] * normalized)

        coordinate = sum(scores) / len(scores) if scores else None
        return AxisScore(coordinate, frozenset(topics - covered))

    def assess(
        self, *, finish_requested: bool = False, questions_remaining: bool = True
    ) -> Assessment:
        """Call after applying all answers and corrections from the turn."""
        economic = self._axis_score("economic")
        social = self._axis_score("social")
        profile = None
        if not economic.missing_topics and not social.missing_topics:
            profile = "estimated"
        elif finish_requested or not questions_remaining:
            if economic.coordinate is None or social.coordinate is None:
                profile = "partial"
            else:
                profile = "provisional"
        return Assessment(economic, social, profile)

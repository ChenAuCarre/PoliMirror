"""Select the next question using a fixed session order and delivered prompts."""

from dataclasses import dataclass
from random import Random
from typing import Literal, Sequence

from question_bank import QUESTIONS
from scoring import Assessment


MAX_FOLLOW_UPS = 3


@dataclass(frozen=True)
class Clarification:
    """The interpretation of the combined exchange for one question."""

    question_id: str
    status: Literal["clear", "ambiguous", "unresolved"]
    detail: str = ""
    trigger_matches: bool = False
    made_progress: bool = False


@dataclass(frozen=True)
class Selection:
    question_id: str
    kind: Literal["question", "stored", "personalized"]
    prompt: str | None
    detail: str = ""


def _follow_up(reply: Clarification, history: Sequence[Selection]) -> Selection | None:
    question_id = reply.question_id
    previous = [
        item for item in history
        if item.question_id == question_id and item.kind != "question"
    ]
    detail = reply.detail.strip()
    if reply.status != "ambiguous" or not detail or len(previous) >= MAX_FOLLOW_UPS:
        return None
    if previous and not reply.made_progress:
        return None
    if any(item.detail.casefold() == detail.casefold() for item in previous):
        return None

    if reply.trigger_matches:
        if any(item.kind == "stored" for item in previous):
            return None
        prompt = QUESTIONS[question_id]["follow_up"]["prompt"]
        return Selection(question_id, "stored", prompt, detail)
    return Selection(question_id, "personalized", None, detail)


class QuestionRanker:
    def __init__(self, *, seed: int | None = None) -> None:
        order = list(QUESTIONS)
        Random(seed).shuffle(order)
        self.order = tuple(order)

    def select(
        self,
        assessment: Assessment,
        history: Sequence[Selection],
        clarification: Clarification | None = None,
    ) -> Selection | None:
        """Return a prompt or phrasing request. Only delivered selections enter history."""
        if assessment.profile is not None:
            return None

        attempted = {item.question_id for item in history}
        if clarification is not None:
            if clarification.question_id not in QUESTIONS:
                raise ValueError(f"Unknown question: {clarification.question_id}")
            follow_up = _follow_up(clarification, history)
            if follow_up is not None:
                return follow_up
            attempted.add(clarification.question_id)

        missing = {
            "economic": assessment.economic.missing_topics,
            "social": assessment.social.missing_topics,
        }
        last_axis = QUESTIONS[history[-1].question_id]["axis"] if history else None
        tried_topics = {QUESTIONS[q]["topic"] for q in attempted}
        best = None
        best_priority = None
        for question_id in self.order:
            question = QUESTIONS[question_id]
            axis, topic = question["axis"], question["topic"]
            if question_id in attempted or topic not in missing[axis]:
                continue

            # Equal priorities keep the first candidate in shuffled order.
            priority = (len(missing[axis]), axis != last_axis, topic not in tried_topics)
            if best_priority is None or priority > best_priority:
                best_priority = priority
                best = Selection(question_id, "question", question["prompt"])
        return best

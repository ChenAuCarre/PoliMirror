# Scoring the political compass

The [scoring engine](../scoring.py) calculates each axis independently. Every measured question on an axis has the same weight. Topics determine when to stop asking questions.

## From a position to a coordinate

For position $p$ on a [scale](measurement-scales.md) with $k$ positions, the question’s contribution is

$$
s = d \left( \frac{2(p-1)}{k-1} - 1 \right)
$$

The [question bank](../data/question-bank.json) supplies the direction $d$.

| Direction | Questions | Scores in order of increasing position |
| --- | --- | --- |
| −1 | E1, E2, E3, E4 | 1, 0.5, 0, −0.5, −1 |
| −1 | E5, E8 | 1, 0, −1 |
| +1 | E6, E7, S5 | −1, −0.5, 0, 0.5, 1 |
| +1 | S1, S2, S3, S4, S6, S7, S8 | −1, 0, 1 |

The coordinate is the arithmetic mean of the contributions on that axis. Economic values run from left (−1) to right (+1). Social values run from libertarian (−1) to authoritarian (+1). This follows the practice of aligning item directions and averaging responses in [BSA 40, pp. 14–16](https://natcen.ac.uk/sites/default/files/2023-09/BSA%2040%20Technical%20Details.pdf#page=14). PoliMirror uses its own scales and coverage rule.

A midpoint contributes zero and counts toward coverage. For example, S1 position 2 permits access without immediate notice under specified conditions. The explanation preserves those conditions. Unknown positions contribute nothing to the sum or the count. An axis with no measured positions has no coordinate.

## Coverage and stopping

An axis has sufficient evidence when each of its [four topics](question-bank-review.md#what-the-bank-covers) has at least one measured question. Two answers in one topic both contribute to the mean and cover one topic. Coverage describes the breadth of the conversation.

| Condition | Result |
| --- | --- |
| All four topics covered on both axes | Finish with an estimated profile. |
| Coverage incomplete and the conversation can continue | Ask another question. |
| User finishes or useful questions run out, with some evidence on both axes | Show a provisional profile. |
| User finishes or useful questions run out, with an empty axis | Show a partial profile without a marker. |

## Using the engine

Create one `ScoringEngine` per conversation. Call `update(question_id, position)` for each measurement. A correction replaces the previous position. Pass `None` to withdraw a measurement. An omitted question keeps its previous position. Skips and ambiguous replies need no update. Unknown IDs and invalid positions raise `ValueError`. The dialogue manager retains the supporting words and conditions.

After applying all measurements from the turn, call `assess()`. Pass `finish_requested=True` when the user asks to stop or `questions_remaining=False` when the ranker runs out of useful questions. Each axis reports its coordinate and missing topics. The profile is `None` while the conversation continues, then `estimated`, `provisional` or `partial`.

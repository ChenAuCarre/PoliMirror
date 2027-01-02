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

Each question contributes at most once. A correction replaces its earlier position. A withdrawal removes that contribution and can reopen a topic if it was the only measurement there. Skips and unclear replies leave existing measurements unchanged.

## Coverage and stopping

An axis has sufficient evidence when each of its [four topics](question-bank-review.md#what-the-bank-covers) has at least one measured question. Two answers in one topic both contribute to the mean and cover one topic. The assessment includes all measurements from the final reply, even when the user asks to finish in the same message.

| Condition | Result |
| --- | --- |
| All four topics covered on both axes | Finish with an estimated profile. |
| Coverage incomplete and the conversation can continue | Ask another question. |
| User finishes or useful questions run out, with some evidence on both axes | Show a provisional profile. |
| User finishes or useful questions run out, with an empty axis | Show a partial profile without a marker. |

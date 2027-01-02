# Measurement scales

The [PoliMirror scales](../data/measurement-scales.json) use the same IDs as the [question bank](question-bank-review.md). Each number identifies a description within one question. For example, E1 position 3 means the same tax percentage for everyone. E5 position 3 means accepting higher taxes to increase benefits.

| Positions | Questions | How to choose |
| --- | --- | --- |
| 1–5 | E1, E2, E3, E4, E6, E7, S5 | Use the endpoints when the user explicitly describes the full extent or strength in the label. |
| 1–3 | E5, E8, S1, S2, S3, S4, S6, S7, S8 | Read the middle description carefully. It can express a specific condition, such as restricting moral censorship to minors in S4. |

Use the [initial reply and follow-ups together](chatbot-architecture.md#how-the-chatbot-measures-an-answer). Choose a midpoint only when the user expresses that position. If the exchange leaves the choice unresolved, leave the question unmeasured.

S8 adapts Q235 to ask which major policy decisions require prior legislative approval. The three positions cover all decisions, selected kinds of decisions, or none. A requirement to consult legislators or report to them afterward leaves prior approval open. The original survey also asks about elections.

## Using a scale

[`SCALES`](../question_bank.py) maps a question ID to an ordered set of descriptions. The JSON keys are consecutive strings starting at `"1"`. The [inference service](inference.md#measurements) returns the matching position as an integer and preserves the supporting words and conditions.

The [scoring engine](scoring.md#from-a-position-to-a-coordinate) uses the scale length and the question’s direction to convert that position to a contribution. The [original survey codes](question-bank-review.md#survey-sources-and-measurement-scales) document the source items. Only the PoliMirror positions enter scoring.

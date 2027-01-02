# Question ranker

The [ranker](../ranker.py) shuffles all 16 question IDs once per session. The first ID supplies the opening question. After that, the same assessment, conversation history and clarification result always produce the same selection in that session.

## Choosing a question

Only unasked questions in [uncovered topics](scoring.md#coverage-and-stopping) are eligible. Compare candidates in this order.

1. Prefer the axis with more missing topics. When coverage is equal, switch axes from the last question or follow-up.
2. Within that axis, prefer topics the user has yet to encounter. This gives a skipped topic a break before its second question comes up.
3. Break ties using the session’s shuffled order.

If one axis has no candidates, use the other. The ranker reads topic coverage only. The direction and strength of the user’s views have no effect on selection.

## Clarifying an answer

A [follow-up](chatbot-architecture.md#how-the-chatbot-chooses-a-follow-up) takes priority over a new question. The [inference service](inference.md#clarification) interprets the combined exchange and supplies a `Clarification` for the relevant question ID, which can differ from the last question asked.

| Status | Action |
| --- | --- |
| `clear` | Apply the measurement and continue. |
| `ambiguous` | Identify the missing detail that could change the measurement. |
| `unresolved` | Preserve the user’s words, leave the position unknown and move on. |

The first clarification needs a specific `detail`. Each subsequent one also requires `made_progress`, meaning the reply added relevant information. The inference service flags equivalent or unresolvable ambiguities as `unresolved`. The ranker also rejects a repeated detail, a repeated stored prompt or a fourth follow-up for the same ID.

For an eligible follow-up, the ranker returns a `stored` selection with the bank prompt when `trigger_matches` is true. Otherwise it returns a `personalized` selection with `prompt=None` and the missing detail for [personalized phrasing](inference.md#generate-a-personalized-follow-up). Both kinds count toward the same limit.

## Session integration

Create one `QuestionRanker()` per session. Tests can pass a fixed `seed`. The dialogue manager owns the history of delivered selections.

1. Apply measurements and corrections, then call `assess()` with any finish request. If the assessment has a profile, show it immediately.
2. For help, resume the pending question. For a skip, omit clarification. Neither action adds a follow-up to history.
3. Call `ranker.select(assessment, history, clarification)`. Use an empty history and omit clarification for the opening turn.
4. Append a selection only after delivering the question. A retry reuses the pending selection. If selection returns `None` with no profile, call `assess(questions_remaining=False)` to end the conversation.

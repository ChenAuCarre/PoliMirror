# Question ranker

The [ranker](../ranker.py) shuffles all 16 question IDs once per session. The first ID supplies the opening question. After that, the same assessment, conversation history and clarification result always produce the same selection in that session.

## Choosing a question

Only unasked questions in [uncovered topics](scoring.md#coverage-and-stopping) are eligible. Compare candidates in this order.

1. Prefer the axis with more missing topics. When coverage is equal, switch axes from the last question or follow-up.
2. Within that axis, prefer topics the user has yet to encounter. This gives a skipped topic a break before its second question comes up.
3. Break ties using the session’s shuffled order.

If one axis has no candidates, use the other. The direction and strength of the user’s views have no effect on selection.

## Clarifying an answer

An eligible follow-up takes priority over a new question. The inference service identifies the question that needs clarification. In the [sample conversation](example-conversation.md), a reply about benefits leads to E1’s follow-up on tax rates.

```mermaid
flowchart TD
    Eligible{Eligible for clarification?} -->|No| Next[Select a new question]
    Eligible -->|Yes| Match{Does the stored trigger match?}
    Match -->|Yes| Used{Already asked the stored prompt?}
    Used -->|Yes| Next
    Used -->|No| Stored[Return the prompt from the question bank]
    Match -->|No| Personal[Ask the inference service to phrase the missing detail as a question]
```

The ranker checks the [clarification](inference.md#clarification) against the follow-ups delivered for that question ID.

- The status must be `ambiguous` and the missing `detail` must be specific and new.
- After the first follow-up, the reply must add relevant information (`made_progress`).
- Stored and personalized follow-ups share a limit of three per question.

A `stored` selection carries the bank prompt. A `personalized` selection carries the missing detail and leaves `prompt` empty for the inference service.

## Session integration

Create one `QuestionRanker()` per session. Tests can pass a fixed `seed`. The dialogue manager owns the history of delivered selections.

1. Apply measurements and corrections, then call `assess()` with any finish request. If the assessment has a profile, show it immediately.
2. For help, resume the pending question. For a skip, omit clarification. Neither action adds a follow-up to history.
3. Call `ranker.select(assessment, history, clarification)`. Use an empty history and omit clarification for the opening turn.
4. Append a selection only after delivering the question. A retry reuses the pending selection. If selection returns `None` with no profile, call `assess(questions_remaining=False)` to end the conversation.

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

A follow-up is eligible when a new detail could distinguish between possible positions. After the first follow-up, the user’s reply must also add relevant information.

The limit is three follow-ups per question, counting both stored and personalized prompts. Only delivered follow-ups count. Help requests and retries leave the count unchanged.

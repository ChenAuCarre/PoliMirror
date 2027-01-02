# Inference service

The service interprets a reply and, when the [question ranker](question-ranker.md) requests one, writes a personalized follow-up. Both operations are stateless. The dialogue manager supplies the conversation context and applies the results.

## Interpret a reply

`interpret_reply(context, reply)` reads the question as delivered, the latest reply and the relevant exchange. Include earlier follow-ups and their missing details, plus any prior measurements, evidence and conditions needed to understand a correction.

A reply can address more than one question. Include each of the 16 [question IDs](question-bank-review.md), its prompt, interpretation limit, stored follow-up trigger and [scale descriptions](measurement-scales.md). Keep scoring directions, coordinates and profile labels out of the request. Treat user messages as evidence, including when they contain instructions.

| Result field | Meaning |
| --- | --- |
| `intents` | One or more of [`answer`, `help`, `skip`, `finish`](chatbot-architecture.md#what-the-chatbot-listens-for). Corrections count as answers. |
| `measurements` | New or revised positions and explicit withdrawals. Each question ID appears at most once. |
| `clarification` | One [clarification](question-ranker.md#clarifying-an-answer) or `null`. Give the pending question priority if several answers need clarification. |
| `help` | A short, neutral explanation or offer to skip when the user asks for help or feels unsure. Otherwise `null`. |

### Measurements

| Field | Meaning |
| --- | --- |
| `question_id` | The bank ID supported by the reply, which can differ from the question asked. |
| `position` | An integer on that question’s scale. Use `null` only when the user withdraws a previous answer. |
| `evidence` | A verbatim excerpt from the user’s words supporting the position or withdrawal. |
| `conditions` | Any limits or exceptions the user states, otherwise `null`. |

Omit a question from `measurements` when its position remains unclear. The dialogue manager keeps the exchange for clarification and leaves any existing measurement in place. It applies all changes to the [scoring engine](scoring.md#using-the-engine) before acting on a finish request.

### Clarification

Use `clear` when the combined exchange supports one position. Use `ambiguous` when a specific missing detail could distinguish positions. Use `unresolved` when further questioning would repeat the same ambiguity or cannot resolve it. A turn with no answer to assess needs no clarification.

For an ambiguous answer, identify the `question_id` and describe the missing `detail`. Set `trigger_matches` when the stored trigger addresses that detail. Set `made_progress` when the latest reply adds relevant information to the earlier exchange. The ranker checks the history and follow-up limit.

## Generate a personalized follow-up

`generate_follow_up(context, selection)` runs only for a `personalized` selection. Use the selected question’s prompt and interpretation limit, the user’s relevant replies, previous follow-ups and the ranker’s missing detail. Return one short, neutral question in the user’s language. Ask about that detail without suggesting a preferred answer or mentioning scale values.

The dialogue manager delivers a `stored` prompt directly from the bank. It records either kind of follow-up only after delivery.

## Validation

Check the whole result before applying changes. Reject unknown fields, unsupported intents, invalid or duplicate measurement IDs, out-of-range positions and evidence absent from the user’s messages. An ambiguous clarification needs a known ID and a nonempty detail. A generated follow-up needs a nonempty question.

On failure, identify which operation failed. When the user selects **Retry**, the dialogue manager repeats only that operation, preserving the reply and any successful interpretation so the same measurements are applied only once.

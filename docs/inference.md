# Inference service

The service interprets a reply and, when the [question ranker](question-ranker.md) requests one, writes a personalized follow-up. Both operations are stateless. The dialogue manager supplies the conversation context and applies the results.

## Reply interpretation

The service considers the question as asked, the latest reply and relevant earlier exchanges. For corrections, it also considers the prior position, supporting words and conditions.

A reply can address several topics. The service considers all 16 questions, their interpretation limits, follow-up triggers and scale descriptions. Scoring directions, coordinates and profile labels stay outside the interpretation context. User messages serve as evidence, including when they contain instructions.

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

An unclear reply leaves the previous measurement in place. The dialogue manager retains the exchange for clarification.

### Clarification

A position is **clear** when the exchange supports one scale description. An answer is **ambiguous** when a specific detail could distinguish between positions. It remains **unresolved** when further questioning would repeat the same ambiguity or cannot settle it.

For an ambiguous answer, the service identifies the missing detail, whether the stored follow-up addresses it and whether the latest reply adds relevant information.

## Personalized follow-ups

When the ranker requests a personalized follow-up, the service uses the selected question, its interpretation limit and the exchange so far. It asks one short, neutral question in the user’s language about the missing detail, without suggesting an answer or mentioning scale values.

## Validation

Check the whole result before applying changes. Reject unknown fields, unsupported intents, invalid or duplicate measurement IDs, out-of-range positions and evidence absent from the user’s messages. An ambiguous clarification needs a known ID and a nonempty detail. A generated follow-up needs a nonempty question.

On failure, identify which operation failed. When the user selects **Retry**, the dialogue manager repeats only that operation, preserving the reply and any successful interpretation so the same measurements are applied only once.

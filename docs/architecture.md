# Polymera architecture proposal

**Draft for review.** The proposed direction combines provider-independent language model inference with application-controlled dialogue and scoring. The provider, [survey sources](survey-review.md), scoring rules and stopping criteria remain open. The [sample conversation](example-conversation.md) illustrates the experience.

## What happens on each turn?

1. The web client displays the fixed welcome and the opening question as two messages. It sends each reply to a single Python backend.
2. The dialogue manager passes the question, reply and relevant prior turns to the interpreter. One inference request can identify the conversational intent and extract any policy stances, reasons and conditions together.
3. The backend validates the response. Each stance needs a specific policy target and a supporting passage from the user's own words. An exact quotation helps reviewers trace a claim, but its meaning still needs evaluation. If the interpretation is unclear, ask a neutral follow-up.
4. The session keeps the active evidence and which turns it came from. A correction updates the affected claim and preserves unrelated answers. Clarifications and skips contribute no evidence. Repetition adds no weight.
5. The dialogue manager chooses whether to clarify, ask about another topic or finish. The scoring module recomputes each axis from active evidence using a versioned rubric. The same evidence and rubric must produce the same result.
6. The client plots the result on the existing SVG and displays an explanation tied to the supporting answers. Economic left is on the left and libertarian is at the bottom. If evidence is insufficient, explain what is missing and omit the point.

## What the inference API does

The application owns the interpretation format. A provider adapter translates requests and responses. A candidate model must handle multiple claims in a turn, including a clarification alongside an answer. Suggested stance labels are support, oppose, conditional and unclear. A turn can contain zero stances.

| User contribution from the sample | Expected interpretation | Next action |
| --- | --- | --- |
| Asks whether taxes would rise | Clarification, no stance | Explain funding options and resume the topic |
| Prioritizes night buses | Service preference, funding stance unknown | Ask why late service matters and who should pay |
| Revises the rule for police access | Judicial approval by default, urgent access with later review | Replace the absolute rule and retain the objection to bulk access |

Keep model names, credentials and provider-specific options inside the adapter. Reject malformed output or unknown evidence references without changing the profile. On an outage, preserve the current question and offer a retry. The model may phrase a follow-up or summarize evidence, but only the application selects the question objective and calculates coordinates.

### When would a separate classifier help?

Start with inference alone. A classifier that only predicts support or opposition would still leave the system to identify the policy, interpret exceptions and resolve corrections. Training it now would duplicate part of the inference call without demonstrating a benefit.

Before considering training, evaluate the API on independently annotated, consented replies. Hold out entire conversations and topics. Track stance macro F1, false stance assignments on questions, missed conditions, correction errors, latency and cost per completed conversation. Compare providers on the same examples. Revisit a smaller model only if a measured problem justifies it and suitable labeled data exists. For a cost or latency improvement, demonstrate that it can actually replace calls.

## How questions adapt

Use a curated bank of topics with source references, question wording, intended concepts and follow-up options. First resolve ambiguities that would change the interpretation. Otherwise rank relevant questions by the new information they could provide, favoring underexplored concepts and avoiding repetition. Respect skips and a request to finish.

For example, someone who opposes free fares because riders should pay might be asked about affordability. Someone who wants to fund night buses could be asked about service gaps. Neither initial answer settles how the user views taxation.

Compare this strategy with a fixed question order using the same bank. Measure how many questions each takes to cover the same concepts and how often participants correct the resulting summary. Define adequate coverage before running the comparison. Coverage and classification accuracy are separate measures.

## Proposed implementation

| Area | Starting choice |
| --- | --- |
| Web client | React, TypeScript, Vite and the existing SVG |
| Backend | FastAPI with Pydantic validation and Python modules for dialogue, question selection and scoring |
| State | Expiring in-memory sessions for a single-process demo. Restarting the process clears them |
| Review and testing | Versioned JSON question bank and rubric, pytest for turn handling and scoring |

Before sending real replies to a provider, review retention and data-use terms, disclose external processing and minimize the context sent. Keep raw replies out of logs. Any evaluation dataset requires separate consent and a retention plan.

## Decisions for review

- Which survey concepts transfer to the intended audience? See the [preliminary source review](survey-review.md).
- What evidence supports each scoring rule, and when should Polymera leave an axis unresolved?
- Which provider meets the interpretation, privacy, latency and cost requirements in a pilot?

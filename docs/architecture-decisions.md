# PoliMirror architecture decisions

See the [technical architecture](architecture.md) for the runtime design and interfaces.

## Accepted for the first release

**Use provider-independent inference for stance classification.** The same request can identify the policy, stance, reasons and exceptions. A separate classifier would duplicate part of that work while leaving the rest of the request in place. The first release excludes model training and fine-tuning.

**Keep dialogue and scoring in the application.** The model proposes interpretations. The application chooses question objectives and computes the result. Fixed evidence and a fixed rubric must reproduce the same scores. Model interpretations can still vary, so evaluate them separately.

## Open questions

| Decision | Evidence needed before selection |
| --- | --- |
| Inference provider | Compare providers on the same independently annotated, consented replies. Hold out entire topics and conversations. Track stance macro F1, false stance assignments on questions, missed conditions, correction errors, latency and cost per completed conversation. Review retention and data-use terms. |
| Question sources | Review fit, audience, wording and permissions for each candidate in the [survey review](survey-review.md). Neither survey is approved yet. |
| Rubric and stopping rule | Define what counts as independent evidence for each axis and when to leave it unresolved. Review mixed and conditional answers with human annotators. Coverage alone cannot establish accuracy. |
| Question ranking | Compare adaptive selection with a fixed order using the same bank. Define coverage in advance, then measure questions needed for comparable coverage and how often participants correct their summaries. |

Use the fictional sample for functional checks only. Any participant evaluation requires consent and a retention plan. Synthetic responses are excluded from the evaluation dataset.

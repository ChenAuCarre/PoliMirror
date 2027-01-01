# PoliMirror question bank review

**Recommendation for the first implementation.** Start with six candidate items from British Social Attitudes (BSA) and the World Values Survey (WVS). Review them as a small conversational pilot before expanding the bank. The repository currently has a [sample conversation](example-conversation.md) and a [survey review](survey-review.md). It has no executable question bank or approved scoring key.

The questions below are proposed English dialogue prompts written for PoliMirror. The source links identify the underlying survey concepts. No questionnaire text, respondent records or simulated answers are imported.

## Economic questions

| ID and source | Proposed opening question | When to follow up | Limit on interpretation |
| --- | --- | --- | --- |
| E1 · [BSA 37, p. 17, Table 8](https://natcen.ac.uk/sites/default/files/2023-08/bsa37_social-inequality-in-england-and-scotland_0.pdf#page=17) | How should the percentage of income people pay in tax change as their income rises, if at all? | If someone says higher earners should pay more, ask “Do you mean a larger amount, a higher percentage, or both?” | People can pay a larger amount at the same rate. Keep a preference for funding buses specific to transport until the user generalizes it. |
| E2 · [WVS 7, Q107, p. 8](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=8) | Who should own the buses and depots in a city transport system, and why? | If the answer concerns running routes, ask “Would you want the operator to own the vehicles too?” | Contracting out a route leaves ownership open. A view about buses may differ from a view about industry generally. |
| E3 · [WVS 7, Q108, p. 8](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=8) | When someone cannot cover basic living costs, how should responsibility be shared between the individual and government? | If help depends on circumstances, ask “Which circumstances would change what you expect each side to do?” | Record conditions and shared responsibility. Support for one benefit cannot establish a position on every service. |

## Social questions

| ID and source | Proposed opening question | When to follow up | Limit on interpretation |
| --- | --- | --- | --- |
| S1 · [WVS 7, Q198, p. 14](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=14) | When, if ever, should authorities be able to obtain someone’s travel records without telling them? | If the user mentions a warrant, ask “When should the person find out, if at all?” | Judicial approval and notice to the person are separate safeguards. Q198 concerns collection without the person’s knowledge. |
| S2 · [BSA 34, pp. 10–11, Table 1](https://natcen.ac.uk/sites/default/files/2023-08/bsa34_civil-liberties_final.pdf#page=10) | What limits, if any, should a city place on public meetings opposing its policies? | If opposition from residents is mentioned, ask “What would justify cancelling a meeting?” | Distinguish objections to a viewpoint from safety concerns. A right to meet does not settle entitlement to a particular venue. |
| S3 · [BSA 40, WrongLaw, p. 15](https://natcen.ac.uk/sites/default/files/2023-09/BSA%2040%20Technical%20Details.pdf#page=15) | How should someone decide whether to follow a law they believe is unjust? | If the user gives one example, ask “What would change your answer in another case?” | Separate a judgment about the duty to obey from a prediction of punishment or personal risk. |

## How the sample should drive selection

Keep the free-fares opener as an **unscored conversation starter**. It can reveal a concern about affordability, service frequency or public spending. None of those alone answers E1.

1. The user asks about taxes. Explain the funding trade-off and return to the topic. No stance has been expressed.
2. The user later specifies a higher income share for higher earners. Record transport-specific evidence for E1. Ask about broader taxes only if that distinction matters.
3. Competitive bids concern operation. Use E2 to clarify ownership before treating that concept as covered. E3 offers a different setting if the conversation is too concentrated on transport.
4. The emergency exception modifies the approval rule. Keep the objection to bulk access. S1 remains unresolved on notification.
5. The public hall example supplies conditional evidence about assembly. S2 is a closer match than media censorship. Avoid repeating a question already answered.

The transcript alone leaves ownership and notification open. Its illustrated dot should not become an expected test score.

## What to extract and what to define

| Record | Fields | Origin |
| --- | --- | --- |
| Source item | Survey, edition, language, item ID or table locator, page, URL, response options in order, missing codes and reuse status | Extract from a specific questionnaire or codebook. A report table can identify a candidate while exact coding is pending. |
| Dialogue question | Stable local ID, source reference, concept, proposed axis, opening prompt, follow-up triggers, scope and exclusions | Curate and review in PoliMirror. Keep several prompts for one concept linked to avoid duplicate evidence. |
| Turn interpretation | Intents, target, stance, reason, conditions, supporting passage and ID of any revised claim | Produce at runtime from the user's reply and relevant context. |
| Scoring rule | Eligible evidence, direction, weight and minimum coverage | Review separately. No values are assigned in this pilot. |

The two surveys provide topics and structured response options. They do not label conversational intents. Keep the following shared vocabulary in the dialogue module so every question supports the same actions.

| Intent | Expected behavior |
| --- | --- |
| `answer` | Extract each explicit claim with its scope and supporting words. |
| `clarify` | Explain a term or assumption and resume the pending question. |
| `explain_question` | Explain why the topic matters without implying a preferred answer. |
| `uncertain` | Preserve uncertainty and offer clarification or a skip. |
| `revise` | Update the referenced claim. Ask which claim if the reference is ambiguous. |
| `skip` | Move on without adding evidence for the skipped question. |
| `finish` | End questioning and explain any gaps. |

Allow multiple intents per reply. A clarification can accompany an answer. Only explicit claims contribute evidence. Conditional support is a stance with a condition. Uncertainty, refusal and an explicitly neutral position must remain distinct.

## Checks before extraction

- **Lock the edition.** E1 and S2 currently have report locators. Confirm questionnaire identifiers and codebooks before importing numerical response codes. E1 compares income shares, whereas Table 7 asks about current tax levels.
- **Preserve direction.** WVS Q107 runs from private to government ownership, Q108 from government to individual responsibility. Q198 runs from allowing to rejecting the power. Keep missing responses outside the scale. Never convert raw option numbers directly to compass coordinates.
- **Exclude misleading matches.** [WVS Q211, p. 15](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=15) asks about personal participation in demonstrations. It cannot answer whether someone supports other people's right to assemble.
- **Check reuse.** Review [NatCen’s terms](https://natcen.ac.uk/terms-use) and [WVS data conditions](https://www.worldvaluessurvey.org/web/wvs-timeseries) for the intended use. Dataset access alone does not establish permission to republish item text. Keep the public inventory limited to references, concepts and original prompts pending review.
- **Pilot before scoring.** Have reviewers check the source mappings and ask consenting participants how they understood each prompt. Test mixed intents, corrections and unsupported inferences before expanding the bank.

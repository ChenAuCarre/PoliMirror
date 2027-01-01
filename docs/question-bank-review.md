# PoliMirror question bank

The pilot pairs six survey items with open-ended questions and follow-ups written for PoliMirror. E1–E3 and S1–S3 are local question IDs. Each row links to the source behind the question.

## Survey sources

| Survey | What it contributes | How to read the responses |
| --- | --- | --- |
| British Social Attitudes (BSA) | Tax shares (E1), public meetings (S2) and obedience to law (S3) | [BSA 40](https://natcen.ac.uk/sites/default/files/2023-09/BSA%2040%20Technical%20Details.pdf#page=14) describes separate economic and social scales. E1 and S2 come from other reports and need their own response codes. |
| World Values Survey (WVS), Wave 7 | Ownership (E2), responsibility for basic needs (E3) and privacy (S1) | Higher values favor government ownership on Q107, individual responsibility on Q108 and tighter limits on covert collection on Q198. |

Survey codes describe the original response options. PoliMirror’s scoring rubric remains open. The pilot uses no respondent records or synthetic training or evaluation data.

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

## How the bank guides a conversation

The [sample conversation](example-conversation.md) opens with an unscored question about free fares. Asking whether taxes would rise reveals no political stance. Later, the user favors a higher tax rate for higher earners to fund buses. That gives E1 a transport-specific answer.

A preference for private operators leaves E2 open. When the ranker selects the ownership follow-up, the chatbot can use the stored wording or ask DeepSeek to phrase it in context. If generation fails, the chatbot uses the stored question. The [chatbot architecture](chatbot-architecture.md) explains how it handles replies and corrections.

## What to extract and what to define

| Record | Contents |
| --- | --- |
| Source catalogue | Survey, edition, language, item ID or table reference, page, URL, ordered response codes, missing values, interviewer instructions, routing and reuse status |
| Conversational question bank | Local ID, source reference, concept, axis, prompt, follow-up trigger, optional objective, fallback wording and limits on interpretation |

Start with the six source records. E1 and S2 currently cite report tables. Leave unverified codes and routing rules unknown until the questionnaire confirms them. Keep missing responses separate from neutral answers.

Survey routing follows fixed rules, such as the branch on [BSA 42, page 18](https://natcen.ac.uk/sites/default/files/2025-07/BSA%2042%20Full%20Questionnaire.pdf#page=18). PoliMirror defines [conversational intents](chatbot-architecture.md#what-the-chatbot-listens-for) separately and selects follow-ups based on the user’s reasoning.

The public catalogue uses references and original prompts. Check [NatCen’s terms](https://natcen.ac.uk/terms-use) and [WVS data conditions](https://www.worldvaluessurvey.org/web/wvs-timeseries) before reproducing survey materials.

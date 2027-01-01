# PoliMirror question bank

The pilot pairs six survey items with open-ended questions and follow-ups written for PoliMirror. E1–E3 and S1–S3 are local question IDs. Each row links to the source behind the question.

## Survey sources

- **British Social Attitudes (BSA)** supplies concepts for taxation, public meetings and obedience to law. The [BSA 40 scales](https://natcen.ac.uk/sites/default/files/2023-09/BSA%2040%20Technical%20Details.pdf#page=14) apply to the original survey items.
- **World Values Survey (WVS), Wave 7** supplies concepts for ownership, responsibility for basic needs and privacy. Higher response codes point toward government ownership on Q107 and individual responsibility on Q108. Survey numbers cannot be used directly as compass scores.

## Economic questions

| ID and source | Proposed opening question | When to follow up | Limit on interpretation |
| --- | --- | --- | --- |
| E1 · [BSA 37, p. 17, Table 8](https://natcen.ac.uk/sites/default/files/2023-08/bsa37_social-inequality-in-england-and-scotland_0.pdf#page=17) | How should the percentage of income people pay in tax change as their income rises, if at all? | If someone says higher earners should pay more, ask “Do you mean a larger amount, a higher percentage, or both?” | A larger payment can reflect the same tax rate. |
| E2 · [WVS 7, Q107, p. 8](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=8) | Who should own the buses and depots in a city transport system, and why? | If the answer concerns running routes, ask “Would you want the operator to own the vehicles too?” | Operating a route and owning the buses are separate decisions. |
| E3 · [WVS 7, Q108, p. 8](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=8) | When someone cannot cover basic living costs, how should responsibility be shared between the individual and government? | If help depends on circumstances, ask “Which circumstances would change what you expect each side to do?” | Keep conditions specific to the benefit discussed. |

## Social questions

| ID and source | Proposed opening question | When to follow up | Limit on interpretation |
| --- | --- | --- | --- |
| S1 · [WVS 7, Q198, p. 14](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=14) | When, if ever, should authorities be able to obtain someone’s travel records without telling them? | If the user mentions a warrant, ask “When should the person find out, if at all?” | A warrant leaves notification unresolved. |
| S2 · [BSA 34, pp. 10–11, Table 1](https://natcen.ac.uk/sites/default/files/2023-08/bsa34_civil-liberties_final.pdf#page=10) | What limits, if any, should a city place on public meetings opposing its policies? | If opposition from residents is mentioned, ask “What would justify cancelling a meeting?” | Separate objections to a viewpoint from safety concerns. |
| S3 · [BSA 40, WrongLaw, p. 15](https://natcen.ac.uk/sites/default/files/2023-09/BSA%2040%20Technical%20Details.pdf#page=15) | How should someone decide whether to follow a law they believe is unjust? | If the user gives one example, ask “What would change your answer in another case?” | Fear of punishment does not imply a duty to obey. |

## First implementation

Use one JSON file with six entries matching the tables above. Each entry holds its ID, survey reference and link, axis, concept, prompt, follow-up trigger, stored follow-up and interpretation limit. Record the original response options and routing only where verified. E1 and S2 currently cite report tables.

The [sample conversation](example-conversation.md) starts with an unscored question about fares. The [chatbot](chatbot-architecture.md) chooses follow-ups based on the reply.

Use original prompts and source links. No respondent data is needed. Check [NatCen’s terms](https://natcen.ac.uk/terms-use) and [WVS data conditions](https://www.worldvaluessurvey.org/web/wvs-timeseries) before reproducing survey materials.

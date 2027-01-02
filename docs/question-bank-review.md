# PoliMirror question bank

The [question bank](../data/question-bank.json) contains eight economic questions (E1–E8) and eight social questions (S1–S8). Each question is open-ended and includes a conditional follow-up.

## What the bank covers

| Axis | Topic | First question | Second question |
| --- | --- | --- | --- |
| Economic | Taxation | E1 Tax shares by income | E8 Health service funding |
| Economic | Markets | E2 Bus and depot ownership | E7 Business competition |
| Economic | Provision | E3 Responsibility for basic needs | E5 Welfare spending |
| Economic | Distribution | E4 Income redistribution | E6 Rewards for effort |
| Social | Privacy | S1 Access to travel records without notice | S6 Public surveillance cameras |
| Social | Expression | S2 Protest meetings | S4 Media censorship |
| Social | Authority | S3 Obeying unjust laws | S7 Obedience in schools |
| Social | State power | S5 Sentence severity | S8 Prior legislative approval |

## Reading an entry

The JSON file is a list of questions. Each has seven fields.

| Field | Use |
| --- | --- |
| `id` | Track answered and skipped questions across rephrasings. |
| `axis` | Identify economic and social questions. |
| `topic` | Find a topic the conversation has yet to cover. |
| `direction` | Orient the [score](scoring.md) on its axis using +1 or −1. |
| `prompt` | Ask the opening question for this item. |
| `follow_up` | Use the stored `prompt` when its `trigger` matches. If a different point needs clarification, [generate a personalized follow-up](chatbot-architecture.md#how-the-chatbot-chooses-a-follow-up). |
| `interpretation_limit` | Identify what the reply leaves unresolved. |

In the [sample conversation](example-conversation.md), the user wants private companies to bid for bus routes. E2’s follow-up asks who should own the vehicles. The user chooses the city and leaves depot ownership open.

## Measuring an answer

The [PoliMirror scales](../data/measurement-scales.json) use the same IDs as the question bank. Each number identifies a description within one question. For example, E1 position 3 means the same tax percentage for everyone. E5 position 3 means accepting higher taxes to increase benefits.

| Positions | Questions | How to choose |
| --- | --- | --- |
| 1–5 | E1, E2, E3, E4, E6, E7, S5 | Use the endpoints when the user explicitly describes the full extent or strength in the label. |
| 1–3 | E5, E8, S1, S2, S3, S4, S6, S7, S8 | Read the middle description carefully. It can express a specific condition, such as restricting moral censorship to minors in S4. |

Use the [initial reply and follow-ups together](chatbot-architecture.md#how-the-chatbot-measures-an-answer). Choose a midpoint only when the user expresses that position. If the exchange leaves the choice unresolved, use `null`.

S8 adapts Q235 to ask which major policy decisions require prior legislative approval. The three positions cover all decisions, selected kinds of decisions, or none. A requirement to consult legislators or report to them afterward leaves prior approval open. The original survey also asks about elections.

Run `python3 -B -m unittest discover -s tests` from the repository root to check the bank, scales and scoring engine offline.

## Survey sources and measurement scales

The tables summarize the original items and response codes. Follow the item links for exact wording. PoliMirror asks open-ended adaptations.

### British Social Attitudes

| ID | Survey item | Original scope | Scale |
| --- | --- | --- | --- |
| E1 | [2019 HiLowTax](https://doc.ukdataservice.ac.uk/doc/8772/mrdoc/pdf/8772_bsa_2019_capi_documentation_combined.pdf#page=180), Q8a | Compare the share of income that high and low earners should pay in taxes. | Tax share |
| E4 | [2022 Redistrb](https://doc.ukdataservice.ac.uk/doc/9283/mrdoc/pdf/9283_bsa_2022_documentation_questionnaire.pdf#page=84), LeftRight row 1 | Agreement that government should shift income from better-off households to poorer ones. | Agreement |
| E5 | [2022 MoreWelf](https://doc.ukdataservice.ac.uk/doc/9283/mrdoc/pdf/9283_bsa_2022_documentation_questionnaire.pdf#page=84), Welfare2 row 2 | Support for expanding benefits for people in poverty even at the cost of higher taxes. | Agreement |
| E8 | [2022 NHSstax](https://doc.ukdataservice.ac.uk/doc/9283/mrdoc/pdf/9283_bsa_2022_documentation_questionnaire.pdf#page=45), NHSPrinciples1 row 3 | Should taxation remain the primary funding source for the British National Health Service? | NHS funding |
| S2 | [2016 Protest1](https://doc.ukdataservice.ac.uk/doc/8252/mrdoc/pdf/8252_bsa_2016_documentation.pdf#page=148), Q2a | Should people and organisations be allowed to hold public meetings protesting government action? | Permission |
| S3 | [2022 WrongLaw](https://doc.ukdataservice.ac.uk/doc/9283/mrdoc/pdf/9283_bsa_2022_documentation_questionnaire.pdf#page=84), LibAuth row 5 | Agreement with an unconditional obligation to obey even a law considered wrong. | Agreement |
| S4 | [2022 Censor](https://doc.ukdataservice.ac.uk/doc/9283/mrdoc/pdf/9283_bsa_2022_documentation_questionnaire.pdf#page=84), LibAuth row 6 | Agreement that protecting public morals requires censoring films and magazines. | Agreement |
| S5 | [2022 StifSent](https://doc.ukdataservice.ac.uk/doc/9283/mrdoc/pdf/9283_bsa_2022_documentation_questionnaire.pdf#page=84), LibAuth row 2 | Agreement that penalties for breaking the law should become harsher. | Agreement |
| S7 | [2022 Obey](https://doc.ukdataservice.ac.uk/doc/9283/mrdoc/pdf/9283_bsa_2022_documentation_questionnaire.pdf#page=84), LibAuth row 4 | Agreement that schools should teach obedience to authority. | Agreement |

- **Tax share** — 1 much higher share, 2 higher share, 3 equal share, 4 lower share, 5 much lower share.
- **Agreement** — 1 strong agreement, 2 agreement, 3 neither agreement nor disagreement, 4 disagreement, 5 strong disagreement.
- **NHS funding** — 1 definitely apply, 2 probably apply, 3 probably reject, 4 definitely reject.
- **Permission** — 1 definitely allow, 2 probably allow, 3 probably prohibit, 4 definitely prohibit.

E1 appeared in self-completion versions B and C, S2 in A and C. Both use 8 for “can’t choose”. [BSA 37, Table 8](https://natcen.ac.uk/sites/default/files/2023-08/bsa37_social-inequality-in-england-and-scotland_0.pdf#page=17) reports the five tax shares. [BSA 34, Table 1](https://natcen.ac.uk/sites/default/files/2023-08/bsa34_civil-liberties_final.pdf#page=10) combines the two responses in favor of allowing meetings.

The 2022 survey asked the agreement items in versions 1–12 and E8 in versions 5–6. Code 8 means “don’t know” and 9 means the respondent declined. The [variable list](https://doc.ukdataservice.ac.uk/doc/9283/mrdoc/pdf/9283_bsa_2022_variable_list.pdf) uses `Redistrib` for `Redistrb`, `Morewelf` for `MoreWelf` and `NHSTax` for `NHSstax`.

[BSA 40, pp. 14–16](https://natcen.ac.uk/sites/default/files/2023-09/BSA%2040%20Technical%20Details.pdf#page=14) explains how the left–right, welfarism and libertarian–authoritarian indices combine responses. For example, 1 on WrongLaw means strong agreement with unconditional obedience. The published index places the authoritarian end at 5.

### World Values Survey, Wave 7

| ID | Survey item | Original scope | Scale |
| --- | --- | --- | --- |
| E2 | [Q107](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=8), Card 9 | Which form of ownership should expand across business and industry? | 1–10, from more private ownership to more government ownership |
| E3 | [Q108](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=8), Card 9 | Who should take greater responsibility for providing for people? | 1–10, from government provision for everyone to individuals providing for themselves |
| E6 | [Q106](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=8), Card 9 | Preference between narrowing income gaps and strengthening incentives for individual effort. | 1–10, from narrower income gaps to stronger rewards for effort |
| E7 | [Q109](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=9), Card 9 | Judgment of whether competition is beneficial or harmful. | 1–10, from beneficial competition to harmful competition |
| S1 | [Q198](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=14), Government rights | Should the national government be entitled to gather information about any resident without their knowledge? | Government powers |
| S6 | [Q196](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=14), Government rights | Whether government should have the right to use video surveillance in public places. | Government powers |
| S8 | [Q235](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=16), Political culture and political regimes | Assessment of rule by a powerful leader unconstrained by parliament or elections. | Political system |

- **Government powers** — 1 definitely yes, 2 probably yes, 3 probably no, 4 definitely no.
- **Political system** — 1 very good, 2 fairly good, 3 fairly bad, 4 very bad.

WVS uses −1 for “don’t know”, −2 for unanswered or refused, −3 for questions skipped by a filter and −5 for other missing or inapplicable responses.

See [NatCen’s terms](https://natcen.ac.uk/terms-use) and [WVS data conditions](https://www.worldvaluessurvey.org/web/wvs-timeseries).

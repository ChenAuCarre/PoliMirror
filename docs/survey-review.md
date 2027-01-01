# Candidate survey sources for PoliMirror

**Scope.** British Social Attitudes (BSA) and the World Values Survey (WVS) are the two sources for the initial catalogue review. Individual items still need verification before use in the chatbot. This review covers published questionnaires, reports and methods. No respondent data was imported. The project excludes synthetic training and evaluation datasets. See how [question adaptation and runtime generation](chatbot-architecture.md#where-questions-come-from) fit into the design.

## What can each source contribute?

| Source | Potential use | Limitation |
| --- | --- | --- |
| [NatCen, BSA 40 technical details, pp. 14–16](https://natcen.ac.uk/sites/default/files/2023-09/BSA%2040%20Technical%20Details.pdf#page=14) | Separate left–right and libertarian–authoritarian scales provide a possible comparison for each axis. BSA averages coded responses on a 1–5 scale. | Items include British traditions, punishment and workplace relations. The reported reliability applies to the original scales. Rewording items and selecting them adaptively changes the measurement. |
| [WVS Wave 7, economic values, p. 8](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=8) | Q106–Q108 distinguish income equality, ownership and responsibility for providing for people. | The 1–10 response scales have different endpoints. A higher number favors government ownership on Q107 and individual responsibility on Q108. Applying one direction across items would misread responses. |
| [WVS Wave 7, government powers, p. 14](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=14) | Q196–Q198 distinguish public surveillance, monitoring communications and collecting information without a person's knowledge. | These items do not specify the judicial approval and emergency exceptions discussed in the sample. |

## Survey follow-ups

A source catalogue should preserve the difference between a fixed sequence and a conditional branch. For example, [WVS Wave 7, Q154–Q155](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=12) asks for first and second priorities. The [BSA 42 questionnaire, p. 18](https://natcen.ac.uk/sites/default/files/2025-07/BSA%2042%20Full%20Questionnaire.pdf#page=18) uses earlier answers to decide whether to ask a later question. These examples illustrate survey structure and are outside the six-item pilot.

Neither pattern supplies the conversational intent of a free-text reply. PoliMirror defines those [intents and follow-up decisions](chatbot-architecture.md#what-the-chatbot-listens-for) separately.

## Question bank pilot

The [question bank review](question-bank-review.md) proposes six items for the pilot. It adds BSA 37 on tax shares and BSA 34 on public meetings. These match the sample more closely than the general redistribution and censorship items in BSA 40.

## Before using an item

1. Define the intended audience and languages. Compare the exact survey editions and relevant country wording using the [WVS documentation](https://www.worldvaluessurvey.org/WVSContents.jsp?CMSID=Documentation) and the BSA technical guide.
2. Check reuse, adaptation, attribution and redistribution terms separately for question wording and respondent data. These permissions have not been verified.
3. Have reviewers map each proposed question to an item, its response direction and the limits of the inference. Flag weak matches and missing topics. Leave unsupported concepts unscored.
4. Pilot proposed wording with consenting participants. Ask what they understood and whether the summary preserved their reasoning. Record disagreements, including cases where equally plausible readings imply different scores.
5. Decide separately whether to use each source for topic design or comparison. If a scale informs the dialogue, document the overlap before interpreting agreement with that scale. Neither source establishes a user's true compass coordinates.

Return to the [project architecture](architecture.md).

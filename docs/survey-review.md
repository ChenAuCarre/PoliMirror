# Candidate survey sources for PoliMirror

**Preliminary review.** British Social Attitudes (BSA) and the World Values Survey (WVS) are candidates. Neither has been selected. This review covers published questionnaires and methods only. No respondent data was imported. The proposal excludes synthetic training and evaluation datasets.

## What can each source contribute?

| Source | Potential use | Limitation |
| --- | --- | --- |
| [NatCen, BSA 40 technical details, pp. 14–16](https://natcen.ac.uk/sites/default/files/2023-09/BSA%2040%20Technical%20Details.pdf#page=14) | Separate left–right and libertarian–authoritarian scales provide a possible comparison for each axis. BSA averages coded responses on a 1–5 scale. | Items include British traditions, punishment and workplace relations. The reported reliability applies to the original scales. Rewording items and selecting them adaptively changes the measurement. |
| [WVS Wave 7, economic values, p. 8](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=8) | Q106–Q108 distinguish income equality, ownership and responsibility for providing for people. | The 1–10 response scales have different endpoints. A higher number favors government ownership on Q107 and individual responsibility on Q108. Applying one direction across items would misread responses. |
| [WVS Wave 7, government powers, p. 14](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=14) | Q196–Q198 distinguish public surveillance, monitoring communications and collecting information without a person's knowledge. | These items do not specify the judicial approval and emergency exceptions discussed in the sample. |

The questionnaires could guide topic selection without downloading individual responses. The cited items use fixed response options. They do not supply labeled conversational replies for training a stance classifier.

## Check against the sample conversation

| What the user says | Related item | What remains uncertain |
| --- | --- | --- |
| Higher earners should pay a larger income share to fund buses | BSA Redistrb | The user supports progressive funding here. Their general view of income redistribution is still open. |
| Private operators may bid while the city sets routes and schedules | WVS Q107 | Operating a service and owning it are different decisions. Ask about ownership before scoring that concept. |
| Police access should be targeted and reviewed | WVS Q198 | Keep the user's emergency exception. Their view on all forms of surveillance is unknown. |
| A group should be allowed to meet despite opposition | BSA Censor | Access to a public venue differs from moral censorship of media. Look for an item closer to freedom of assembly. |

## Before choosing a source

1. Define the intended audience and languages. Compare the exact survey editions and relevant country wording using the [WVS documentation](https://www.worldvaluessurvey.org/WVSContents.jsp?CMSID=Documentation) and the BSA technical guide.
2. Check reuse, adaptation, attribution and redistribution terms separately for question wording and respondent data. These permissions have not been verified.
3. Have reviewers map each proposed question to an item, its response direction and the limits of the inference. Flag weak matches and missing topics. Leave unsupported concepts unscored.
4. Pilot proposed wording with consenting participants. Ask what they understood and whether the summary preserved their reasoning. Record disagreements, including cases where equally plausible readings imply different scores.
5. Decide separately whether to use each source for topic design or comparison. If a scale informs the dialogue, document the overlap before interpreting agreement with that scale. Neither source establishes a user's true compass coordinates.

Return to the [architecture proposal](architecture.md).

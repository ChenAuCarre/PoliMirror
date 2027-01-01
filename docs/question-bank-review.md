# PoliMirror question bank

The [JSON bank](../data/question-bank.json) contains 16 open questions, each with a conditional follow-up. The six examples from the initial design retain their IDs. The other ten extend coverage beyond those examples. The [sample conversation](example-conversation.md) starts with an unscored invitation about fares, outside the bank.

## What the bank covers

Each axis has four topics. The two questions in each row explore different aspects of the same topic. This gives a future ranker a way to explore another context or change topics. The rows have no prescribed order or weight.

| Axis | Topic | Questions and source items | What an answer can leave open |
| --- | --- | --- | --- |
| Economic | Taxation | E1 tax shares (HiLowTax), E8 health funding (NHSstax) | Support for tax-funded care leaves the distribution of taxes open. |
| Economic | Markets | E2 ownership (Q107), E7 competition (Q109) | Publicly owned vehicles can serve competing operators. |
| Economic | Provision | E3 responsibility (Q108), E5 benefit spending (MoreWelf) | Accepting a public duty leaves the budget and financing open. |
| Economic | Distribution | E4 redistribution (Redistrb), E6 incentives (Q106) | Someone can value pay differences and still support transfers. |
| Social | Privacy | S1 undisclosed collection (Q198), S6 public cameras (Q196) | Visible monitoring and secret access raise different questions. |
| Social | Expression | S2 protest meetings (Protest1), S4 censorship (Censor) | Tolerance of dissent can coexist with restrictions on media. |
| Social | Authority | S3 unjust laws (WrongLaw), S7 school obedience (Obey) | A classroom rule need not extend to civic life. |
| Social | State power | S5 sentencing (StifSent), S8 executive checks (Q235) | Support for tougher sentences leaves electoral accountability open. |

Balance here describes the opportunities to ask questions. The adapted bank has no validated relationship to compass coordinates. A person might repeat one claim across several topics or express different views in different settings. Future evaluation should examine those cases and skipped topics before deciding when evidence is sufficient.

## Selection and verification

The selection favors political preferences and judgments that can be clarified in ordinary language. Each entry draws on the questionnaire stem, shared instructions and response choices. The source summaries and option labels in JSON are paraphrases. Follow the item links for exact wording and administration.

### British Social Attitudes

- The [2019 self-completion questionnaire](https://doc.ukdataservice.ac.uk/doc/8772/mrdoc/pdf/8772_bsa_2019_capi_documentation_combined.pdf#page=180) gives five relative tax shares and an inability-to-choose option. [BSA 37, Table 8](https://natcen.ac.uk/sites/default/files/2023-08/bsa37_social-inequality-in-england-and-scotland_0.pdf#page=17) reports the five shares. The adjacent question about current tax levels measures something different.
- The [2016 questionnaire](https://doc.ukdataservice.ac.uk/doc/8252/mrdoc/pdf/8252_bsa_2016_documentation.pdf#page=148) separates protest meetings from marches. [BSA 34, Table 1](https://natcen.ac.uk/sites/default/files/2023-08/bsa34_civil-liberties_final.pdf#page=10) combines the two supportive responses. The questionnaire gives all four positions and a separate inability-to-choose option.
- The [2022 questionnaire](https://doc.ukdataservice.ac.uk/doc/9283/mrdoc/pdf/9283_bsa_2022_documentation_questionnaire.pdf#page=84) and [BSA 40 technical details, pp. 14–16](https://natcen.ac.uk/sites/default/files/2023-09/BSA%2040%20Technical%20Details.pdf#page=14) describe the left–right, welfarism and libertarian–authoritarian batteries. The bank draws from all three and retains direct judgments on redistribution, benefit spending, obedience, punishment and censorship. Perceptions of fraud, job availability and employer behavior could reflect beliefs about local conditions. Capital punishment overlaps sentencing and raises a separate question about an irreversible penalty. The [health service principles](https://doc.ukdataservice.ac.uk/doc/9283/mrdoc/pdf/9283_bsa_2022_documentation_questionnaire.pdf#page=45) add a concrete funding decision.
- Item names follow the questionnaires and technical details. The [2022 variable list](https://doc.ukdataservice.ac.uk/doc/9283/mrdoc/pdf/9283_bsa_2022_variable_list.pdf) uses `Redistrib` for Redistrb, `Morewelf` for MoreWelf and `NHSTax` for the NHSstax row. Use the grid and row when cross-checking editions.
- The original attitude indices combine multiple items after aligning their directions. For example, raw WrongLaw code 1 indicates strong agreement with unconditional obedience, while the published index places the authoritarian end at 5. The bank preserves questionnaire codes only. Neither HiLowTax nor Protest1 belongs to those three published item lists.

### World Values Survey, Wave 7

- [Economic values, pp. 8–9](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=8) offers ten positions between opposing statements for Q106–Q110. Q107 runs from private to government ownership. Q108 runs from government to individual responsibility. Q110 concerns beliefs about the causes of success. Q111 adds an environmental trade-off that is hard to assign to one axis. Both are omitted.
- [Government powers, p. 14](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=14) uses four choices from definite approval to definite opposition. Q196 and Q198 contrast public surveillance and undisclosed collection. Q197 would add another monitoring context. [Political systems, pp. 16–17](https://www.worldvaluessurvey.org/docs/EVS_WVS_Joint_v1_0_0_bq_WVS7.pdf#page=16) provides a four-choice evaluation of unconstrained leadership in Q235. Q240 asks for a political label and Q241–Q249 ask what defines democracy, so neither supplies a direct substitute for policy preferences.

See [NatCen’s terms](https://natcen.ac.uk/terms-use) and [WVS data conditions](https://www.worldvaluessurvey.org/web/wvs-timeseries). The bank contains no respondent records or copied questionnaires.

## Reading an entry

- `id` stays stable across rephrasings. `axis`, `topic` and `concept` describe the local question.
- `source` identifies the survey, item, location, URL and original scope. Optional `routing` describes verified survey versions. Its absence makes no claim about eligibility.
- `source.scale` names an entry in `scales`. Read either the coded `options` or the inclusive integer `range` and endpoint `anchors`. Keep `nonresponse` separate from substantive answers, including a neutral midpoint.
- `adaptation` contains the local `prompt`, a `follow_up` with a plain-language trigger and prompt, and an `interpretation_limit`. A personalized question should preserve the distinction the follow-up probes. Skip that probe if the user already resolved it.

For example, the sample user would let private operators bid. E2 can ask about vehicle ownership next. An eventual extractor should preserve the user's words about bidding, leave ownership open and keep any later ownership claim scoped to transport. Q107 asks about business and industry in general.

Run `python3 -B -m unittest discover -s tests` from the repository root to check the bank offline.

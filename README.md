# PoliMirror

*Discover where you stand.*

PoliMirror explores political views through open-ended questions and follow-ups about the reasons behind your answers.

## The Political Compass

Two people might agree that taxes should fund public transport and disagree about whether police should be allowed to track passengers’ journeys. The [Political Compass](https://www.politicalcompass.org/analysis2) separates those questions into two dimensions.

<p align="center">
  <img src="./assets/political-compass.svg" width="540" alt="Political Compass with economic left and right on the horizontal axis, authoritarian at the top and libertarian at the bottom.">
</p>

- **Economic left to right** — How much should society rely on public ownership and redistribution, and how much on private enterprise and markets?
- **Libertarian to authoritarian** — How much freedom should individuals have to make their own choices, and when should authorities be able to restrict them?

## Sample conversation

> **You** — I’d let private companies bid for the routes. But the city should set the timetable. I used to finish work at eleven and the last bus left at ten forty.

> **Polymera** — Would you want the operator to own the vehicles too?

> **You** — I’d have the city own them. When a different company wins the contract on Friday, I still want a bus on Monday.

[Read the full sample conversation](docs/example-conversation.md) to see how the chatbot explains its estimate. The chatbot labels an estimate provisional when evidence is limited. If either axis has no evidence, the chatbot gives a partial profile without plotting a point.

## Documentation

- [How the chatbot works](docs/chatbot-architecture.md)
- [Architecture overview](docs/architecture.md)
- [Question bank and survey sources](docs/question-bank-review.md)
- [Measurement scales](docs/measurement-scales.md)
- [Scoring and evidence coverage](docs/scoring.md)
- [Question ranking and follow-ups](docs/question-ranker.md)
- [Inference service](docs/inference.md)
- [DeepSeek integration](docs/deepseek.md)
- [Frontend](docs/frontend.md)
- [HTTP API](docs/api.md)

## Tests

Run the Python unit tests for the question bank, measurement scales, scoring engine and ranker from the repository root.

```sh
python3 -B -m unittest discover -s tests
```

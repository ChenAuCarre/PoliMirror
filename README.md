# PoliMirror

*Discover where you stand.*

PoliMirror is a web chatbot in development. It asks open-ended political questions and uses follow-ups to understand the reasons behind your answers.

## The Political Compass

Two people might agree that taxes should fund public transport and disagree about whether police should be allowed to track passengers’ journeys. The [Political Compass](https://www.politicalcompass.org/analysis2) separates those questions into two dimensions.

<p align="center">
  <img src="./assets/political-compass.svg" width="540" alt="Political Compass with economic left and right on the horizontal axis, authoritarian at the top and libertarian at the bottom.">
</p>

- **Economic left to right** — How much should society rely on public ownership and redistribution, and how much on private enterprise and markets?
- **Libertarian to authoritarian** — How much freedom should individuals have to make their own choices, and when should authorities be able to restrict them?

## Sample conversation

> **You** — I’d make rides free for people who can’t afford them and put the rest toward night buses.
>
> **Polymera** — Why night buses in particular?
>
> **You** — I used to finish work at eleven. The last bus left at ten forty. A free ticket wouldn’t have saved me a penny on the taxi home.

[Read the full sample conversation](docs/example-conversation.md) to see how a clarification and a revised answer shape the explanation. The sample shows an illustrative result. If either axis lacks enough evidence, PoliMirror will explain what remains unclear and leave the compass unmarked.

## Documentation

- [Chatbot architecture](docs/chatbot-architecture.md) explains how the chatbot interprets replies, chooses follow-ups and builds a profile.
- [Project architecture](docs/architecture.md) covers the planned application, technology stack and HTTP interface.
- [Survey review](docs/survey-review.md) and [question bank review](docs/question-bank-review.md) describe the first implementation step, cataloguing six candidate survey items before adapting them for conversation.

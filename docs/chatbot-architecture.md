# How the PoliMirror chatbot works

Polymera welcomes the user and opens with a randomly selected question from the [question bank](question-bank-review.md). The [ranker](question-ranker.md) favors the axis with less topic coverage and switches axes on ties.

## Conversation flow

```mermaid
flowchart TD
    Welcome([Welcome the user]) --> Select[Select a question from the bank]
    Select --> Ask[Ask the question]
    Ask --> Reply[/User replies/]
    Reply --> Intent{User intent?}
    Intent -->|answer| Clear{Can the answer be measured?}
    Intent -->|help| Help[Offer help and resume]
    Intent -->|skip| Select
    Intent -->|finish| Profile([Explain the profile])
    Clear -->|Yes| Update[Record or revise the position]
    Clear -->|Needs clarification| Follow[Ask a follow-up]
    Clear -->|Unresolved| Select
    Follow --> Reply
    Help --> Reply
    Update -->|Enough evidence or finish requested| Profile
    Update -->|Need more evidence| Select
    Select -->|No useful questions left| Profile
```

## What the chatbot listens for

Polymera recognizes four intents. For an answer, it also checks whether the user’s position is clear.

| Intent | Example | What Polymera does |
| --- | --- | --- |
| `answer` | “Actually, the city should own the buses.” | Record or revise a clear position. Ask a follow-up if it can resolve an ambiguity. |
| `help` | “What does that mean?”, “Why ask?” or “I’m not sure.” | Explain the question or its purpose. If the user is unsure, offer clarification or a skip. |
| `skip` | “Let’s move on.” | Select another question without recording a position on this one. |
| `finish` | “Let’s stop here.” | Stop asking questions and explain the profile. |

A reply can express several intents. If the user corrects an answer and asks to finish, Polymera applies the correction before showing the profile.

## How the chatbot chooses a follow-up

Polymera asks up to three follow-ups per question. Each one addresses a distinct detail that could change the measurement. After the first follow-up, Polymera continues only if the reply adds relevant information.

```mermaid
flowchart TD
    Need{Can another question resolve a new detail within the limit?}
    Need -->|No| Move[Leave the position open and move on]
    Need -->|Yes| Match{Does the stored trigger match?}
    Match -->|Yes| Stored[Ranker selects the stored prompt from the question bank]
    Match -->|No| Personal[DeepSeek writes a question about the missing detail]
    Stored --> Ask[Polymera asks the follow-up]
    Personal --> Ask
```

A reply can trigger a follow-up from another topic. In the [sample conversation](example-conversation.md), a comment about funding benefits leads to E1’s follow-up on tax rates.

If the user remains unsure, Polymera offers help or a skip. When moving on, it favors topics that have received less attention and avoids skipped or answered questions.

## How the chatbot measures an answer

Polymera considers the initial answer and its follow-ups together. It uses the user’s words to choose one [position](question-bank-review.md#measuring-an-answer) and keeps any conditions or exceptions. A correction replaces the earlier position.

If no single position fits, Polymera keeps the user’s words and leaves the position open.

## How the chatbot explains the result

Polymera gives each measured question equal weight on its axis. It stops automatically when all four topics on each axis have at least one measured answer. The [scoring rules](scoring.md) explain how the answers shape the coordinates.

| Evidence at the end | What the user sees |
| --- | --- |
| Sufficient on both axes | An estimated position and the answers that shaped each coordinate. |
| Some on both axes, but limited on either | A marker labeled **provisional** and an explanation of which conclusions could change with more answers. |
| None on one or both axes | A **partial profile** and an unmarked compass. Explain what the answers support and which views remain unknown. |

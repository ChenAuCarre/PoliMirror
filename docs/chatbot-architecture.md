# How the PoliMirror chatbot works

Polymera welcomes the user and asks an opening question. The [question ranker](question-ranker.md) selects each subsequent question or follow-up.

## Conversation flow

```mermaid
flowchart TD
    Welcome([Welcome the user]) --> Select[Select a question from the bank]
    Select --> Ask[Ask the question]
    Ask --> Reply[/User replies/]
    Reply --> Interpret[Identify intents and infer measurements]
    Interpret --> Update[Apply any measurements and withdrawals]
    Update --> Stop{Finish requested or enough evidence?}
    Stop -->|finish or sufficient evidence| Profile([Explain the profile])
    Stop -->|No| Intent{How should Polymera respond?}
    Intent -->|help| Help[Offer help and resume]
    Intent -->|skip| Select
    Intent -->|answer| Clarify{Eligible follow-up?}
    Clarify -->|Yes| Follow[Ask the follow-up]
    Clarify -->|No| Select
    Follow --> Reply
    Help --> Reply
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

## How the chatbot measures an answer

Polymera considers the initial reply and its follow-ups together. For each question, it records a [position](measurement-scales.md) only when the user’s words support one, keeping any conditions or exceptions. A correction replaces the earlier position.

One reply can settle one question and leave another open. In the [sample conversation](example-conversation.md), Polymera records support for higher benefits before asking what “pay more” means for tax rates.

## How the chatbot explains the result

Polymera gives each measured question equal weight on its axis. It stops automatically when all four topics on each axis have at least one measured answer. The [scoring rules](scoring.md) explain how the answers shape the coordinates.

| Evidence at the end | What the user sees |
| --- | --- |
| Sufficient on both axes | An estimated position and the answers that shaped each coordinate. |
| Some on both axes, but limited on either | A marker labeled **provisional** and an explanation of which conclusions could change with more answers. |
| None on one or both axes | A **partial profile** and an unmarked compass. Explain what the answers support and which views remain unknown. |

# How the PoliMirror chatbot works

PoliMirror starts with a welcome message, then asks an opening question. Each reply helps the chatbot decide whether to clarify, ask another question or explain the result. See the [project architecture](architecture.md) for the technical setup.

## Conversation flow

```mermaid
flowchart TD
    Reply["User reply"] --> AI["DeepSeek Flash interprets the reply"]
    AI --> DM["Dialogue manager"]
    DM -->|Clarification or uncertainty| Help["Offer help and resume"]
    DM -->|Answer or correction| Score["Scoring engine updates the assessment"]
    DM -->|Skip| Rank["Question ranker"]
    Score -->|More evidence needed| Rank
    Bank[("Question bank")] --> Rank
    Rank -->|Question selected| Ask["Ask a stored or personalized question"]
    DM -->|Finish| Result["Explain the result or remaining gaps"]
    Score -->|Enough evidence| Result
    Rank -->|No useful question left| Result
```

## What the chatbot listens for

An **intent** describes what the user wants to do. A **stance** describes their position on a specific policy. A **reason** explains why they hold it. Someone asking whether taxes would rise has expressed an intent to clarify, with no position on taxation.

| Intent | Expected behavior |
| --- | --- |
| `answer` | Extract each explicit claim with its scope and supporting words. |
| `clarify` | Explain a term or assumption and resume the pending question. |
| `explain_question` | Explain why the topic matters without implying a preferred answer. |
| `uncertain` | Preserve uncertainty and offer clarification or a skip. |
| `revise` | Update the referenced claim. Ask which claim if the reference is ambiguous. |
| `skip` | Move on without adding evidence for the skipped question. |
| `finish` | End questioning and explain any gaps. |

A reply can have several intents. If the user corrects an answer and asks to finish, the manager applies the correction before showing the result.

## How the chatbot chooses a follow-up

In the [sample conversation](example-conversation.md), the user gives two priorities.

> I’d make rides free for people who can’t afford them and put the rest toward night buses.

DeepSeek identifies two preferences. The dialogue manager checks them against the user's words. Neither tells us who should pay, so the scoring engine leaves taxation open.

The question ranker first tries to clarify a preference. Here it selects “Why night buses in particular?” The user explains that the last bus left before their shift ended. Now the chatbot can ask about funding without confusing a concern about access with a view on taxes.

Once the reasoning is clear, the ranker favors topics that have received less attention. It avoids skipped and answered questions. It can select a stored prompt from the [question bank](question-bank-review.md) or ask DeepSeek to phrase a follow-up for a specific purpose. This requires no model training.

## How the chatbot explains the result

The scoring engine counts each distinct position once and preserves exceptions. In the example, the user allows urgent access to travel records with later judicial review. Their objection to bulk access still stands.

The dialogue manager explains which answers influenced each axis. If either axis lacks support, it explains what remains unclear and leaves the compass unmarked. The scoring rules and minimum evidence for each axis are still open.

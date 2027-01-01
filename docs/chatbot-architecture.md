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
    DM -->|User asks to finish| Result["Generate political profile"]
    Score -->|Enough evidence| Result
    Rank -->|No useful question left| Result
    Result --> Both{"Evidence on both axes?"}
    Both -->|Yes| Enough{"Sufficient on both?"}
    Enough -->|Yes| Plot["Plot estimated position"]
    Enough -->|No| Provisional["Plot provisional position"]
    Both -->|No| Partial["Show a partial profile without a marker"]
    Plot --> Explain["Explain reasoning and uncertainty"]
    Provisional --> Explain
    Partial --> Explain
```

If DeepSeek fails to interpret a reply or phrase a follow-up, the chatbot pauses and shows an error such as “I couldn’t process your message. Please select **Retry** to try again.” The user can [retry the failed step](architecture.md#deepseek-integration) without retyping their reply.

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
| `finish` | Stop asking questions and generate the profile. |

A reply can have several intents. If the user corrects an answer and asks to finish, the manager applies the correction before showing the result.

## How the chatbot chooses a follow-up

In the [sample conversation](example-conversation.md), the user gives two priorities.

> I’d make rides free for people who can’t afford them and put the rest toward night buses.

DeepSeek identifies two preferences. The dialogue manager checks them against the user's words. Neither tells us who should pay, so the scoring engine leaves taxation open.

The question ranker first tries to clarify a preference. Here DeepSeek phrases the follow-up as “Why night buses in particular?” The user explains that the last bus left before their shift ended. Now the chatbot can ask about funding without confusing a concern about access with a view on taxes.

Once the reasoning is clear, the ranker favors topics that have received less attention. It avoids skipped and answered questions. It can select a stored prompt from the [question bank](question-bank-review.md) or ask DeepSeek to phrase a follow-up for a specific purpose. Each stored follow-up describes when it applies and which distinction to preserve. The bank groups questions by axis and topic so the ranker can explore a different context. This requires no model training.

## How the chatbot explains the result

The scoring engine counts each distinct position once and preserves exceptions. In the example, the user allows urgent access to travel records with later judicial review. Their objection to bulk access still stands.

Every conversation ends with a profile. The evidence on each axis determines what appears on the compass.

| Evidence at the end | What the user sees |
| --- | --- |
| Sufficient on both axes | An estimated position and the answers that shaped each coordinate. |
| Some on both axes, but limited on either | A marker labeled **provisional** and an explanation of which conclusions could change with more answers. |
| None on one or both axes | A **partial profile** and an unmarked compass. Explain what the answers support and which views remain unknown. |

For example, if the user only discusses taxation, the chatbot can explain their economic views. It leaves the social axis unknown. A score of zero would imply a centrist view.

The rule for distinguishing limited from sufficient evidence still needs to be defined.

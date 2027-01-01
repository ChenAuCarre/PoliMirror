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

In the [sample conversation](example-conversation.md), the user answers a question about ownership by describing who should run the buses.

> I’d let private companies bid for the routes. But the city should set the timetable. I used to finish work at eleven and the last bus left at ten forty.

The reply leaves vehicle ownership open, so the ranker selects E2’s stored follow-up, “Would you want the operator to own the vehicles too?” The answer explains why the user wants city ownership even when a private firm runs the service.

A personalized follow-up can explore a reason in the user’s own context. Asking how they got home reveals how much of their shift premium went toward taxi fares. Polymera uses that context to ask about help with living costs.

Later, the user volunteers that higher earners should pay more. The ranker can go straight to E1’s follow-up about amounts and percentages, even though Polymera was asking about benefit spending.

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

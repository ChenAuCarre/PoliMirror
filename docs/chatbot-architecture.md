# How the PoliMirror chatbot works

Two people can oppose free bus fares for different reasons. One wants passengers to pay for each trip. The other wants more night buses. PoliMirror should ask the first person about affordability and the second about service gaps. A “no” alone tells us too little to place either person on the compass.

This page describes the planned conversation logic. The [project architecture](architecture.md) covers the browser, backend and deployment.

## From a reply to the next message

A session starts with two separate messages, a fixed welcome followed by an opening question from the bank. For each reply, the dialogue manager uses DeepSeek Flash to interpret the message, then decides what to do next.

```mermaid
flowchart TD
    User["User reply"] --> Read["DeepSeek Flash interprets the reply"]
    Read --> Manager["Dialogue manager checks intents and claims"]
    Manager -->|Clarification or uncertainty| Explain["Offer help and resume"]
    Manager -->|Answer or correction| Update["Update evidence"]
    Update --> Score["Scoring engine assesses both axes"]
    Score --> Decide{"Continue?"}
    Manager -->|Skip| Decide
    Manager -->|Finish| Result["Explain the result or remaining gaps"]
    Decide -->|Yes| Rank["Question ranker"]
    Decide -->|No| Result
    Bank[("Question bank")] --> Rank
    Rank -->|No useful question| Result
    Rank -->|Stored question| Message["Next message"]
    Rank -->|Follow-up objective| Phrase["DeepSeek Flash phrases a question"]
    Phrase --> Message
    Explain --> Message
```

A skip removes the question from consideration and leaves existing evidence unchanged. A request to finish uses the latest assessment. A single reply can take more than one. If someone corrects a previous answer and asks to finish, the manager applies the correction and recomputes the assessment before showing the result.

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

A user can ask for clarification and express a position in the same reply. Only the explicit position contributes evidence. Preserve any conditions the user gives. Uncertainty, refusal and an explicitly neutral position are different responses.

## A worked example

In the [sample conversation](example-conversation.md), the user gives two priorities.

> I’d make rides free for people who can’t afford them and put the rest toward night buses.

1. **DeepSeek Flash** identifies two preferences, targeted fare support and more night service. The user has yet to explain why night service matters or who should pay.
2. **The dialogue manager** checks each claim against the user's words and stores its supporting passage and turn. The scoring engine leaves the tax question open.
3. **The question ranker** favors a follow-up about the reason for night service. The user just volunteered that detail, and understanding it could change the interpretation of their answer.
4. **The chatbot** asks “Why night buses in particular?” The user explains that the last bus left before their shift ended. The manager can now record a concern about access and ask about funding separately.

## Where questions come from

| Stage | What happens |
| --- | --- |
| Source review | Reviewers identify concepts, response scales and any fixed routing in the [candidate surveys](survey-review.md). |
| Conversational adaptation | Before deployment, reviewers turn a concept into a neutral prompt and define when to probe further. The [question bank review](question-bank-review.md) pairs each candidate with a follow-up and limits on interpretation. |
| Runtime generation | The ranker selects a stored question or a follow-up objective. For an objective, a second DeepSeek request uses the relevant reply to phrase one neutral question. If generation fails, use the stored fallback. |

Adaptation and runtime generation produce questions for the conversation. Neither requires generating a dataset of user answers. The first release uses inference without model training or fine-tuning.

## When the conversation ends

The manager checks whether both axes have enough independent evidence. If more is needed, the ranker prioritizes unresolved ambiguities, then underexplored concepts. It excludes skipped and resolved questions. The conversation ends when coverage is sufficient, no useful question remains or the user requests a result.

The scoring engine uses only active evidence. For example, allowing urgent police access with later judicial review qualifies the earlier approval rule. The user's separate objection to bulk access still stands. Repeating the same claim adds no weight.

The dialogue manager builds the explanation from the assessment and the supporting user passages. It links each axis to the user’s reasons and conditions. When either axis lacks support, PoliMirror explains the gaps and omits the compass marker. The scoring rules and minimum coverage still require validation.

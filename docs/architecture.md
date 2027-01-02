# Architecture overview

The Vue 3 frontend displays the conversation and the political compass. It exchanges messages with the Python backend through the FastAPI HTTP interface. The dialogue manager coordinates each turn and delegates language tasks to the inference service, which calls DeepSeek Flash.

```mermaid
flowchart TB
    subgraph FastAPI
        Dialogue["Dialogue manager"] <--> Rank["Question ranker"]
        Bank[("Question bank")] --> Rank
        Dialogue <--> Score["Scoring engine"]
        Dialogue <--> Inference
    end
    Browser <--> Dialogue
    Inference <--> Model["DeepSeek Flash"]
```

## Conversation flow

The dialogue manager starts each session with a welcome message and a question that the ranker selects at random from the question bank.

| Stage | Data flow |
| --- | --- |
| Interpretation | The inference service reads the reply in context, identifies the user’s intents and matches expressed views to question-specific scales. It returns any supported measurements and flags details that need clarification. |
| Assessment | The dialogue manager sends the scoring engine each question ID and its inferred position or withdrawal. The engine updates the coordinates and topic coverage. The dialogue manager retains the user’s words and conditions to explain the result. |
| Question selection | When another question is needed, the ranker uses topic coverage, question history and clarification status to select a new question or a follow-up. The bank supplies stored prompts. The inference service writes personalized follow-ups. |

The conversation ends when coverage is sufficient, the user asks to finish or the ranker runs out of useful questions. The frontend displays the result and plots a point when both axes have a coordinate.

## Session state

Each session has its own conversation history, pending turn, ranker and scoring engine. The backend keeps this state in memory until the session ends, expires or the server restarts. The inference service is stateless.

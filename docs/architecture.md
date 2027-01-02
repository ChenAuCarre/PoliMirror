# PoliMirror project architecture

The dialogue manager coordinates question selection, reply interpretation and assessment. The [conversation flow](chatbot-architecture.md#conversation-flow) shows how these steps fit together.

## High-level architecture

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

The demo runs as one Python application. It matches the [question bank](../data/question-bank.json) to the [measurement scales](../data/measurement-scales.json) by question ID and keeps each conversation in memory until it ends, expires or the server restarts.

The dialogue manager keeps one [scoring engine](scoring.md) and [question ranker](question-ranker.md) per session. It applies the turn’s measurements before checking coverage and selecting the [profile outcome](chatbot-architecture.md#how-the-chatbot-explains-the-result).

## Technology stack

| Area | Tools | Purpose |
| --- | --- | --- |
| Browser | React, TypeScript, Vite, Tailwind CSS | Display the chat and mark the [compass SVG](../assets/political-compass.svg) |
| Backend | FastAPI, Pydantic | Handle messages and validate model responses |
| Inference | DeepSeek Flash | Interpret replies and phrase follow-ups |
| Testing | Python unittest | Check the bank, scales, scoring engine and ranker |
| Demo | Docker, Uvicorn | Serve the built frontend and backend together |

## HTTP interface

The browser sends JSON and uses a session cookie to keep track of the conversation.

| Request | What happens |
| --- | --- |
| `POST /api/sessions` | Shuffle the bank once and select the first question. Return the welcome and the question as separate messages. |
| `POST /api/turns` | Accept a reply and return the next message, the final profile or an error if inference fails. |
| `DELETE /api/sessions/current` | Clear the conversation. |

## DeepSeek integration

The inference module uses [`deepseek-flash`](https://api-docs.deepseek.com/quick_start/pricing/) with [thinking disabled](https://api-docs.deepseek.com/guides/thinking_mode) and [JSON output](https://api-docs.deepseek.com/guides/json_mode). The first request interprets the reply using the relevant exchange, prompt, interpretation limit and scale descriptions.

The interpretation includes the [clarification status](question-ranker.md#clarifying-an-answer), missing detail, progress and stored trigger match. The ranker selects a stored follow-up, requests personalized phrasing or moves on. Only personalized phrasing requires a second model request. See the [follow-up flowchart](chatbot-architecture.md#how-the-chatbot-chooses-a-follow-up).

### Measurement format

A follow-up or correction updates the existing [measurement](chatbot-architecture.md#how-the-chatbot-measures-an-answer) for that question.

| Field | Validation |
| --- | --- |
| `question_id` | Matches the question being measured. |
| `position` | An integer on that question’s scale, or `null` if no single position fits. |
| `evidence` | The user’s supporting words, or `null` if they expressed no stance. |
| `conditions` | Optional text describing any limits or exceptions the user stated. |

### Error handling and retry

If interpretation or follow-up phrasing fails, preserve the pending turn and show “I couldn’t process your message. Please select **Retry** to try again.”

Wait for the user to select **Retry**, then repeat only the failed request. The user’s reply stays available. If interpretation succeeded, reuse it without scoring the reply again.

### Data handling

Keep `DEEPSEEK_API_KEY` on the server. Before collecting real replies, review DeepSeek’s retention terms and tell users what is sent. Send only relevant context and keep replies and profiles out of logs.

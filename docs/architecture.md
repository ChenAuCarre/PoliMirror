# PoliMirror project architecture

This design describes the planned first release. See the [chatbot architecture](chatbot-architecture.md) for how a reply becomes a follow-up question or a political profile.

## High-level architecture

```mermaid
flowchart TB
    subgraph FastAPI
        Dialogue["Dialogue manager"] <--> Rank["Question ranker"]
        Dialogue <--> Score["Scoring engine"]
        Dialogue <--> Inference
    end
    Browser <--> Dialogue
    Inference <--> Model["DeepSeek Flash"]
```

The demo runs as one Python application. It reads the [question bank](question-bank-review.md) from JSON and keeps each conversation in memory until it ends, expires or the server restarts.

## Technology stack

| Area | Tools | Purpose |
| --- | --- | --- |
| Browser | React, TypeScript, Vite, Tailwind CSS | Display the chat and mark the [compass SVG](../assets/political-compass.svg) |
| Backend | FastAPI, Pydantic | Handle messages and validate model responses |
| Inference | DeepSeek Flash | Interpret replies and phrase follow-ups |
| Testing | pytest | Check dialogue and scoring with fixed model responses |
| Demo | Docker, Uvicorn | Serve the built frontend and backend together |

## HTTP interface

The browser sends JSON and uses a session cookie to keep track of the conversation.

| Request | What happens |
| --- | --- |
| `POST /api/sessions` | Start a session and return the welcome and opening question as separate messages. |
| `POST /api/turns` | Accept a reply and return the next message or final profile. |
| `DELETE /api/sessions/current` | Clear the conversation. |

## DeepSeek integration

The inference module uses [`deepseek-flash`](https://api-docs.deepseek.com/quick_start/pricing/) with [thinking disabled](https://api-docs.deepseek.com/guides/thinking_mode) and [JSON output](https://api-docs.deepseek.com/guides/json_mode). One request interprets the reply. A second request is needed only for a personalized follow-up. If interpretation fails, keep the current question and offer a retry. If phrasing fails, use the stored follow-up.

Keep `DEEPSEEK_API_KEY` on the server. Before collecting real replies, review DeepSeek’s retention terms and tell users what is sent. Send only relevant context and keep replies and profiles out of logs.

## Demo checks

- Replay the [sample conversation](example-conversation.md). Check that asking about taxes adds no stance and a correction updates the earlier answer.
- Verify that repeated answers add no weight. Test all three [profile outcomes](chatbot-architecture.md#how-the-chatbot-explains-the-result) when the user finishes early or the ranker runs out of questions.
- Check the marker in all four quadrants. For coordinates from −1 to +1, use `cx = 370 × economic` and `cy = −370 × social` inside the SVG’s centered group.

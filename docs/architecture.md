# PoliMirror project architecture

This design describes the planned first release. See the [chatbot architecture](chatbot-architecture.md) for how a reply becomes a follow-up question or a political profile.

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
| `POST /api/sessions` | Have the ranker select an opening question from the bank. Return the welcome and the question as separate messages. |
| `POST /api/turns` | Accept a reply and return the next message, the final profile or an error if inference fails. |
| `DELETE /api/sessions/current` | Clear the conversation. |

## DeepSeek integration

The inference module uses [`deepseek-flash`](https://api-docs.deepseek.com/quick_start/pricing/) with [thinking disabled](https://api-docs.deepseek.com/guides/thinking_mode) and [JSON output](https://api-docs.deepseek.com/guides/json_mode). The first request interprets the reply using the relevant exchange, prompt, interpretation limit and scale descriptions.

When an answer needs clarification, the ranker checks the stored follow-up’s trigger. If it matches, the dialogue manager uses the stored prompt. Otherwise, it makes a second request for a neutral question about the unresolved point. See the [follow-up flowchart](chatbot-architecture.md#how-the-chatbot-chooses-a-follow-up).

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

## Demo checks

- Replay the [sample conversation](example-conversation.md). Check that asking about taxes adds no stance, a correction updates the earlier answer and the final answer counts before the chatbot honors the request to finish.
- Verify that repeated answers add no weight.
- Check that a matching trigger uses the stored follow-up, an unmatched ambiguity prompts a second model request, and a clear answer needs neither.
- Simulate interpretation and phrasing failures separately. Verify that the error appears and no substitute question or automatic retry follows. Select **Retry** and check that only the failed step runs again and the reply counts once.
- Check the marker in all four quadrants. For coordinates from −1 to +1, use `cx = 370 × economic` and `cy = −370 × social` inside the SVG’s centered group.

Test all three [profile outcomes](chatbot-architecture.md#how-the-chatbot-explains-the-result). Verify that sufficient evidence ends the conversation immediately. For limited or missing evidence, test both a user request to finish and exhaustion of useful questions.

The threshold for sufficient evidence remains open.

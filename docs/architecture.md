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

The demo runs as one Python application. It matches the [question bank](question-bank-review.md) to the [measurement scales](measurement-scales.md) by question ID and keeps each conversation in memory until it ends, expires or the server restarts.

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

The [inference service](inference.md) sends all 16 question descriptions with each reply so it can recognize answers across topics. [DeepSeek Flash](https://api-docs.deepseek.com/quick_start/pricing/) supports JSON output and costs less per input and output token than Pro. Disabling thinking avoids generating a separate reasoning trace for each turn.

| [Chat completions](https://api-docs.deepseek.com/api/create-chat-completion) setting | Value |
| --- | --- |
| Request | `POST https://api.deepseek.com/chat/completions` |
| Authorization | Bearer token from `DEEPSEEK_API_KEY` |
| Model | `deepseek-flash` |
| [`thinking`](https://api-docs.deepseek.com/guides/thinking_mode) | `{"type":"disabled"}` |
| [`response_format`](https://api-docs.deepseek.com/guides/json_mode) | `{"type":"json_object"}` |
| `stream` | `false` |

Send one request per reply. Only a personalized follow-up requires a second request. Each operation has a system prompt that specifies JSON and shows the expected object. Pass the exchange separately as user data. For a personalized follow-up, extract the `question` string from the response.

Use a shared asynchronous HTTP client with a timeout. Accept only complete responses with `finish_reason` set to `stop` and nonblank content. Validate the JSON with Pydantic against the [operation’s contract](inference.md#validation).

### Error handling and retry

If interpretation or follow-up phrasing fails, preserve the pending turn and show “I couldn’t process your message. Please select **Retry** to try again.”

Wait for the user to select **Retry**, then repeat only the failed request. The user’s reply stays available. If interpretation succeeded, reuse it without scoring the reply again.

### Data handling

Keep `DEEPSEEK_API_KEY` on the server. Before collecting real replies, review DeepSeek’s retention terms and tell users what is sent. Send only relevant context and keep replies and profiles out of logs.

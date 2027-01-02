# PoliMirror architecture

PoliMirror has a Vue 3 frontend and a Python backend. The browser displays the conversation and plots the result on the [political compass](../assets/political-compass.svg). The backend manages each session, calls [DeepSeek Flash](deepseek.md) to interpret replies and phrase personalized follow-ups, and calculates the user’s position.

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

## How the components work together

1. **Open a conversation.** The browser starts a session through the [HTTP API](api.md). The dialogue manager creates a [question ranker](question-ranker.md) and a [scoring engine](scoring.md) for that session. The ranker shuffles the IDs in the [question bank](question-bank-review.md) and selects the opening question. The browser displays the welcome message and the question.
2. **Interpret the reply.** The dialogue manager sends the reply and relevant conversation history to the [inference service](inference.md). Each question ID links a bank entry to its [measurement scale](measurement-scales.md). The service returns the user’s intents, measurements and clarification status.
3. **Update the assessment.** The dialogue manager applies new answers, corrections and withdrawals to the scoring engine. The engine returns the coordinates, uncovered topics and any [profile outcome](chatbot-architecture.md#how-the-chatbot-explains-the-result).
4. **Respond.** If the assessment is complete or the user asks to finish, the dialogue manager returns the profile. For help, it resumes the pending question. A skip goes straight to the next question. For answers, the ranker uses topic coverage and clarification status to select a follow-up or a new question. The inference service supplies wording only for personalized follow-ups. If the ranker runs out of questions, the scoring engine produces a profile from the available evidence.

The [conversation flow](chatbot-architecture.md#conversation-flow) shows how answers, help requests, skips and finish requests affect the next turn.

Vue components use the Composition API with `<script setup lang="ts">` for local state such as the draft reply and loading indicator. The browser uses the Fetch API to exchange messages with FastAPI.

## Sessions and deployment

FastAPI serves the [built frontend](https://fastapi.tiangolo.com/tutorial/static-files/) and the API from the same origin. A session cookie identifies the conversation. The backend keeps its history, pending turn, ranker and scoring engine in memory until the session ends, expires or the server restarts.

A single Uvicorn worker runs the application in one Docker container. [Worker processes have separate memory](https://fastapi.tiangolo.com/deployment/concepts/), so every turn in a session needs to reach the same process.

## Technology stack

| Area | Technologies | Role |
| --- | --- | --- |
| Frontend | [Vue 3 and TypeScript](https://vuejs.org/guide/typescript/overview.html), [Tailwind CSS](https://tailwindcss.com/docs/installation/using-vite), [Vite](https://vite.dev/guide/) | Build and style the chat and SVG compass |
| Backend | Python, FastAPI, [Pydantic](https://docs.pydantic.dev/latest/concepts/models/) | Run the conversation, expose HTTP endpoints and validate data |
| Inference | [HTTPX](https://www.python-httpx.org/async/), [DeepSeek Flash](deepseek.md) | Send asynchronous requests for interpretation and personalized follow-ups |
| Deployment | [Uvicorn](https://fastapi.tiangolo.com/deployment/server-workers/), [Docker](https://fastapi.tiangolo.com/deployment/docker/) | Run the application server and package it with the frontend |
| Tests | Python `unittest` | Check the question bank, measurement scales, scoring engine and ranker |

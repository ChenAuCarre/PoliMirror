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

For each [measurement](chatbot-architecture.md#how-the-chatbot-measures-an-answer), validate the returned question ID and check that any non-null position belongs to that question’s scale.

The inference module uses [`deepseek-flash`](https://api-docs.deepseek.com/quick_start/pricing/) with [thinking disabled](https://api-docs.deepseek.com/guides/thinking_mode) and [JSON output](https://api-docs.deepseek.com/guides/json_mode). One request interprets the reply. A second request is needed only for a personalized follow-up.

If either request fails, return an error and preserve the pending turn. The browser displays the error and waits for the user to select **Retry**. Retry only the failed step. If interpretation succeeded, reuse it without scoring the reply again.

Keep `DEEPSEEK_API_KEY` on the server. Before collecting real replies, review DeepSeek’s retention terms and tell users what is sent. Send only relevant context and keep replies and profiles out of logs.

## Demo checks

- Replay the [sample conversation](example-conversation.md). Check that asking about taxes adds no stance, a correction updates the earlier answer and the final answer counts before the chatbot honors the request to finish.
- Verify that repeated answers add no weight.
- Try E2 with three replies. Naming only a route operator should trigger the stored question about ownership. Saying “It depends on city size” should trigger a personalized question about city size. A clear answer covering ownership and reasons should move the conversation on.
- Simulate interpretation and phrasing failures separately. Verify that the error appears and no substitute question or automatic retry follows. Select **Retry** and check that only the failed step runs again and the reply counts once.
- Check the marker in all four quadrants. For coordinates from −1 to +1, use `cx = 370 × economic` and `cy = −370 × social` inside the SVG’s centered group.

Test each [profile outcome](chatbot-architecture.md#how-the-chatbot-explains-the-result) with the corresponding evidence and stopping condition.

| Evidence | How the conversation ends | Expected result |
| --- | --- | --- |
| Sufficient on both axes | The scoring engine reports enough evidence. | Plot an estimated position without asking another question. |
| Some on both axes, limited on at least one | The user asks to finish, as in the sample, or no useful questions remain. | Plot a provisional position and explain what remains uncertain. |
| None on one or both axes | The user asks to finish or no useful questions remain. | Show a partial profile and leave the compass unmarked. |

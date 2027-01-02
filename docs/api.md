# HTTP API

The browser exchanges JSON with FastAPI. A cookie identifies the [session](architecture.md#sessions-and-deployment) on subsequent requests.

| Request | What happens |
| --- | --- |
| `POST /api/sessions` | Start a conversation and return the welcome and the question as separate messages. |
| `POST /api/turns` | Accept a reply and return the next message, the final profile or an error if inference fails. |
| `DELETE /api/sessions/current` | Clear the conversation. |

## Error handling and retry

If interpretation or follow-up phrasing fails, the dialogue manager keeps the pending turn. The browser shows “I couldn’t process your message. Please select **Retry** to try again.”

When the user selects **Retry**, the dialogue manager repeats only the failed request. The user’s reply stays available. If interpretation succeeded, the dialogue manager reuses the result without scoring the reply again.

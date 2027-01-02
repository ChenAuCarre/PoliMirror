# DeepSeek integration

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

Use a shared [HTTPX AsyncClient](https://www.python-httpx.org/async/) with a timeout. Accept only complete responses with `finish_reason` set to `stop` and nonblank content. Validate the JSON with Pydantic against the [operation’s contract](inference.md#validation).

## Data handling

Keep `DEEPSEEK_API_KEY` on the server. Before collecting real replies, review DeepSeek’s retention terms and tell users what is sent. Exclude session identifiers and compass coordinates and keep replies and profiles out of logs.

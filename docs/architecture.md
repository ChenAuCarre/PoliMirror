# PoliMirror architecture

This design describes the planned first release. See the [sample conversation](example-conversation.md) for the user experience.

## High-level architecture

The browser talks to a single FastAPI application. DeepSeek Flash interprets replies through a dedicated inference module. Python code manages the dialogue, chooses questions and calculates the political profile.

```mermaid
flowchart TB
    UI["Browser · Chat and compass"]
    subgraph Backend["PoliMirror · FastAPI application"]
        HTTP["Session and turn endpoints"]
        DM["Dialogue manager"]
        State[("Session memory")]
        Rank["Question ranker"]
        Score["Scoring engine"]
        NLP["Inference module"]
        Bank["Question bank"]
        Rules["Scoring rubric"]
        HTTP <--> DM
        DM <--> State
        DM <--> Rank
        DM <--> Score
        DM <--> NLP
        Bank --> Rank
        Rules --> Score
    end
    UI <-->|HTTPS and JSON| HTTP
    NLP <-->|Selected context and interpretation| Model["DeepSeek Flash"]
```

The backend loads the versioned question bank and scoring rubric at startup. Conversation history stays in session memory.

## Technology stack

| Layer | Proposed technology | Role |
| --- | --- | --- |
| Web client | React, TypeScript, Vite, Tailwind CSS | Render messages, handle replies and display the result |
| Visualization | Inline SVG | Add a marker to a copy of the project compass |
| HTTP interface | Python, FastAPI, Pydantic | Validate requests, responses and model output |
| Conversation logic | Python modules | Manage turns, rank questions and evaluate evidence |
| Language understanding | DeepSeek Flash | Extract intent, policy stances, reasons and conditions in one request |
| Storage | Process memory and versioned JSON files | Separate temporary sessions from reusable questions and rules |
| Tests | pytest with stubbed interpretations | Replay turns and exercise failure paths without network calls |
| Deployment | Docker, Uvicorn | Serve the built frontend and backend from one origin with a single worker |

## Inference module

The dialogue manager calls `interpret(question, reply, context)`. The module owns the prompt, API credentials, request settings and response validation. Tests can supply fixed interpretations through the same function signature.

Each turn uses one [DeepSeek Flash](https://api-docs.deepseek.com/quick_start/pricing/) request with [thinking disabled](https://api-docs.deepseek.com/guides/thinking_mode) and [JSON output](https://api-docs.deepseek.com/guides/json_mode).

```json
{
  "model": "deepseek-flash",
  "thinking": { "type": "disabled" },
  "response_format": { "type": "json_object" }
}
```

The prompt specifies the expected JSON structure. Pydantic validates the returned intents and claims. The dialogue manager checks evidence references against the session before accepting any changes.

## Conversation lifecycle

Starting a session returns two separate messages in order, the fixed welcome and the opening question. The user can then answer, ask for clarification, skip, revise an earlier answer or finish.

```mermaid
sequenceDiagram
    participant UI as Browser
    participant DM as Dialogue manager
    participant AI as Inference module
    participant S as Scoring engine
    participant Q as Question ranker
    UI->>DM: Start session
    DM->>Q: Select opening question
    Q-->>DM: Question
    DM-->>UI: Welcome and opening question
    loop Each new reply
        UI->>DM: Submit turn
        DM->>AI: Interpret reply in context
        AI-->>DM: Intents and candidate claims
        alt Clarification only
            DM-->>UI: Explain and resume current question
        else Valid answer, revision, skip or finish
            DM->>DM: Apply changes to active evidence
            DM->>S: Assess both axes
            S-->>DM: Evidence, gaps and available scores
            alt Continue
                DM->>Q: Select next question using gaps
                Q-->>DM: Follow-up or new topic
                DM-->>UI: Next question
            else Finish
                DM-->>UI: Profile or explanation of missing evidence
            end
        end
    end
```

A reply can contain both a question and a position. In that case the manager answers the question and processes only the explicit position as evidence. A skip excludes the question from future selection. An explicit finish request ends questioning even when evidence is sparse.

## HTTP interface

The proposed endpoints use JSON. The backend binds each conversation to an opaque, expiring session cookie. Only one turn may be in flight per session.

| Method and path | Request | Successful response |
| --- | --- | --- |
| `POST /api/sessions` | Empty body | Sets the session cookie and returns the two opening messages |
| `POST /api/turns` | Client-generated `turn_id` and `text` | Returns ordered messages, session status and an optional profile |
| `DELETE /api/sessions/current` | Current session cookie | Clears the conversation and expires the cookie |

The client sends only the turn ID and text. While the conversation is active, the profile is empty. On completion the backend returns an explanation with either a compass position or the evidence gaps that prevent one.

## Evidence and question selection

Each question record describes its ID, wording, topic, intended concept, source reference and permitted follow-ups. A separate rubric maps supported concepts to an axis and defines how to combine evidence. The [survey review](survey-review.md) explains why some topics have only a partial match to published survey items.

Each interpreted claim records a policy target, stance, supporting turn and passage, plus any reason, condition or earlier claim it revises. Quoted passages must appear in the user’s messages and revised claims must belong to this session.

| Situation from the sample | Evidence update | Dialogue action |
| --- | --- | --- |
| The user asks whether taxes would rise | None | Explain the funding trade-off and return to the topic |
| The user wants more night buses | Record a service preference. Funding remains unknown. | Ask why late service matters, then who should pay |
| The user permits emergency access to travel records | Qualify the prior approval rule. Preserve the separate objection to bulk access. | Clarify when the exception applies |

The ranker first considers questions that resolve ambiguity in an existing claim. Otherwise it favors questions that address gaps across the two axes while remaining relevant to the conversation. It excludes skipped and already resolved questions. If no useful candidate remains, the manager finishes with the available evidence.

## Scoring and visualization

Every assessment uses the active claims and a pinned rubric version. Repeated claims contribute once. Corrections replace or qualify earlier evidence before recalculation. A missing position remains unknown. Opposing views may coexist and should appear in the explanation.

When both axes have enough support, the backend returns normalized display coordinates from −1 to +1. This is a rendering convention. The scoring rubric and evidence thresholds remain open.

| Coordinate | −1 | +1 | Local SVG position |
| --- | --- | --- | --- |
| Economic | Left | Right | `cx = 370 × economic` |
| Social | Libertarian | Authoritarian | `cy = −370 × social` |

The [base SVG](../assets/political-compass.svg) centers its plotting group at `(400, 432)`. Place the marker inside that group. The vertical sign flips because SVG coordinates increase downward. If either axis is unresolved, omit the marker and explain what remains unclear.

## Deployment and failure handling

One Uvicorn worker serves the Vite build and JSON endpoints in a single container. The backend reads `DEEPSEEK_API_KEY` from its environment. Multiple workers would require shared session storage.

| Event | Expected behavior |
| --- | --- |
| A request is retried | Return the stored response for the same turn ID and text. Reject reuse with different text. |
| Model output is malformed or references unknown evidence | Discard the proposed changes, preserve the current question and offer a retry. |
| DeepSeek times out | Leave the turn uncommitted. The client can retry with the same ID. |
| The session expires or the process restarts | Explain that the conversation has expired and offer a fresh session. |

Before using real replies, review DeepSeek’s retention terms. Tell users before they type that DeepSeek processes their messages. Send only relevant context, exclude replies and profiles from logs, and clear local sessions on deletion or expiry.

## Verification

- Replay the sample with fixed interpretations. Verify message order, clarification, correction and evidence references.
- Check that repeated claims leave scores unchanged and insufficient evidence produces no marker.
- Test all four quadrants, the origin and axis endpoints against the SVG coordinate mapping.
- Exercise duplicate submissions, invalid model output, timeouts and expired sessions.
- With consent, evaluate stance accuracy, missed conditions, correction errors and response latency on independently annotated replies.
- Compare adaptive and fixed question order using the same bank. Measure how many questions reach the same coverage and how often participants correct their summaries.

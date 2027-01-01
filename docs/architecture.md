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

At startup the backend loads a versioned [conversational question bank](question-bank-review.md#what-to-extract-and-what-to-define) and a separate scoring rubric. The source catalogue supports review and traceability. The running chatbot needs no survey respondent data. Conversation history stays in session memory.

## Technology stack

| Layer | Proposed technology | Role |
| --- | --- | --- |
| Web client | React, TypeScript, Vite, Tailwind CSS | Render messages, handle replies and display the result |
| Visualization | Inline SVG | Add a marker to a copy of the project compass |
| HTTP interface | Python, FastAPI, Pydantic | Validate requests, responses and model output |
| Conversation logic | Python modules | Manage turns, rank questions and evaluate evidence |
| Language understanding | DeepSeek Flash | Interpret replies and phrase selected follow-ups |
| Storage | Process memory and versioned JSON files | Separate temporary sessions from reusable questions and rules |
| Tests | pytest with stubbed interpretations | Replay turns and exercise failure paths without network calls |
| Deployment | Docker, Uvicorn | Serve the built frontend and backend from one origin with a single worker |

## Inference module

The inference module sends DeepSeek the current question, the user’s reply and any earlier messages needed to understand it. DeepSeek returns one or more intents and any positions, reasons or conditions they expressed. The module handles the prompt, credentials and response validation.

Interpreting a reply takes one request. A follow-up that needs personalized wording uses a second request after ranking. Stored questions require no generation. Both operations use a [DeepSeek Flash](https://api-docs.deepseek.com/quick_start/pricing/) request with [thinking disabled](https://api-docs.deepseek.com/guides/thinking_mode) and [JSON output](https://api-docs.deepseek.com/guides/json_mode).

```json
{
  "model": "deepseek-flash",
  "thinking": { "type": "disabled" },
  "response_format": { "type": "json_object" }
}
```

The prompt specifies the expected JSON structure. Pydantic validates either a turn interpretation or a generated question. The dialogue manager checks quoted passages and claim references against the current session. Only the scoring engine calculates coordinates.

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
        alt Clarification, explanation or uncertainty alone
            DM-->>UI: Explain and resume current question
        else Answer, revision, skip or finish
            opt New or revised claims
                DM->>DM: Update active evidence
            end
            DM->>S: Assess both axes
            S-->>DM: Evidence, gaps and available scores
            alt Continue
                DM->>Q: Select next question using gaps
                Q-->>DM: Stored question, objective or no candidate
                opt Objective requires wording
                    DM->>AI: Phrase selected follow-up
                    AI-->>DM: Question
                end
                DM-->>UI: Next question or summary if no candidate remains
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
| Interpretation is malformed or references unknown evidence | Discard the proposed changes, preserve the current question and offer a retry. |
| Interpretation times out | Leave the turn uncommitted. The client can retry with the same ID. |
| Follow-up generation fails | Use the reviewed fallback question for the objective. Preserve the accepted answer. |
| The session expires or the process restarts | Explain that the conversation has expired and offer a fresh session. |

Before using real replies, review DeepSeek’s retention terms. Tell users before they type that DeepSeek processes their messages. Send only relevant context, exclude replies and profiles from logs, and clear local sessions on deletion or expiry.

## Verification

- Replay the sample with fixed interpretations. Verify message order, clarification, correction and evidence references. Treat the sample marker as an illustration, never a scoring target.
- Check that repeated claims leave scores unchanged and insufficient evidence produces no marker.
- Test all four quadrants, the origin and axis endpoints against the SVG coordinate mapping.
- Exercise duplicate submissions, invalid model output, timeouts, fallback wording and expired sessions.
- With consent, evaluate stance accuracy, missed conditions, correction errors and response latency on independently annotated replies.
- Compare adaptive and fixed question order using the same bank. Measure how many questions reach the same coverage and how often participants correct their summaries.

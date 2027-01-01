# PoliMirror architecture

PoliMirror is a web chatbot that asks open-ended questions, adapts to the user's reasoning and explains an estimated position on a two-dimensional political compass.

This document describes the **proposed first release**. The repository currently contains the [sample conversation](example-conversation.md) and [compass artwork](../assets/political-compass.svg). The application and HTTP endpoints below are planned.

## High-level architecture

The browser talks to one Python application. The backend owns the conversation, selects the next question and computes the result. A replaceable inference adapter is the only module that communicates with an external language model.

```mermaid
flowchart TB
    UI["Browser · Chat and compass"]
    subgraph Backend["PoliMirror · FastAPI application"]
        HTTP["Session and turn endpoints"]
        DM["Dialogue manager"]
        State[("Session memory")]
        Rank["Question ranker"]
        Score["Scoring engine"]
        NLP["Inference adapter"]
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
    NLP <-->|Selected context and interpretation| Model["External LLM provider"]
```

The arrows show data exchange. The question bank and rubric are versioned files loaded at startup. They contain no conversation history.

## Technology stack

| Layer | Proposed technology | Role |
| --- | --- | --- |
| Web client | React, TypeScript, Vite, Tailwind CSS | Render messages, handle replies and display the result |
| Visualization | Inline SVG | Add a marker to a copy of the project compass |
| HTTP interface | Python, FastAPI, Pydantic | Validate requests, responses and model output |
| Conversation logic | Python modules | Manage turns, rank questions and evaluate evidence |
| Language understanding | Provider-independent inference API | Extract intent, policy stances, reasons and conditions in one request |
| Storage | Process memory and versioned JSON files | Separate temporary sessions from reusable questions and rules |
| Tests | pytest and a fake inference adapter | Replay turns and exercise failure paths without network calls |
| Deployment | Docker, Uvicorn | Serve the built frontend and backend from one origin with a single worker |

## Runtime modules

| Module | Input | Output and responsibility |
| --- | --- | --- |
| Dialogue manager | Session and incoming message | Coordinates interpretation, evidence updates and the next action. Commits one completed turn at a time. |
| Inference adapter | Current question, reply and relevant earlier turns | Returns a provider-neutral interpretation. Isolates credentials, prompts, model names and response parsing. |
| Session store | Session identifier and turn identifier | Holds the current question, turns, active evidence, skipped questions, file versions and prior responses for retries. |
| Question ranker | Active evidence, unanswered topics and question history | Returns a question ID and the reason for selecting it. |
| Scoring engine | Active evidence and rubric version | Returns an assessment for each axis, supporting evidence IDs and unresolved gaps. |
| Profile builder | Assessment and referenced evidence | Produces a plain-language explanation that preserves exceptions and uncertainty. Only the scoring engine sets coordinates. |

## Conversation lifecycle

Starting a session returns two separate messages in order, the fixed welcome and the opening question. The user can then answer, ask for clarification, skip, revise an earlier answer or finish.

```mermaid
sequenceDiagram
    participant UI as Browser
    participant DM as Dialogue manager
    participant AI as Inference adapter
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

For example, the first user reply in the [sample conversation](example-conversation.md) produces a clarification. The browser receives no score.

```json
{
  "turn_id": "turn-01",
  "text": "Would that mean higher taxes?"
}
```

```json
{
  "status": "active",
  "messages": [
    {
      "role": "assistant",
      "text": "It could, depending on how the city replaces the money from fares. Suppose the city has a fixed amount of extra money this year. How would you spend it?"
    }
  ],
  "profile": null
}
```

A completed session returns `status: "complete"` with a profile containing an explanation and either a position or a list of missing evidence. The client never supplies scores or prior evidence.

## Evidence and question selection

Each question record describes its ID, wording, topic, intended concept, source reference and permitted follow-ups. A separate rubric maps supported concepts to an axis and defines how to combine evidence. The [survey review](survey-review.md) explains why some topics have only a partial match to published survey items.

Each interpreted claim records a policy target, stance, supporting turn and passage, plus any reason, condition or earlier claim it revises. The backend checks that cited passages occur in the user's messages and that referenced claims belong to the session. A valid quotation alone cannot guarantee a correct interpretation.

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

The proposed demo runs one application container. Vite builds static assets during the image build. FastAPI serves those assets and the JSON endpoints. Only the backend receives the inference credential. A second worker or replica would require shared session storage to keep conversations consistent.

| Event | Expected behavior |
| --- | --- |
| A request is retried | Return the stored response for the same turn ID and text. Reject reuse with different text. |
| Model output is malformed or references unknown evidence | Discard the proposed changes, preserve the current question and offer a retry. |
| The provider times out | Leave the turn uncommitted. The client can retry with the same ID. |
| The session expires or the process restarts | Explain that the conversation has expired and offer a fresh session. |

Disclose external processing before the first reply. Send only the context needed to interpret the turn. Keep message text and political profiles out of logs. Clear session data on deletion or expiry. Provider retention requires separate review.

## Verification

- Replay the sample with fixed interpretations. Verify message order, clarification, correction and evidence references.
- Check that repeated claims leave scores unchanged and insufficient evidence produces no marker.
- Test all four quadrants, the origin and axis endpoints against the SVG coordinate mapping.
- Exercise duplicate submissions, invalid model output, timeouts and expired sessions.

See [architecture decisions and open questions](architecture-decisions.md) for the inference choice and evaluation plan.

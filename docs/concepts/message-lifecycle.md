# Message Lifecycle

Every communication submitted to Domail transitions through a sequence of lifecycle stages. This document explains each phase and its associated states.

---

## State Diagram

```mermaid
stateDiagram-v2
    [*] --> ACCEPTED: Ingestion (REST / SOAP / SMTP)
    ACCEPTED --> PROCESSING: Picked up by Worker
    PROCESSING --> SUPPRESSED: Recipient on Blacklist
    PROCESSING --> SCRIPT_EXEC: Condition Match
    SCRIPT_EXEC --> RENDERED: Body & Template Compiled
    RENDERED --> DISPATCHING: SMTP Handshake
    DISPATCHING --> DELIVERY_OK: 250 OK Received
    DISPATCHING --> RETRY: Transient SMTP Failure (4xx)
    RETRY --> DISPATCHING: Exponential Backoff
    DISPATCHING --> DELIVERY_BOUNCE: Permanent Failure (5xx)
    DELIVERY_OK --> SEEN: Human Link Click or TrackPixel
```

---

## Lifecycle Stages

### 1. Ingestion (`ACCEPTED`)
- An upstream system submits a payload via REST (`POST /ws/domail-input-rest/email/send`), SOAP (`emailSend`), or SMTP relay.
- The request is validated against input schemas, assigned a unique 64-bit communication ID, and committed to persistent storage.
- An immediate synchronous response containing the communication ID is returned to the caller.

### 2. Scenario Resolution (`PROCESSING`)
- The background processing worker claims the message.
- The recipient address is checked against the active blacklist for the target tenant and scenario. If suppressed, the message terminates with state `SUPPRESSED` and no email is sent.
- Configured scenario conditions (SpEL expressions) evaluate against message variables and headers to select the appropriate processing script and template.

### 3. Script Execution & Transformation
- If a processing script is assigned, the sandboxed JavaScript engine executes the script hooks:
  - Header overrides (`from()`, `replyTo()`, `returnPath()`)
  - Content manipulation (`subject()`, `html()`, `text()`)
  - Attachment injection or validation
  - Tracking policy configuration (`trackLink()`, `trackPixel()`)
  - One-click unsubscribe header generation (`unsubscribe()`)

### 4. Template Compilation (`RENDERED`)
- Dynamic variables provided in the request payload merge into the FreeMarker template.
- Links are converted into HMAC-signed TrackLinks, and the TrackPixel is injected before the closing `</body>` tag (if tracking is enabled).

### 5. Transmission (`DISPATCHING` -> `DELIVERY_OK`)
- The message is queued for the target outbound SMTP relay.
- If the remote MTA responds with an SMTP `250 OK`, the state updates to `DELIVERY_OK`.
- If a transient error (`4xx`) occurs, the message enters a retry queue with exponential backoff.
- If a permanent failure (`5xx`) occurs, the message transitions to `DELIVERY_BOUNCE`, and the failure reason is recorded in the communication logs.

### 6. Recipient Engagement (`SEEN`)
- When the recipient opens the email or clicks a tracked link, the tracking endpoint evaluates the request against human-detection heuristics.
- If verified as human, the communication state updates to `SEEN`, providing delivery confirmation.

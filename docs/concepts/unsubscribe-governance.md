# Unsubscribe & Governance

Managing opt-outs and suppressions is critical for maintaining sender reputation and complying with international privacy regulations (GDPR, CAN-SPAM, CASL) and mailbox provider mandates (Google and Yahoo sender requirements).

---

## Suppression Hierarchy

Domail enforces suppressions across three distinct scopes:

| Scope | Level | Description |
|-------|-------|-------------|
| **Global** | System-Wide | Address is blocked across all tenants on the instance (typically hard bounces, spam complaints, or legal opt-outs). |
| **Tenant** | Organization-Wide | Address is blocked across all marketing and informational scenarios for a given organization or tenant. |
| **Scenario** | Category-Specific | Address is blocked only for a specific scenario or campaign type (e.g. opting out of "Product Newsletter" while continuing to receive "Monthly Invoice"). |

---

## RFC 8058 One-Click List-Unsubscribe

Google and Yahoo mandate that bulk senders support RFC 8058 one-click unsubscription. When configured, Domail automatically injects the standard headers into the outbound MIME message:

```http
List-Unsubscribe: <https://example.cloud.domail.io/tp/unsub/a1b2c3d4...>, <mailto:unsub+a1b2c3d4@example.cloud.domail.io>
List-Unsubscribe-Post: List-Unsubscribe=One-Click
```

When an email client (such as Gmail or Apple Mail) displays the "Unsubscribe" button at the top of the email, clicking it triggers an HTTP `POST` to the URL with the body `List-Unsubscribe=One-Click`. Domail receives the webhook, verifies the cryptographic signature, and immediately records the suppression without requiring recipient login or complex form submissions.

---

## Script Integration

You can control unsubscription headers and links directly within JavaScript processing scripts:

```javascript
// Enable RFC 8058 one-click unsubscribe headers
unsubscribe(true);

// Inject customized unsubscribe link URL
var unsubUrl = getUnsubscribeUrl();
```

---

## Suppressions Management API & CLI

Suppressions can be inspected visually in the **Administration → Blacklist** console or queried programmatically via API and CLI.

![Domail Blacklist Console](../manuals/UserInterfaceDocumentation/Pictures/AdministrationBlacklist.png)

### Querying Suppressions with `domail-cli`
```bash
# List suppressions with pagination
domail blacklist list --limit 50

# Incremental synchronization: query opt-outs since a specific date
domail blacklist list --since 2026-10-01 --scenario-id 105

# Check if an email address is currently blocked
domail blacklist check user@example.com
```

### Checking Blacklist Status via Management REST API
```http
GET /rs/blacklist/check?email=user%40example.com HTTP/1.1
Authorization: Bearer <token>
```
Response:
```json
{
  "email": "user@example.com",
  "blocked": true,
  "scope": "SCENARIO",
  "scenarioId": 105,
  "reason": "USER_UNSUBSCRIBE",
  "created": "2026-10-15T14:22:00Z"
}
```

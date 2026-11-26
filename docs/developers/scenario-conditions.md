# Scenario Matching Conditions

Scenario Matching Conditions use **Spring Expression Language (SpEL)** to dynamically evaluate incoming messages and match them to the appropriate scenario, script, or template.

---

## Evaluation Model

When a communication arrives at an ingestion endpoint without an explicit scenario identifier (e.g. over SMTP or generic REST), or when a scenario contains conditional sub-rules, Domail evaluates conditions in priority order:

1. **Deterministic Priority**: Rules are evaluated from highest priority (lowest numerical index) to lowest.
2. **First Match Wins**: The first condition evaluating to `true` claims the communication.
3. **Fallback Scenario**: If no rules evaluate to `true`, the message routes to the tenant's default fallback scenario.

---

## Available Context Variables

SpEL expressions have access to the root evaluation context:

| Variable | Type | Description |
|----------|------|-------------|
| `#recipient` | string | Target email address (e.g. `jane@example.com`). |
| `#recipientDomain` | string | Domain portion of recipient address (e.g. `example.com`). |
| `#sender` | string | Sender address from the request or SMTP envelope. |
| `#subject` | string | Email subject line. |
| `#tags` | list[string] | Array of tag strings passed in the payload. |
| `#headers` | map[string, string] | Map of MIME or HTTP request headers. |
| `#data` | map[string, Object] | Dynamic template data dictionary. |

---

## SpEL Expression Syntax Examples

### 1. Domain-Based Routing
Match all recipients within a specific enterprise domain:
```spel
#recipientDomain == 'partner.example.com'
```

### 2. Subject Line Keyword Matching
Route billing alerts based on keywords in the subject line:
```spel
#subject != null && (#subject.contains('Invoice') || #subject.contains('Receipt'))
```

### 3. Tag-Based Matching
Check if a specific tag is present in the tags array:
```spel
#tags != null && #tags.contains('vip-tier')
```

### 4. Custom Header Inspection
Evaluate incoming custom headers:
```spel
#headers['X-System-Origin'] == 'BillingService'
```

### 5. Template Payload Inspection
Evaluate nested fields inside the template data dictionary:
```spel
#data != null && #data['amount'] > 1000
```

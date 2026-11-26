# Ingestion REST API

The Ingestion REST API allows applications to submit transactional and bulk communications over standard HTTP.

- **Base Path**: `/ws/domail-input-rest`
- **Authentication**: HTTP Basic Authentication (`ws-username` and `ws-password`)
- **Content Type**: `application/json`

---

## 1. Send Email (`/email/send`)

Submits a standard transactional email.

### Endpoint
```http
POST /ws/domail-input-rest/email/send HTTP/1.1
Authorization: Basic <base64(ws-username:ws-password)>
Content-Type: application/json
```

### Request Payload
```json
{
  "scenario": "Default_REST",
  "recipient": "recipient@example.com",
  "recipientName": "Jane Doe",
  "subject": "Order Confirmation #4092",
  "html": "<h1>Order Received</h1><p>Thank you for your purchase.</p>",
  "text": "Order Received. Thank you for your purchase.",
  "tags": ["order", "billing"]
}
```

### Parameters

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `scenario` | string | Yes | The scenario identifier determining routing and sender configuration. |
| `recipient` | string | Yes | Destination email address. |
| `recipientName` | string | No | Friendly recipient display name. |
| `subject` | string | Yes | Email subject line. |
| `html` | string | No | HTML body content. |
| `text` | string | No | Plaintext fallback body content. |
| `tags` | array[string] | No | Arbitrary tags for tracking and searching. |

### Response (`200 OK`)
```json
{
  "id": 892014,
  "status": "ACCEPTED",
  "created": "2026-11-26T07:15:00Z"
}
```

---

## 2. Send with Template (`/email/sendWithTemplate`)

Renders a stored FreeMarker template using dynamic variables provided in the request payload.

### Endpoint
```http
POST /ws/domail-input-rest/email/sendWithTemplate HTTP/1.1
Authorization: Basic <base64(ws-username:ws-password)>
Content-Type: application/json
```

### Request Payload
```json
{
  "scenario": "Invoice_Notification",
  "recipient": "customer@example.com",
  "templateName": "MonthlyInvoiceSummary",
  "templateData": {
    "customerName": "Jane Doe",
    "invoiceNumber": "INV-2026-1102",
    "amountDue": "149.00",
    "dueDate": "2026-12-10"
  }
}
```

### Response (`200 OK`)
```json
{
  "id": 892015,
  "status": "ACCEPTED",
  "created": "2026-11-26T07:16:00Z"
}
```

---

## 3. Query Communication State (`/communication/state/{id}`)

Inspects the current delivery and lifecycle status of a previously accepted communication.

### Endpoint
```http
GET /ws/domail-input-rest/communication/state/892014 HTTP/1.1
Authorization: Basic <base64(ws-username:ws-password)>
```

### Response (`200 OK`)
```json
{
  "id": 892014,
  "status": "DELIVERY_OK",
  "deliveryState": "SEEN",
  "openedByUser": true,
  "sentAt": "2026-11-26T07:15:04Z",
  "seenAt": "2026-11-26T07:17:22Z"
}
```

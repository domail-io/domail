# Management REST API

The Management REST API provides administrative and governance endpoints to programmatically manage scenarios, scripts, templates, communications, and suppressions.

- **Base Path**: `/rs`
- **Authentication**: JWT Bearer Token (`Authorization: Bearer <jwt-token>`)
- **Content Type**: `application/json`

---

## 1. Authentication (`POST /rs/login`)

Obtain a JWT bearer token using tenant administrator credentials.

### Request
```http
POST /rs/login HTTP/1.1
Content-Type: application/json

{
  "username": "admin",
  "password": "your-password"
}
```

### Response (`200 OK`)
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsIn...",
  "expiresIn": 86400,
  "user": "admin"
}
```

---

## 2. Communications Search (`POST /rs/communication/list`)

Search and filter sent communications by date, scenario, or recipient.

### Request
```http
POST /rs/communication/list HTTP/1.1
Authorization: Bearer <token>
Content-Type: application/json

{
  "dateFrom": "2026-11-01T00:00:00Z",
  "dateTo": "2026-11-26T23:59:59Z",
  "scenario": "Invoice_Notification",
  "limit": 25,
  "offset": 0
}
```

### Response (`200 OK`)
```json
{
  "total": 142,
  "items": [
    {
      "id": 892015,
      "recipient": "customer@example.com",
      "subject": "Monthly Invoice INV-2026-1102",
      "scenario": "Invoice_Notification",
      "status": "DELIVERY_OK",
      "deliveryState": "SEEN",
      "created": "2026-11-26T07:16:00Z"
    }
  ]
}
```

---

## 3. Scenarios Management (`/rs/scenario`)

List, inspect, and update scenarios and their sender constants.

```http
# List scenarios
GET /rs/scenario/list HTTP/1.1
Authorization: Bearer <token>

# Get scenario details
GET /rs/scenario/101 HTTP/1.1
Authorization: Bearer <token>

# Update scenario constants
POST /rs/scenario/101/constants HTTP/1.1
Authorization: Bearer <token>
Content-Type: application/json

{
  "constants": {
    "from.name": "Billing Operations",
    "from.email": "billing@example.com",
    "return.path": "bounces@example.com"
  }
}
```

---

## 4. Blacklist Governance (`/rs/blacklist`)

Query suppressions and verify recipient opt-out status.

```http
# Check recipient block status
GET /rs/blacklist/check?email=user%40example.com HTTP/1.1
Authorization: Bearer <token>

# Query recent suppressions with timestamp cursor
GET /rs/blacklist/list?since=2026-11-01T00:00:00Z&limit=100 HTTP/1.1
Authorization: Bearer <token>
```

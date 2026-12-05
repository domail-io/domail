# Scenarios & Constants

Scenarios represent communication types (such as `Account_Activation`, `Monthly_Invoice`, or `Password_Reset`). They encapsulate routing rules, default sender headers, templates, and tracking policies.

---

## Scenario Configuration

Each scenario includes the following core attributes:

- **Identifier & Name**: Machine-readable key and human-friendly name.
- **Category**: Logical grouping for reporting and access control (e.g. `Transactional`, `Marketing`, `Billing`).
- **Processing Script**: The JavaScript plugin assigned to mutate or validate messages under this scenario.
- **Template Binding**: The default FreeMarker template used when callers do not supply body HTML.
- **Tracking Settings**: Master toggle for TrackPixel and TrackLink generation.

---

## Sender Constants

Scenarios support key-value **Sender Constants** and processing toggles (including DKIM signing, PDF/email signing, TrackPixel defaults, and archive retention) directly in the Scenario detail screen:

![Domail Scenario Constants Configuration](../manuals/UserInterfaceDocumentation/Pictures/ScenarioConstants.png)

| Constant Key | Description | Example |
|--------------|-------------|---------|
| `from.name` | Default sender display name | `Customer Support` |
| `from.email` | Default sender email address | `support@example.com` |
| `replyto.email` | Default Reply-To header | `helpdesk@example.com` |
| `return.path` | Bounce envelope address | `bounces@example.com` |
| `smtp.server.id` | Target outbound SMTP pool | `TRANSACTIONAL_POOL` |

Constants eliminate hardcoded sender identities in application code, allowing operations teams to adjust sender names or relay routing without software redeployments.

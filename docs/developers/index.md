# Developer Guide

Domail provides flexible integration APIs designed to accommodate modern web applications, enterprise backends, and automated pipeline scripts.

!!! info "Complete Single-Page Developer's Guide"
    Looking for the exhaustive field-by-field reference manual (SOAP/REST schemas, signing certificates, QR code scripting, and ActiveMQ queues)? Open the **[Developer's Guide (Single-Page HTML)](../manuals/DevelopersGuide/DevelopersGuide.html){ target="_blank" }** or visit **[Manuals & Downloads](../manuals/index.md)**.

---

## Integration Channels

```mermaid
flowchart TD
    App["Application / Service"] --> REST["Ingestion REST API<br/>(/ws/domail-input-rest)"]
    App --> SOAP["SOAP WSDL Service<br/>(/ws/domail-input-ws)"]
    App --> SMTP["SMTP Relay<br/>(Port 587 / 465)"]
    App --> CLI["domail-cli / MCP Server"]
    Admin["Admin / DevOps"] --> Mgmt["Management REST API<br/>(/rs)"]
```

---

## API Comparison

| Feature | Ingestion REST API | Management REST API | SOAP WSDL | SMTP Relay |
|---------|-------------------|---------------------|-----------|------------|
| **Base Path** | `/ws/domail-input-rest` | `/rs` | `/ws/domail-input-ws` | `smtp.domail.io:587` |
| **Authentication** | HTTP Basic Auth | JWT Bearer Token | WS-Security / Basic | SMTP AUTH |
| **Primary Use** | Dispatching emails, checking delivery states | Managing scenarios, templates, scripts, suppressions | Enterprise ERP / CRM integration | Legacy systems and direct MTA forwarding |
| **Payload Format** | JSON / Multi-part | JSON | XML / WSDL | RFC 5322 MIME |
| **Throughput** | High | Standard | High | High |

---

## Developer Sections

- **[Ingestion REST API](ingestion-api.md)**: Reference for `/ws/domail-input-rest/email/send`, advanced parameters, and template-based sends.
- **[Management REST API](management-api.md)**: Reference for managing scenarios, scripts, templates, and blacklist records.
- **[SOAP WSDL Service](soap-api.md)**: WSDL endpoint specification and integration examples.
- **[Processing Scripts Reference](processing-scripts.md)**: Complete JavaScript plugin API documentation for customizing message execution.
- **[Scenario Matching Conditions](scenario-conditions.md)**: Guide to writing SpEL expressions for intelligent scenario dispatch.
- **[FreeMarker Templates](freemarker-templates.md)**: Templating syntax, dynamic data binding, and best practices.

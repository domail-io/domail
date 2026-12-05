# Domail

[![Documentation](https://img.shields.io/badge/docs-GitHub_Pages-blue.svg)](https://domail-io.github.io/domail/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![CLI](https://img.shields.io/badge/CLI-domail--cli-purple.svg)](https://github.com/domail-io/domail-cli)

**Domail** is a high-reliability, enterprise-grade transactional email and communication delivery platform built for business applications. It provides transactional REST & SOAP ingestion APIs, intelligent template rendering, RFC 8058 one-click unsubscription, and fine-grained scenario-based processing.

---

## Key Capabilities

- **Recovery Workflow**: Automated retries and fallback scenarios prevent lost critical transactional notices during external mail relay outages.
- **Human vs. Bot Tracking**: Advanced link click and pixel open analytics that filter automated email scanner probes (such as security filters) using a 30-second interaction heuristic and user-agent inspection.
- **GDPR & Suppression Governance**: Automated blacklist management supporting global, tenant-wide, and scenario-specific suppressions, with cursor-based incremental synchronization.
- **Dynamic Processing Scripts**: Scriptable payload transformations via sandboxed JavaScript plugin hooks (`to()`, `from()`, `html()`, `trackLink()`, `unsubscribe()`).
- **Clean-Room Tooling**: Official cross-platform CLI and Model Context Protocol (MCP) server for modern DevOps and AI-driven workflows via [`domail-cli`](https://github.com/domail-io/domail-cli).

---

## Architecture Overview

```mermaid
flowchart LR
    A["Client Applications<br/>(REST / SOAP / SMTP)"] --> B["Ingestion Endpoint<br/>(/ws/domail-input-rest)"]
    B --> C["Processing Engine<br/>(Scenarios & Nashorn Scripts)"]
    C --> D["Delivery & Relay<br/>(SMTP / Queue / COAR)"]
    C --> E["Tracking Engine<br/>(TrackPixel & TrackLink)"]
    E --> F["Analytics & Suppression<br/>(SEEN / Blacklist)"]
    G["domail-cli / MCP"] --> H["Management API<br/>(/rs)"]
    H --> C
```

---

## Repositories & Resources

| Component | Description | Links |
|-----------|-------------|-------|
| **Documentation** | Technical guides, API references, on-premise admin manual, and Web UI guide | [Online Docs](https://domail-io.github.io/domail/) • [`docs/`](docs/) |
| **Single-Page Manuals** | Exhaustive Developer's Guide and User Interface Manual (HTML / printable) | [Manuals Hub](https://domail-io.github.io/domail/manuals/) • [Dev Guide](https://domail-io.github.io/domail/manuals/DevelopersGuide/DevelopersGuide.html) • [UI Manual](https://domail-io.github.io/domail/manuals/UserInterfaceDocumentation/UserInterfaceDocumentation.html) |
| **CLI & MCP Server** | Cross-platform Go CLI with stdio Model Context Protocol support | [domail-cli Repo](https://github.com/domail-io/domail-cli) |
| **API Specifications** | Self-contained OpenAPI 3.0 definitions for Ingestion and Management APIs | [`spec/`](spec/) |
| **Code Examples** | Multi-channel runnable snippets (CLI, cURL, Node.js, Python, Java, .NET) | [`examples/`](examples/) |
| **Issue Tracker** | Public bug tracking, feature requests, and documentation issues | [GitHub Issues](https://github.com/domail-io/domail/issues) |

---

## Quickstart: Sending an Email

### Using cURL
```bash
curl -X POST "${DOMAIL_URL}/ws/domail-input-rest/email/send" \
  -u "${DOMAIL_WS_USERNAME}:${DOMAIL_WS_PASSWORD}" \
  -H "Content-Type: application/json" \
  -d '{
    "scenario": "Default_REST",
    "recipient": "user@example.com",
    "subject": "System Notification",
    "html": "<h1>Welcome</h1><p>Your account is ready.</p>"
  }'
```

### Using `domail-cli`
```bash
domail email send \
  --to user@example.com \
  --subject "System Notification" \
  --scenario Default_REST \
  --html "<h1>Welcome</h1><p>Your account is ready.</p>"
```

See the [Documentation Portal](https://domail-io.github.io/domail/) for comprehensive integration guides.

---

## License

The documentation, specifications, examples, and tooling in this repository are available under the [MIT License](LICENSE).

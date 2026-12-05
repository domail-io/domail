# Domail Documentation

Welcome to the official technical documentation for **Domail**, an enterprise-grade transactional communication and deliverability platform.

---

## What is Domail?

Domail bridges the gap between enterprise business systems (ERP, CRM, billing, e-commerce) and high-volume email delivery networks. It acts as an intelligent intermediary that ingests messages over standard protocols (REST, SOAP, SMTP), applies scenario-driven business logic, decorates messages with tracking and unsubscription mechanisms, and delivers messages with delivery guarantees.

```mermaid
flowchart LR
    subgraph Ingestion
        A[Business Applications] -->|REST / SOAP / SMTP| B[Ingestion Layer]
    end
    subgraph Engine
        B --> C[Scenario Engine]
        C --> D[JavaScript Processing Scripts]
        C --> E[Template Rendering]
    end
    subgraph Delivery & Tracking
        C --> F[SMTP Relay / Outbox]
        C --> G[Tracking Service]
        G --> H[Human vs. Bot Analytics]
    end
```

---

## Documentation Structure

The documentation is organized into five functional sections:

### 1. [Core Concepts](concepts/index.md)
Understand the fundamental architecture of Domail:
- **[Message Lifecycle](concepts/message-lifecycle.md)**: From submission to delivery confirmation and receipt archiving.
- **[Tracking & Analytics](concepts/tracking-and-analytics.md)**: How TrackPixel and TrackLink measure engagement while filtering automated bot pre-scanners.
- **[Unsubscribe & Governance](concepts/unsubscribe-governance.md)**: Compliance with RFC 8058 one-click unsubscription and hierarchical suppression lists.

### 2. [Developer Guide](developers/index.md)
Integrate applications and build custom workflow extensions:
- **[Ingestion REST API](developers/ingestion-api.md)**: Send messages, batch campaigns, and query delivery states.
- **[Management REST API](developers/management-api.md)**: Programmatically configure scenarios, templates, scripts, and suppressions.
- **[SOAP WSDL Service](developers/soap-api.md)**: Enterprise integration with legacy and SOAP-oriented backends.
- **[Processing Scripts Reference](developers/processing-scripts.md)**: Author sandboxed JavaScript plugins to mutate headers, bodies, attachments, and tracking parameters.
- **[Scenario Matching Conditions](developers/scenario-conditions.md)**: Write SpEL expressions to route and customize messages based on payload metadata.
- **[FreeMarker Templates](developers/freemarker-templates.md)**: Create responsive, data-driven email bodies using FreeMarker templates.

### 3. [Administration Guide](admin/index.md)
Deploy and maintain on-premise and dedicated instances:
- **[On-Premise VM Deployment](admin/vm-deployment.md)**: Hypervisor requirements, storage planning, and network topology.
- **[Configuration Properties](admin/configuration-properties.md)**: Complete reference for system parameters, queue sizes, and timeouts.
- **[Security & DKIM](admin/security-dkim.md)**: Domain authentication, DKIM key generation, SPF alignment, and TLS configuration.

### 4. [Web UI Guide](ui/index.md)
Manage daily operations through the web interface:
- **[Dashboard & Analytics](ui/dashboard.md)**: Real-time traffic, delivery health, and human engagement charts.
- **[Communications Search & Resend](ui/communications.md)**: Locate past messages, inspect rendering and transmission logs, and trigger safe redelivery.
- **[Scenarios & Constants](ui/scenarios.md)**: Group communications by category and configure default sender identities.

### 5. [CLI & MCP Tooling](cli/index.md)
Automate workflows and integrate AI assistants:
- **[`domail-cli`](cli/index.md)**: Cross-platform command-line tool with built-in Model Context Protocol (MCP) server for developer automation and AI coding agents.

### 6. [Complete Reference Manuals](manuals/index.md)
Prefer an exhaustive single-page manual for deep dives or printing to PDF?
- **[Developer's Guide (Single-Page HTML)](manuals/DevelopersGuide/DevelopersGuide.html){ target="_blank" }**
- **[User Interface Manual (Single-Page HTML)](manuals/UserInterfaceDocumentation/UserInterfaceDocumentation.html){ target="_blank" }**

---

## Platform Preview

![Domail Dashboard Overview](manuals/UserInterfaceDocumentation/Pictures/DashboardScreen.png)

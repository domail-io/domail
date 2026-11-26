# Core Concepts

Domail is designed around an event-driven architecture that balances high-throughput ingestion with enterprise auditability and compliance.

---

## Architectural Principles

1. **Protocol Decoupling**: Upstream applications communicate with Domail using their native protocols—modern JSON REST, legacy SOAP, or standard SMTP. The ingestion layer normalizes all incoming requests into a canonical communication object.
2. **Scenario-Based Routing**: Rather than embedding email configuration (sender addresses, templates, tracking flags, retry policies) inside application code, callers specify a **Scenario**. The scenario determines how the message is rendered, which scripts process it, which SMTP pool dispatches it, and how unsubscriptions are enforced.
3. **Deterministic State Machine**: Every message progresses through well-defined lifecycle states (`ACCEPTED`, `PROCESSING`, `RENDERED`, `DISPATCHED`, `DELIVERY_OK`, `DELIVERY_BOUNCE`, `SEEN`). States are strictly auditable via the Management API, CLI, and Web UI.
4. **Verifiable Engagement**: Email open and click tracking filters out aggressive automated security scanners and antispam link-crawlers using human verification heuristics, ensuring that open rates and seen flags reflect genuine recipient engagement.
5. **Clean Suppression Governance**: Suppressions and unsubscriptions are enforced prior to dispatch, preventing unintentional messages to opted-out recipients while maintaining support for critical transactional exemptions.

---

## Key Subsystems

- **Ingestion Service**: Authenticates callers and persists raw communication requests.
- **Scenario Processor**: Matches rules and evaluates SpEL conditions to select scripts and templates.
- **Scripting Engine**: Executes sandboxed JavaScript plugins to decorate and customize messages.
- **Delivery Engine**: Manages connection pools, SMTP transactions, rate limiting, and backoff retries.
- **Tracking Service**: Handles incoming HTTP requests for track pixels and wrapped links, recording analytics and redirecting recipients.
- **Blacklist Manager**: Enforces hierarchical suppressions (global, tenant-wide, and scenario-specific).

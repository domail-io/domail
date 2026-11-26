# Multi-Channel Code Examples

Domail provides tested, runnable code examples across multiple programming languages and communication channels in the [`examples/`](https://github.com/domail-io/domail/tree/main/examples) directory.

---

## Channels & Languages

| Channel / Language | Directory | Description |
|--------------------|-----------|-------------|
| **cURL** | [`examples/curl/`](https://github.com/domail-io/domail/tree/main/examples/curl) | Shell scripts for REST Ingestion and delivery state checking |
| **CLI** | [`examples/cli/`](https://github.com/domail-io/domail/tree/main/examples/cli) | Automation workflows using `domail-cli` |
| **Node.js** | [`examples/nodejs/`](https://github.com/domail-io/domail/tree/main/examples/nodejs) | Modern Fetch API integration for Node.js |
| **Python** | [`examples/python/`](https://github.com/domail-io/domail/tree/main/examples/python) | Clean Requests-based script matching web snippets |
| **Java** | [`examples/java/`](https://github.com/domail-io/domail/tree/main/examples/java) | Modern Maven project with REST and SOAP clients (JDK 17+) |
| **.NET** | [`examples/dotnet/`](https://github.com/domail-io/domail/tree/main/examples/dotnet) | Modern .NET 8 SDK console app with REST and SOAP clients |
| **SMTP** | [`examples/smtp/`](https://github.com/domail-io/domail/tree/main/examples/smtp) | Direct SMTP submission over STARTTLS port 587 |
| **ActiveMQ** | [`examples/activemq/`](https://github.com/domail-io/domail/tree/main/examples/activemq) | JMS consumer listening for delivery and engagement events |
| **Scripts** | [`examples/scripts/`](https://github.com/domail-io/domail/tree/main/examples/scripts) | JavaScript processing plugins and SpEL matching rules |

All examples read credentials dynamically from standard environment variables:
- `DOMAIL_URL`
- `DOMAIL_WS_USERNAME`
- `DOMAIL_WS_PASSWORD`

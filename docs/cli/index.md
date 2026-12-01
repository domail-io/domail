# CLI & MCP Tooling

`domail-cli` is the official cross-platform client command-line tool and Model Context Protocol (MCP) server for Domail.

!!! note "Prerequisite"
    Installing `domail-cli` (via Go, Homebrew, Scoop, or release binaries) installs only the **`domail` client CLI** — not the Domail server itself. You need an active **Domail Cloud** tenant or **Domail On-Premise VM** instance ([domail.io](https://domail.io)) to connect to.

- **GitHub Repository**: [github.com/domail-io/domail-cli](https://github.com/domail-io/domail-cli)
- **License**: MIT License

---

## Installation

### Via Go
```bash
go install github.com/domail-io/domail-cli/cmd/domail@latest
```

### Via Homebrew (macOS / Linux)
```bash
brew install domail-io/tap/domail
```

### Via Scoop (Windows)
```powershell
scoop bucket add domail-io https://github.com/domail-io/scoop-bucket
scoop install domail
```

---

## Core Workflows

### 1. Authenticating
```bash
# Interactive login
domail login --url https://<tenant>.cloud.domail.io --username admin
```

### 2. Sending Emails
```bash
domail email send \
  --to user@example.com \
  --subject "System Update" \
  --scenario Default_REST \
  --html "<h1>Update Complete</h1>"
```

### 3. Querying Communications
```bash
# List communications
domail comm list --scenario Default_REST --limit 10

# Inspect tracked links
domail comm tracklinks 12345
```

---

## AI Model Context Protocol (MCP) Server

`domail-cli` embeds a native stdio MCP server that connects directly to AI tools such as Claude Desktop, Cursor, and Antigravity:

```bash
# Register automatically with Claude Desktop / Antigravity
domail setup-mcp
```

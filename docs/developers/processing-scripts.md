# Processing Scripts Reference

Processing scripts are sandboxed JavaScript plugins that execute during message rendering to inspect, mutate, or enrich communications before dispatch.

---

## Script Execution Lifecycle

When a communication matches a scenario that has a processing script configured, the script runs in an isolated Nashorn execution context before template compilation and MIME assembly. Scripts can be authored using the interactive **Script Builder** in the Web UI or synchronized via `domail-cli`:

![Domail Script Builder and Editor](../manuals/UserInterfaceDocumentation/Pictures/ConfigurationScriptsAddNew2Script.png)

```mermaid
flowchart TD
    Ingest[Normalized Request] --> Script[Processing Script Execution]
    Script -->|Mutate Headers| Headers[From, To, Reply-To, Return-Path]
    Script -->|Mutate Body| Body[HTML / Text Content]
    Script -->|Configure Tracking| Tracking[TrackPixel / TrackLink Policy]
    Script -->|Set Unsubscribe| Unsub[RFC 8058 Headers]
    Headers & Body & Tracking & Unsub --> Render[MIME Assembly & Dispatch]
```

---

## Security Sandbox & Isolation

Processing scripts run in a restricted sandbox:
- **No Direct System Access**: Direct operating system access, file system access (`java.io.File`), and arbitrary reflection are prohibited.
- **Controlled Facade**: Scripts interact exclusively with the message through exposed facade methods and global context variables.
- **Fail-Safe Execution**: If a script throws an unhandled exception, the communication transitions to a failed state (`PROCESSING_FAILED`), and the full stack trace is recorded in the communication logs without crashing the engine.

---

## API Reference

### 1. Recipient & Header Methods

#### `to(address, [displayName])`
Overrides or appends destination addresses.
```javascript
// Override primary recipient
to("archive@example.com");

// Add display name
to("support@example.com", "Support Desk");
```

#### `from(address, [displayName])`
Overrides the sender address and display name for this communication.
```javascript
from("notifications@example.com", "System Alert");
```

#### `replyTo(address, [displayName])`
Sets the `Reply-To` email header.
```javascript
replyTo("no-reply@example.com");
```

#### `returnPath(address)`
Configures the envelope bounce address (SMTP `MAIL FROM`).
```javascript
returnPath("bounces@example.com");
```

#### `subject(newSubject)`
Inspects or rewrites the email subject line.
```javascript
var current = subject();
if (!current.startsWith("[URGENT]")) {
    subject("[URGENT] " + current);
}
```

---

### 2. Body & Content Methods

#### `html([content])`
Gets or replaces the HTML body content.
```javascript
var currentHtml = html();
html(currentHtml + "<p><small>Sent via Secure Dispatch</small></p>");
```

#### `text([content])`
Gets or replaces the plaintext fallback body content.
```javascript
var currentText = text();
text(currentText + "\n\nSent via Secure Dispatch");
```

---

### 3. Tracking & Analytics Methods

#### `trackPixel(enable)`
Enables or disables injection of the `1x1` open-tracking pixel for this message.
```javascript
// Disable tracking for internal administrative notices
if (to().indexOf("@mycompany.com") !== -1) {
    trackPixel(false);
}
```

#### `trackLink(enable)`
Enables or disables hyperlink rewriting into HMAC-signed TrackLinks.
```javascript
trackLink(true);
```

#### `trackLinkExclude(urlPattern)`
Excludes URLs matching a given prefix or substring from being rewritten.
```javascript
trackLinkExclude("https://auth.example.com/reset");
```

---

### 4. Unsubscribe & Compliance Methods

#### `unsubscribe(enable)`
Enables or disables injection of RFC 8058 `List-Unsubscribe` headers.
```javascript
// Enable one-click unsubscription for marketing communications
unsubscribe(true);
```

#### `getUnsubscribeUrl()`
Returns the generated signed HTTPS unsubscribe URL for injection into HTML footers.
```javascript
var unsubLink = getUnsubscribeUrl();
var footer = '<p><a href="' + unsubLink + '">Unsubscribe from notifications</a></p>';
html(html() + footer);
```

---

### 5. Attachment Handling

#### `addAttachment(filename, bytes, mimeType)`
Appends a dynamic attachment to the outgoing message.
```javascript
addAttachment("terms.pdf", pdfByteArray, "application/pdf");
```

#### `getAttachments()`
Returns a list of attached files for inspection or validation.
```javascript
var files = getAttachments();
for (var i = 0; i < files.length; i++) {
    log("Attachment found: " + files[i].getName());
}
```

---

## Practical Examples

### Example A: Dynamic Sender Selection
Route sender addresses based on the recipient's country code:
```javascript
var recipient = to();
if (recipient.endsWith(".de")) {
    from("kundenservice@example.de", "Kundenservice");
} else if (recipient.endsWith(".fr")) {
    from("service@example.fr", "Service Client");
} else {
    from("support@example.com", "Customer Support");
}
```

### Example B: Injecting Compliant Footer
Automatically append an unsubscribe footer and compliance disclosure to promotional emails:
```javascript
unsubscribe(true);
var unsubUrl = getUnsubscribeUrl();

var footerHtml = 
    '<hr style="border: none; border-top: 1px solid #e0e0e0; margin-top: 20px;" />' +
    '<div style="font-size: 12px; color: #777;">' +
    '  <p>You received this email because you registered on example.com.</p>' +
    '  <p><a href="' + unsubUrl + '" style="color: #555;">Unsubscribe from these emails</a></p>' +
    '</div>';

html(html() + footerHtml);
```

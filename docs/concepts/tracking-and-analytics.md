# Tracking & Analytics

Domail provides built-in open and click tracking with heuristics designed to distinguish genuine human engagement from automated email security scanners and antispam link crawlers.

---

## How Tracking Works

When tracking is enabled for a scenario or communication:

1. **TrackPixel**: An invisible `1x1` transparent GIF image (`/tp/pixel/...`) is appended before the closing `</body>` tag of the HTML message.
2. **TrackLink**: Every hyperlink (`<a href="...">`) in the HTML body is rewritten to route through the Domail tracking gateway (`/tp/link/...`).

When a recipient loads images or clicks a link, the request hits the tracking endpoint, which records the interaction and (for links) issues an immediate HTTP `302 Found` redirect to the destination URL.

![Domail TrackLinks Management](../manuals/UserInterfaceDocumentation/Pictures/TrackLinks.png)

In the visual template designer, TrackLinks and One-Click Unsubscribe actions can be inserted directly onto selected text:

![Inserting TrackLinks and Unsubscribe in Template Editor](../manuals/UserInterfaceDocumentation/Pictures/TrackLinkTemplate.png)

---

## The Bot Detection Challenge

Modern corporate email servers (such as Microsoft Defender for Office 365, Google Workspace, and Mimecast) pre-fetch all images and links in incoming emails to check for malicious content before delivering the message to the user's inbox.

If a tracking system blindly counts every HTTP request as a human "open" or "click", analytics become skewed with false positives, and campaigns appear to have 100% open rates seconds after delivery.

---

## Domail Human Detection Heuristics

Domail uses multiple verification filters before marking a communication as `SEEN` or incrementing human open counts:

### 1. User-Agent Classification
Incoming requests are checked against a database of known security scanners, crawlers, and headless browser user-agents. Requests matching known automated scanners are logged as bot checks and do not trigger human engagement flags.

### 2. The 30-Second Heuristic Rule
Security scanners typically fetch tracking pixels and links within seconds of an SMTP delivery handshake. Domail evaluates the timestamp delta between SMTP delivery (`DELIVERY_OK`) and the first tracking request:
- Requests occurring within milliseconds of delivery are flagged as automated pre-scanners.
- Interleaved link clicks that occur across dozens of links simultaneously within sub-second intervals are flagged as automated crawlers.
- User interactions occurring after typical reading latency update the `openedByUser` flag and set communication state to `SEEN`.

### 3. HMAC URL Signing & Tamper Prevention
All tracking URLs include an HMAC-SHA256 signature generated with the tenant's private tracking key. This prevents:
- Third-party enumeration of communication IDs
- URL tampering or forged click events
- Open redirect attacks (the destination URL cannot be replaced without invalidating the cryptographic signature)

---

## Tracking Script APIs

In processing scripts, you can customize tracking on a per-message or per-link basis:

```javascript
// Enable or disable open tracking pixel
trackPixel(true);

// Enable or disable link rewriting
trackLink(true);

// Exclude specific domains or URLs from being rewritten
trackLinkExclude("https://example.com/login");
```

# Communications Search & Resend

The Communications interface is the primary operational tool for troubleshooting customer delivery issues, auditing past notifications, and safely resending failed or requested messages.

---

## Searching Communications

![Domail Communications Filter Panel](../manuals/UserInterfaceDocumentation/Pictures/CommunicationsFilterHeader.png)

Communications can be filtered by:
- **Date Range**: Precise timestamps down to the second.
- **Recipient Email**: Exact match or domain wildcard (`*@example.com`).
- **Scenario**: Filter by specific business scenario (e.g. `Password_Reset`, `Monthly_Invoice`).
- **Delivery State**: Filter by `ACCEPTED`, `PROCESSING`, `DELIVERY_OK`, `DELIVERY_BOUNCE`, or `SEEN`.
- **Tags**: Search by custom metadata tags attached during ingestion.

---

## Detailed Communication View

Clicking a communication row opens the detailed audit view:

1. **Metadata & Status**: Unique communication ID, scenario, timestamp, sender, recipient, and current delivery state.
2. **HTML & Plaintext Preview**: Visual preview of the compiled message body with headers and attachments.
3. **Transmission Logs**: Detailed event log recording SMTP response codes, TLS handshake ciphers, and retry attempts.
4. **Tracked Links Table**: Complete list of links in the message, click counts, timestamps, and human engagement verification flags.
5. **Raw Ingestion Source**: The original JSON, XML, or MIME request payload as received from the upstream system.

---

## Resend & Redelivery

If a recipient requests redelivery, or if an external relay outage has resolved:
- **Resend Action**: Administrators can click **Resend** to dispatch an exact copy of the message through the outbound queue.
- **Audit Tracking**: Resent messages generate a fresh delivery lifecycle with reference links to the original communication ID.

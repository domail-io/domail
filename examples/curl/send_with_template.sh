#!/usr/bin/env bash
# Submit an email rendered from a stored FreeMarker template
set -euo pipefail

: "${DOMAIL_URL:?Error: DOMAIL_URL environment variable is not set}"
: "${DOMAIL_WS_USERNAME:?Error: DOMAIL_WS_USERNAME environment variable is not set}"
: "${DOMAIL_WS_PASSWORD:?Error: DOMAIL_WS_PASSWORD environment variable is not set}"

RECIPIENT="${1:-customer@example.com}"

curl -sS -X POST "${DOMAIL_URL}/ws/domail-input-rest/email/sendWithTemplate" \
  -u "${DOMAIL_WS_USERNAME}:${DOMAIL_WS_PASSWORD}" \
  -H "Content-Type: application/json" \
  -d '{
    "scenario": "Invoice_Notification",
    "recipient": "'"${RECIPIENT}"'",
    "templateName": "MonthlyInvoiceSummary",
    "templateData": {
      "customerName": "Jane Doe",
      "invoiceNumber": "INV-2026-1102",
      "amountDue": "149.00",
      "dueDate": "2026-12-10"
    }
  }'
echo

#!/usr/bin/env bash
# Submit a transactional email via Domail Ingestion REST API
set -euo pipefail

: "${DOMAIL_URL:?Error: DOMAIL_URL environment variable is not set}"
: "${DOMAIL_WS_USERNAME:?Error: DOMAIL_WS_USERNAME environment variable is not set}"
: "${DOMAIL_WS_PASSWORD:?Error: DOMAIL_WS_PASSWORD environment variable is not set}"

RECIPIENT="${1:-recipient@example.com}"

curl -sS -X POST "${DOMAIL_URL}/ws/domail-input-rest/email/send" \
  -u "${DOMAIL_WS_USERNAME}:${DOMAIL_WS_PASSWORD}" \
  -H "Content-Type: application/json" \
  -d '{
    "scenario": "Default_REST",
    "recipient": "'"${RECIPIENT}"'",
    "subject": "Order Confirmation",
    "html": "<h1>Order Received</h1><p>Thank you for your order.</p>",
    "text": "Order Received. Thank you for your order.",
    "tags": ["transactional", "order"]
  }'
echo

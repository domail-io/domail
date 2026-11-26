#!/usr/bin/env bash
# Query delivery and engagement state of a communication
set -euo pipefail

: "${DOMAIL_URL:?Error: DOMAIL_URL environment variable is not set}"
: "${DOMAIL_WS_USERNAME:?Error: DOMAIL_WS_USERNAME environment variable is not set}"
: "${DOMAIL_WS_PASSWORD:?Error: DOMAIL_WS_PASSWORD environment variable is not set}"

COMMUNICATION_ID="${1:?Usage: $0 <communication-id>}"

curl -sS -X GET "${DOMAIL_URL}/ws/domail-input-rest/communication/state/${COMMUNICATION_ID}" \
  -u "${DOMAIL_WS_USERNAME}:${DOMAIL_WS_PASSWORD}" \
  -H "Accept: application/json"
echo

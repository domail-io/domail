#!/usr/bin/env bash
# Automate email dispatch and tracking verification using domail-cli
set -euo pipefail

: "${DOMAIL_URL:?Error: DOMAIL_URL is required}"
: "${DOMAIL_USERNAME:?Error: DOMAIL_USERNAME is required}"
: "${DOMAIL_PASSWORD:?Error: DOMAIL_PASSWORD is required}"

echo "1. Logging in to Domail instance..."
echo "${DOMAIL_PASSWORD}" | domail login --url "${DOMAIL_URL}" --username "${DOMAIL_USERNAME}" --password-stdin

echo "2. Sending email..."
DISPATCH_OUTPUT=$(domail email send \
  --to "recipient@example.com" \
  --subject "Automated Pipeline Notice" \
  --scenario "Default_REST" \
  --html "<h1>Notification</h1><p>Check the <a href='https://example.com/status'>status page</a>.</p>" \
  --format json)

echo "Response: ${DISPATCH_OUTPUT}"

COMM_ID=$(echo "${DISPATCH_OUTPUT}" | grep -o '"id": *[0-9]*' | awk '{print $2}')
if [ -n "${COMM_ID}" ]; then
  echo "3. Inspecting tracked links for communication ID: ${COMM_ID}"
  domail comm tracklinks "${COMM_ID}"
fi

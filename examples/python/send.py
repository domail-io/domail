#!/usr/bin/env python3
"""
Send an email via Domail Ingestion REST API using Python requests.
"""
import os
import sys
import requests
from requests.auth import HTTPBasicAuth

DOMAIL_URL = os.environ.get("DOMAIL_URL")
WS_USERNAME = os.environ.get("DOMAIL_WS_USERNAME")
WS_PASSWORD = os.environ.get("DOMAIL_WS_PASSWORD")

if not DOMAIL_URL or not WS_USERNAME or not WS_PASSWORD:
    sys.exit("Error: DOMAIL_URL, DOMAIL_WS_USERNAME, and DOMAIL_WS_PASSWORD must be set.")

recipient = sys.argv[1] if len(sys.argv) > 1 else "recipient@example.com"
endpoint = f"{DOMAIL_URL.rstrip('/')}/ws/domail-input-rest/email/send"

payload = {
    "scenario": "Default_REST",
    "subject": "Notification via Python",
    "htmlBody": "<b>Hello from Python!</b><p>Your transaction has processed successfully.</p>",
    "to": [
        {
            "addressName": "Valued Customer",
            "emailAddress": recipient
        }
    ]
}

response = requests.post(
    endpoint,
    auth=HTTPBasicAuth(WS_USERNAME, WS_PASSWORD),
    json=payload,
    headers={"Content-Type": "application/json"},
    timeout=15
)

if response.status_code >= 400:
    sys.exit(f"HTTP error {response.status_code}: {response.text}")

print(f"Communication dispatched successfully: {response.json()}")

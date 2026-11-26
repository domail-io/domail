#!/usr/bin/env python3
"""
Send an email via Domail SMTP Relay on port 587 with STARTTLS.
"""
import os
import smtplib
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

SMTP_HOST = os.environ.get("DOMAIL_SMTP_HOST", "smtp.cloud.domail.io")
SMTP_PORT = int(os.environ.get("DOMAIL_SMTP_PORT", 587))
SMTP_USER = os.environ.get("DOMAIL_SMTP_USER")
SMTP_PASS = os.environ.get("DOMAIL_SMTP_PASS")

if not SMTP_USER or not SMTP_PASS:
    sys.exit("Error: DOMAIL_SMTP_USER and DOMAIL_SMTP_PASS must be set.")

sender = os.environ.get("DOMAIL_SENDER", "notifications@example.com")
recipient = sys.argv[1] if len(sys.argv) > 1 else "recipient@example.com"

msg = MIMEMultipart("alternative")
msg["Subject"] = "Transactional Alert via SMTP Relay"
msg["From"] = f"Notification Service <{sender}>"
msg["To"] = recipient
msg["X-Domail-Scenario"] = "Default_REST"

text_part = MIMEText("Hello!\nThis message was relayed via Domail SMTP.", "plain")
html_part = MIMEText("<h1>Hello!</h1><p>This message was relayed via <b>Domail SMTP</b>.</p>", "html")

msg.attach(text_part)
msg.attach(html_part)

print(f"Connecting to {SMTP_HOST}:{SMTP_PORT}...")
with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
    server.ehlo()
    server.starttls()
    server.ehlo()
    server.login(SMTP_USER, SMTP_PASS)
    server.sendmail(sender, [recipient], msg.as_string())

print(f"Message successfully delivered to SMTP relay for {recipient}.")

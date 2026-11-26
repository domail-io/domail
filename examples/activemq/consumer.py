#!/usr/bin/env python3
"""
Consume asynchronous communication delivery and engagement events from Domail ActiveMQ queue.
Requires: pip install stomp.py
"""
import json
import os
import sys
import time

try:
    import stomp
except ImportError:
    sys.exit("Error: stomp.py is required. Run: pip install stomp.py")

ACTIVEMQ_HOST = os.environ.get("ACTIVEMQ_HOST", "localhost")
ACTIVEMQ_PORT = int(os.environ.get("ACTIVEMQ_PORT", 61613))
ACTIVEMQ_USER = os.environ.get("ACTIVEMQ_USER", "admin")
ACTIVEMQ_PASS = os.environ.get("ACTIVEMQ_PASS", "admin")
QUEUE_NAME = os.environ.get("ACTIVEMQ_QUEUE", "/queue/domail.events")

class DomailEventListener(stomp.ConnectionListener):
    def on_error(self, frame):
        print(f"Error received: {frame.body}", file=sys.stderr)

    def on_message(self, frame):
        try:
            event = json.loads(frame.body)
            comm_id = event.get("communicationId")
            event_type = event.get("eventType") # e.g. DELIVERY_OK, BOUNCE, SEEN
            timestamp = event.get("timestamp")
            print(f"[{timestamp}] Event {event_type} for Communication #{comm_id}")
        except json.JSONDecodeError:
            print(f"Raw message: {frame.body}")

conn = stomp.Connection([(ACTIVEMQ_HOST, ACTIVEMQ_PORT)])
conn.set_listener("", DomailEventListener())
conn.connect(ACTIVEMQ_USER, ACTIVEMQ_PASS, wait=True)
conn.subscribe(destination=QUEUE_NAME, id=1, ack="auto")

print(f"Listening for Domail delivery events on {ACTIVEMQ_HOST}:{ACTIVEMQ_PORT} {QUEUE_NAME} (Press Ctrl+C to stop)...")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nDisconnecting...")
    conn.disconnect()

// Send an email via Domail Ingestion REST API using native fetch (Node.js 18+)
const domailUrl = process.env.DOMAIL_URL;
const wsUsername = process.env.DOMAIL_WS_USERNAME;
const wsPassword = process.env.DOMAIL_WS_PASSWORD;

if (!domailUrl || !wsUsername || !wsPassword) {
  console.error("Error: DOMAIL_URL, DOMAIL_WS_USERNAME, and DOMAIL_WS_PASSWORD must be set.");
  process.exit(1);
}

async function sendEmail() {
  const credentials = Buffer.from(`${wsUsername}:${wsPassword}`).toString("base64");
  const endpoint = `${domailUrl.replace(/\/+$/, "")}/ws/domail-input-rest/email/send`;

  const payload = {
    scenario: "Default_REST",
    subject: "Notification via Node.js",
    htmlBody: "<b>Hello from Node.js!</b><p>Your transaction has processed successfully.</p>",
    to: [
      {
        addressName: "Valued Customer",
        emailAddress: process.argv[2] || "recipient@example.com"
      }
    ]
  };

  const response = await fetch(endpoint, {
    method: "POST",
    headers: {
      "Authorization": `Basic ${credentials}`,
      "Content-Type": "application/json"
    },
    body: JSON.stringify(payload)
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(`HTTP error ${response.status}: ${errorText}`);
  }

  const result = await response.json();
  console.log("Communication dispatched successfully:", result);
}

sendEmail().catch((err) => {
  console.error("Failed to send email:", err.message);
  process.exit(1);
});

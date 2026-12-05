# Security & DKIM Configuration

Email deliverability and reputation depend heavily on proper cryptographic signing and domain authentication (DKIM, SPF, DMARC).

---

## 1. DomainKeys Identified Mail (DKIM)

DKIM signs outgoing email messages with a private cryptographic key, allowing recipient mail transfer agents (MTAs) to verify that the message originated from the specified sender domain and was not altered in transit.

### Generating DKIM Keys
Generate a 2048-bit RSA key pair:
```bash
# Generate private key
openssl genrsa -out dkim_private.pem 2048

# Extract public key in DER format for DNS publication
openssl rsa -in dkim_private.pem -pubout -outform DER | openssl base64 -A > dkim_public.txt
```

### Publishing the DNS TXT Record
Publish the public key in your sending domain's DNS:
```dns
default._domainkey.example.com. IN TXT "v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA..."
```

### Enabling DKIM in the Web UI
Administrators can enable global DKIM signing and immediate validation under **Administration → Settings → DKIM**:

![Domail DKIM Settings](../manuals/UserInterfaceDocumentation/Pictures/AdministrationSettingsDKIM.png)

---

## 2. Sender Policy Framework (SPF)

Authorize Domail sending IP addresses in your domain's SPF record:

```dns
example.com. IN TXT "v=spf1 ip4:198.51.100.42 include:_spf.domail.io ~all"
```

---

## 3. DMARC Policy (Domain-based Message Authentication, Reporting, and Conformance)

Publish a DMARC policy requiring alignment between the `From` header and the DKIM/SPF domain:

```dns
_dmarc.example.com. IN TXT "v=DMARC1; p=reject; rua=mailto:dmarc-reports@example.com; pct=100; aspf=r; adkim=r"
```

---

## 4. Transport Layer Security (TLS)

Domail enforces opportunistic or mandatory TLS encryption on outbound SMTP delivery:
- **Opportunistic TLS (Default)**: Initiates STARTTLS during the SMTP handshake; falls back to plaintext only if the recipient MTA refuses TLS.
- **Mandatory TLS**: Strict TLS verification; if the destination MTA does not support TLS 1.2+ or presents an expired certificate, delivery halts and an error is logged.

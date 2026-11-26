# On-Premise VM Deployment

The Domail On-Premise Virtual Appliance provides an enterprise-ready, hardened deployment suitable for air-gapped environments, strict data residency requirements, and regulated industries (banking, healthcare, government).

---

## Hardware & System Requirements

### Recommended Sizing

| Sizing Tier | Daily Email Volume | vCPUs | RAM | Storage (SSD) | Network |
|-------------|--------------------|-------|-----|---------------|---------|
| **Standard** | Up to 100,000 | 4 | 8 GB | 100 GB | 1 Gbps |
| **High Volume** | 100,000 – 1,000,000 | 8 | 16 GB | 250 GB | 1 Gbps |
| **Enterprise** | 1,000,000+ | 16+ | 32 GB+ | 500 GB+ NVMe | 10 Gbps |

### Supported Hypervisors
- VMware vSphere / ESXi 7.0+
- Linux KVM / QEMU / Proxmox VE
- Microsoft Hyper-V (Windows Server 2019+)
- Oracle VirtualBox (for development and staging evaluation)

---

## Network Architecture & Port Requirements

```mermaid
flowchart TD
    subgraph LAN["Internal Corporate Network"]
        Apps["Business Systems (ERP, CRM)"]
        Admins["Administrators"]
    end
    subgraph Appliance["Domail VM Appliance"]
        MTA["SMTP Relay (25/587)"]
        API["Ingestion & Management API (8443)"]
        UI["Web Interface (8443)"]
    end
    subgraph WAN["Internet"]
        Recipients["Recipient Mail Servers (Port 25)"]
        CloudRelay["External Smarthost Relay"]
    end

    Apps -->|TCP 587/25| MTA
    Apps -->|HTTPS 8443| API
    Admins -->|HTTPS 8443| UI
    MTA -->|Outbound TCP 25| Recipients
    MTA -->|Outbound TCP 587| CloudRelay
```

### Inbound Ports
- **TCP 8443 / 443**: HTTPS Web UI and REST/SOAP Ingestion APIs.
- **TCP 587**: Inbound SMTP submission from internal applications (with STARTTLS).
- **TCP 25**: Internal SMTP relay listener.
- **TCP 22**: SSH administrative access (hardened, key-only authentication).

### Outbound Ports
- **TCP 25**: Outbound SMTP delivery directly to destination MX servers.
- **TCP 587**: Outbound SMTP delivery via external upstream smarthost or cloud relay.
- **TCP 53**: DNS resolution (high performance, local recursive caching recommended).
- **TCP 123**: NTP time synchronization.

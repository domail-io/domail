# Administration Guide

This guide covers deployment, configuration, and infrastructure maintenance for on-premise virtual appliances and dedicated private instances of Domail.

---

## Deployment Options

1. **Domail Cloud (SaaS)**: Fully managed, multi-tenant cloud service with dedicated IP warmup, automated scaling, and continuous updates.
2. **On-Premise Virtual Machine (VM Appliance)**: Self-contained enterprise virtual appliance deployed within your corporate datacenter or private cloud (VMware ESXi, KVM, VirtualBox, Hyper-V).

---

## Administration Sections

- **[On-Premise VM Deployment](vm-deployment.md)**: Hardware sizing, hypervisor provisioning, network topology, and initial bootstrap.
- **[Configuration Properties](configuration-properties.md)**: Complete reference for `application.properties` settings, SMTP pools, thread pools, and queue sizes.
- **[Security & DKIM](security-dkim.md)**: DKIM key generation, SPF alignment, DMARC policies, and TLS configuration.

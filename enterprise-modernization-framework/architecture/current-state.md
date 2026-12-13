# Illustrative Current-State Architecture

This example depicts a common legacy integration landscape. It is conceptual and does not represent a real company or production environment.

```mermaid
flowchart LR
 CH[Web and Mobile Channels] --> GW[Legacy API Gateway]
 GW --> APP[Monolithic Application]
 APP --> DB[(Operational Database)]
 APP --> MQ[Batch and Point-to-Point Integrations]
 MQ --> EXT[External Partner Systems]
 APP --> DW[(Reporting Warehouse)]
```

## Typical assessment questions
- Which capabilities are tightly coupled in the monolith?
- Where are duplicate APIs and point-to-point integrations maintained?
- What are the operational, security, scalability, and support constraints?
- Which data stores are authoritative, and how is lineage maintained?
- What is the measured baseline for availability, latency, change lead time, and cost?

# 03 - Phased Migration Wave Planning Strategy

| Wave | Scope | Risk Profile | Exit Criteria |
| :--- | :--- | :--- | :--- |
| **Wave 0: Foundation** | Hub-Spoke Landing Zone, ExpressRoute/VPN, DNS, IAM, Azure Migrate setup | Low | Connectivity validated, RBAC & Policy active |
| **Wave 1: Pilot & Dev/Test** | Non-production apps, standalone internal tools, low-dependency workloads | Low | Successful test failover, cutover runbook verified |
| **Wave 2: Business Apps** | Tier-2 production web/API workloads and shared middleware | Medium | Zero Sev-1 defects, monitoring baselines green |
| **Wave 3: Core & Databases** | Tier-1 mission-critical databases and tightly coupled ERP/financial services | High | RPO/RTO SLA verified, 72-hour hypercare signed off |

# 02 - Migration Strategy Decision Matrix (6Rs Framework)

| Strategy | Description | Best-Fit Workload Signals | Azure Target Service |
| :--- | :--- | :--- | :--- |
| **Rehost** | Lift-and-shift OS/VM image without code changes | Legacy COTS apps, tight cutover deadlines | Azure Virtual Machines (Azure Migrate) |
| **Replatform** | Minimal optimization to managed PaaS without core redesign | Standard SQL/PostgreSQL DBs, IIS/.NET/Java web apps | Azure SQL MI, Azure App Service |
| **Refactor** | Re-architect into cloud-native microservices/containers | High-growth apps needing elastic scaling & CI/CD agility | Azure Kubernetes Service (AKS), Functions |
| **Repurchase** | Replace custom/legacy app with commercial SaaS | Commodity CRM, ITSM, HR, or email systems | Microsoft 365, SaaS equivalents |
| **Retire** | Decommission redundant or unused workloads | Zero active sessions, duplicate tooling | Decommissioned |
| **Retain** | Keep on-premises temporarily due to compliance or hardware lock-in | Mainframes, latency-bound shop-floor appliances | On-Premises (Hybrid via ExpressRoute) |

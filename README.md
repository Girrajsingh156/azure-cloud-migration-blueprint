# Azure Cloud Migration & Enterprise Architecture Blueprint

[![Framework](https://img.shields.io/badge/Methodology-CAF%20%26%206Rs-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)](docs/02-6rs-decision-matrix.md)
[![Migration](https://img.shields.io/badge/Azure-Migrate%20%26%20ASR-00D2FF?style=for-the-badge)](docs/01-target-architecture.md)
[![Automation](https://img.shields.io/badge/Automation-Python%20%7C%20PowerShell-A78BFA?style=for-the-badge)](automation/inventory_discovery.py)
[![BCDR](https://img.shields.io/badge/Resilience-Cutover%20%26%20Rollback-10B981?style=for-the-badge)](runbooks/cutover-runbook.md)

End-to-end **Enterprise Cloud Migration Assessment, Architecture & Execution Framework** covering On-Premises discovery, workload dependency mapping, **6Rs decision matrix**, phased migration wave planning, **pre/during/post-migration checklists**, **cutover & rollback runbooks**, **BIA & BCDR**, and automated connectivity and post-migration health validation scripts.

---

## Target Migration Architecture

```mermaid
flowchart LR
    subgraph ONPREM["On-Premises Datacenter"]
        APP1[Web & App VMs]
        DB1[SQL / Oracle DBs]
        DISC[Azure Migrate Appliance]
        APP1 --> DISC
        DB1 --> DISC
    end

    subgraph CONN["Hybrid Connectivity"]
        ER[ExpressRoute / S2S VPN]
    end

    subgraph AZURE["Azure Landing Zone Target"]
        HUB[Hub VNet + Firewall + Bastion]
        SPOKE[Workload Spoke VNet]
        ASR[Azure Site Recovery Vault]
        PAAS[Azure SQL / App Service / AKS]
        MON[Azure Monitor & Log Analytics]
        HUB --> SPOKE
        SPOKE --> PAAS
        SPOKE --> MON
    end

    ONPREM -->|Replication & Cutover| ER
    ER --> HUB
    DISC -->|Assessment & Dependency Map| ASR
```

---

## Repository Structure

```text
azure-cloud-migration-blueprint/
├── docs/
│   ├── 01-target-architecture.md        # On-Premises to Azure target architecture
│   ├── 02-6rs-decision-matrix.md        # 6Rs migration strategy scoring matrix
│   ├── 03-wave-planning-strategy.md     # Phased migration wave roadmap
│   ├── 04-risk-and-bia.md               # Risk assessment & Business Impact Analysis
│   └── 05-bcdr-plan.md                  # Disaster Recovery & Business Continuity Plan
├── checklists/
│   ├── pre-migration-checklist.md
│   ├── during-migration-checklist.md
│   └── post-migration-checklist.md
├── runbooks/
│   ├── cutover-runbook.md               # T-7d to T+24h cutover sequence
│   └── rollback-runbook.md              # Rollback triggers & recovery sequence
└── automation/
    ├── inventory_discovery.py           # Discovery, 6Rs scoring & wave assignment
    ├── dependency_mapper.py             # Application-to-service dependency graph builder
    ├── validate_connectivity.ps1        # ExpressRoute/VPN, DNS & TCP port validator
    ├── post_migration_healthcheck.py    # Post-cutover health check & Markdown report
    └── sample_data/
        └── workload_inventory.csv       # Sample workload dataset
```

---

## Quick Start

### 1. Run Workload Discovery & 6Rs Wave Scoring
```bash
python automation/inventory_discovery.py \
  --input automation/sample_data/workload_inventory.csv \
  --output migration_assessment_report.json
```

### 2. Generate Dependency Map
```bash
python automation/dependency_mapper.py --input automation/sample_data/workload_inventory.csv
```

### 3. Validate Hybrid Network Connectivity
```powershell
pwsh ./automation/validate_connectivity.ps1 -Targets @("10.10.1.10:443", "10.10.2.10:1433")
```

### 4. Run Post-Migration Health Validation
```bash
python automation/post_migration_healthcheck.py --targets https://portal.azure.com --output post_migration_report.md
```

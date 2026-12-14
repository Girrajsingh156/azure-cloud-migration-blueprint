# 05 - Disaster Recovery & Business Continuity Planning (BCDR)

## BCDR Architecture
- **Multi-Zone High Availability:** Deploy Tier-1 workloads across Azure Availability Zones (`Zone 1`, `Zone 2`, `Zone 3`) for 99.99% SLA.
- **Cross-Region Disaster Recovery:** Replicate critical Azure VMs to paired Azure region using **Azure Site Recovery (ASR)** and enable Geo-Redundant Storage (`GRS` / `RA-GRS`).
- **Automated Backup Policy:** Azure Backup Vault with immutable snapshots, 30-day daily retention, and 12-month monthly retention.
- **DR Drill Cadence:** Bi-annual non-disruptive isolated failover drills validated against documented RTO/RPO targets.

# Azure Migration Cutover Runbook

| Timeline | Phase | Action | Owner |
| :--- | :--- | :--- | :--- |
| **T - 48h** | Preparation | Lower DNS TTL to 60s; confirm replication health 100% | Network / Cloud Lead |
| **T - 2h** | Freeze | Freeze production deployments & take final source backups | App Owner / DBA |
| **T - 0** | Quiesce | Enable maintenance page; stop app services & source VMs | DevSecOps / Ops |
| **T + 15m** | Final Sync | Run final Azure Migrate / DMS delta sync & cutover | Cloud Migration Lead |
| **T + 45m** | Network & DNS | Update DNS A/CNAME records & verify ExpressRoute/NSG flows | Network Engineer |
| **T + 60m** | Validation | Run `validate_connectivity.ps1` & `post_migration_healthcheck.py` | QA / DevSecOps |
| **T + 90m** | Go / No-Go | Formal Go/No-Go checkpoint; open traffic or invoke Rollback Runbook | Migration Commander |

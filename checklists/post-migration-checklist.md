# Post-Migration Checklist

- [ ] Confirm all health endpoints return HTTP 200 and database read/write checks pass
- [ ] Verify Azure Monitor agents, Log Analytics ingestion, and alert rules are active
- [ ] Confirm Azure Backup jobs and ASR cross-region replication are enabled and healthy
- [ ] Validate RBAC permissions, Key Vault Managed Identity access, and resource tags
- [ ] Obtain Business / Application Owner UAT sign-off and open 72-hour hypercare window
- [ ] Archive migration validation report and decommission legacy source VMs after hold period

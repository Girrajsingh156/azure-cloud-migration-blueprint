# During-Migration Checklist

- [ ] Confirm Change Advisory Board (CAB) maintenance window start and bridge call active
- [ ] Quiesce application write traffic and place user-facing endpoints in maintenance mode
- [ ] Trigger final delta replication sync in Azure Migrate / DMS and verify 0 pending lag
- [ ] Gracefully shut down source on-premises VMs to prevent split-brain writes
- [ ] Execute Azure cutover deployment and attach target NSG / load balancer backend pools
- [ ] Update internal/external DNS records to point to Azure endpoints
- [ ] Run automated connectivity and health validation scripts (`post_migration_healthcheck.py`)

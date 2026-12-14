# Pre-Migration Checklist

- [ ] Complete infrastructure & application discovery via `inventory_discovery.py` and Azure Migrate
- [ ] Validate workload dependency graph and firewall port matrix (`dependency_mapper.py`)
- [ ] Confirm 6Rs classification and Business Impact tier (RTO/RPO) with application owners
- [ ] Verify Azure Landing Zone target subnets, NSGs, UDRs, and Private Endpoints are provisioned
- [ ] Test ExpressRoute/VPN connectivity and DNS resolution (`validate_connectivity.ps1`)
- [ ] Complete isolated test migration (sandbox VNet) and UAT sign-off
- [ ] Lower DNS TTL to 60 seconds at T-48 hours and freeze schema/config changes at T-24 hours
- [ ] Take full verified pre-cutover backup/snapshot of source VMs and databases

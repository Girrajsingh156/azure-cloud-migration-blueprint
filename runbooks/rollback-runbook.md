# Azure Migration Rollback Runbook

## Rollback Decision Triggers
Invoke immediate rollback if any of the following occur before the Go/No-Go checkpoint (`T + 90m`):
1. Critical data corruption or unrecoverable database replication mismatch.
2. Core application endpoints fail health checks for > 20 minutes with no clear remediation.
3. Network routing or ExpressRoute/Firewall outage blocking production authentication.

## Rollback Execution Sequence
1. **Halt Azure Traffic:** Remove Azure endpoints from Traffic Manager / Application Gateway / Load Balancer.
2. **Revert DNS:** Restore DNS records back to original on-premises IPs (60s TTL enables rapid propagation).
3. **Power On Source:** Start quiescent on-premises source VMs (which remained intact and untouched during cutover).
4. **Verify Source Integrity:** Run smoke tests and confirm database transaction logs and user login flows.
5. **Post-Incident Review:** Capture Azure Migrate logs, update cutover defect tracker, and schedule wave re-attempt.

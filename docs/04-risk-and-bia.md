# 04 - Migration Risk Assessment & Business Impact Analysis (BIA)

## Business Impact Tiers
| Tier | Criticality | Max Tolerable Downtime (MTD) | Target RTO | Target RPO |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1** | Mission-Critical Revenue/Core | < 1 hour | <= 30 mins | <= 5 mins |
| **Tier 2** | Business Operational | < 4 hours | <= 2 hours | <= 15 mins |
| **Tier 3** | Internal / Non-Critical | < 24 hours | <= 12 hours | <= 24 hours |

## Key Migration Risks & Mitigations
| Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- |
| Undiscovered upstream/downstream dependency | Medium | High | Run automated dependency mapper & 14-day Azure Migrate agentless/agent capture |
| Bandwidth saturation during initial replication | Medium | Medium | Throttle replication windows outside business hours & stage ExpressRoute QoS |
| DNS propagation delay during cutover | High | Medium | Lower DNS TTL to 60s at T-48h before cutover window |
| Post-cutover database performance regression | Low | High | Capture PerfMon/AWR baselines pre-migration and validate DTU/vCore sizing |

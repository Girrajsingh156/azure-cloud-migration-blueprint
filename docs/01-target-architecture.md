# 01 - On-Premises to Azure Target Architecture

## Architecture Overview
The target Azure environment follows the Cloud Adoption Framework (CAF) Hub-Spoke topology:
- **Hybrid Connectivity:** Primary ExpressRoute circuit with redundant Site-to-Site IPsec VPN failover into the Hub `GatewaySubnet`.
- **Network Inspection:** Azure Firewall in the Hub inspects east-west and north-south traffic via User Defined Routes (UDRs).
- **Compute & Data Modernization:**
  - Stateless VMs -> Azure Virtual Machine Scale Sets or Azure App Service
  - Relational Databases -> Azure SQL Managed Instance / Azure Database for PostgreSQL
  - Legacy / COTS VMs -> Rehosted to Azure IaaS VMs via Azure Migrate
- **Security & Observability:** Private Endpoints for all PaaS services, Azure Key Vault for secrets, and centralized Log Analytics workspace.

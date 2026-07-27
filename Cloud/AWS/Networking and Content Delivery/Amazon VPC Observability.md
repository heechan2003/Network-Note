---
type: concept
domain: cloud
status: imported
aliases:
  - VPC Observability
  - Observability (AWS VPC)
---

# Amazon VPC Observability

## Flow Logs

Capture information about IP traffic going into interfaces

- Entire VPC: VPC Flow Logs
- Single Subnet: Subnet Flow Logs
- Single ENI: Elastic Network Interface (ENI) Flow Logs
 
### Storage

S3: Long term storage, Athena Analysis, Compliance  
CloudWatch Logs: Operational monitoring
 
### Information

- Source IP, Dest IP
- Soruce Port, Dest Port
- Protocol
- Packet Count
- Bytes transferred
- ACCEPT / REJECT
 
## Traffic Mirroring

Copies network traffic from an ENI to another destination

- Captures actual packet for deeper visibility
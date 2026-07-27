---
type: concept
domain: cloud
status: imported
aliases:
  - Global Accelerator
---

# AWS Global Accelerator

Fixing Internet path between user and server

- TCP Termination at Edge: GA completes 3 way handshake with user at edge location, user doesn't have to wait for round-trip all the way to origin region
- Health Check & Instant Failover: Constantly monitors endpoints (ALB, NLB, EC2). If whole AWS region goes down, GA detects and reroutes all users to healthy region
- Traffic dials: Use dials to send e.g. 80% of traffic to Oregon and 20% to Virigina
- Best for Non-HTTP apps, Gaming, Multi-region failover (TCP and UDP)

![[Attachments/Cloud/AWS Global Accelerator/Exported image 20260724102335-0.png|America Edge location Europe Private AWS Public AL...]]  

## Operation

### Anycast IP addresses

Two Static IPv4 addresses upon global accelerator creation

- Same IPs announced from all AWS edge locations globally at same time
- User connects to GA's static anycast IP (happens at the edge location)
 
### Fast Lane

User traffic hits closest Edge location and travels through AWS private Network backbone

- Abovids public internet
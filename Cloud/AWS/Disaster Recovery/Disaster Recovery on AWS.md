---
type: concept
domain: cloud
status: imported
aliases:
  - Data Recovery
  - Disaster Recovery
---

# Disaster Recovery on AWS

![[Attachments/Cloud/Disaster Recovery on AWS/Exported image 20260724102345-0.png|Data loss Downtime RPO Disaster RTO]]  

## RPO (Recovery Point Objective)

Answers how much data can we afford to lose

- High RPO: RPO = 24hrs, one day of data loss is acceptable
- Low RPO: RPO = Seconds, Almost no data loss acceptable
 
## RTO (Recovery Time Objective)

How long can the application be unavailable

- High RTO: Hours or Days, Non-critical system
- Low RTO: Seconds or Minutes, Mission-critical apps
 
## DR Strategy

### Backup & Restore

Everything runs only in primary environment

- Backup stored elsewhere
- Restore everything when disaster occurs
- AWS Backup, EBS Snapshots, RDS snapshots, S3, Glacier
- Cheapest: Only pay for backups
- Highest RPO and RTO

![[Attachments/Cloud/Disaster Recovery on AWS/Exported image 20260724102350-1.png|Corporate data aws AWS Cloud aws AWS Cloud center ...]]  

### Pilot Light

Keep only critical components running in AWS

- Rest of the services can boot quickly
- Faster recovery due to core systems
- Lower RTO and RPO

![[Attachments/Cloud/Disaster Recovery on AWS/Exported image 20260724102351-2.png|53 Corporate data aws AWS Cloud center Route 53 EC...]]  

### Warm Standby

Entire Application already running in reduced capacity

- Autoscale on disaster
- Medium Cost, Fast recovery
- Low RTO and RPO

![[Attachments/Cloud/Disaster Recovery on AWS/Exported image 20260724102353-3.png|Corporate data aws center 53 AWS Cloud Reverse Rou...]]  

### Active/Active (Hot Site)

Two fully operational enviornments - Both actively sending traffic

- Route 53, Aurora Global database, S3 CRR, Global Accelerator
- Region A fails \> Use region B almost instantly
- Most expensive as everything duplicated
- Lowest RTO and RPO

![[Attachments/Cloud/Disaster Recovery on AWS/Exported image 20260724102354-4.png|Corporate data aws center active 53 active AWS Clo...]]  

## AWS Elastic Disaster Recovery (DRS)

Quickly and easily recover physical, virtual and cloud-based servers into AWS

- Protect most critical databases, enterprise apps
- Continuous block-level replication for servers
- Launch recovery environment on disaster
 ![[Attachments/Cloud/Disaster Recovery on AWS/Exported image 20260724102356-5.png|Corporate Data Center Any cloud aws AWS Cloud Elas...]]
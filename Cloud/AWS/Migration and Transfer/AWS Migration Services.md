---
type: concept
domain: cloud
status: imported
aliases:
  - Migration
---

# AWS Migration Services

## AWS Database Migration Service (DMS)

Moves data from one database to another

- Source Database remains online
- DMS uses a replication Instance
- Continuous Data Replication (CDC): Change Data Capture Change continue Replicating
- DMS Multi-AZ: High Availability, Reduced Downtime, Replication resilience

![[Attachments/Cloud/AWS Migration Services/Exported image 20260724102408-0.png|Source DB EC2 instance Running DMS Target DB]]  

## AWS Schema Conversion Tool (SCT)

Convert Database's schema from one engine to another

![[Attachments/Cloud/AWS Migration Services/Exported image 20260724102410-1.png|Oracle MySQL Source DB DMS SCT Target DB different...]]  

## AWS Application Migration Service (MGN)

MGN Migrates entire servers (not databases) to AWS

- Lift and Shift solution simplifying migrating apps to AWS
- Successor to CloudEndure Migration

![[Attachments/Cloud/AWS Migration Services/Exported image 20260724102411-2.png|Corporate Data Center Any cloud aws AWS Cloud Appl...]]  

## AWS Application Discovery Service

Migration assessment tool

- Plan Migration projects by gathering information about on-premise data centers
- Server utilization data and dependency mapping are important for migrations
 
## AWS Migration Hub

Tracks Migration progress

- DMS, MGN, other migration projects
 
## VMware Cloud

Allows customers to run VMware workloads on AWS without converting them to native AWS services

- Extend data center capcity to AWS but keep using VMware cloud software

![[Attachments/Cloud/AWS Migration Services/Exported image 20260724102413-3.png|Customer Data Center aws AWS Cloud AWS Services VM...]]  

## VM Import/Export

Imports VM images into EC2 as AMI or export EC2 instances back to VM format
 
### Workflow

VMware VM  
↓  
VM Import  
↓  
AMI  
↓  
EC2
## AWS Database Migration Service (DMS)

Moves data from one database to another

- Source Database remains online
- DMS uses a replication Instance
- Continuous Data Replication (CDC): Change Data Capture Change continue Replicating
- DMS Multi-AZ: High Availability, Reduced Downtime, Replication resilience

![Source DB EC2 instance Running DMS Target DB](Exported%20image%2020260724102408-0.png)  

## AWS Schema Conversion Tool (SCT)

Convert Database's schema from one engine to another

![Oracle MySQL Source DB DMS SCT Target DB different...](Exported%20image%2020260724102410-1.png)  

## AWS Application Migration Service (MGN)

MGN Migrates entire servers (not databases) to AWS

- Lift and Shift solution simplifying migrating apps to AWS
- Successor to CloudEndure Migration

![Corporate Data Center Any cloud aws AWS Cloud Appl...](Exported%20image%2020260724102411-2.png)  

## AWS Application Discovery Service

Migration assessment tool

- Plan Migration projects by gathering information about on-premise data centers
- Server utilization data and dependency mapping are important for migrations
 
### Migration Hub

Tracks Migration progress

- DMS, MGN, other migration projects
 
## VMware Cloud

Allows customers to run VMware workloads on AWS without converting them to native AWS services

- Extend data center capcity to AWS but keep using VMware cloud software

![Customer Data Center aws AWS Cloud AWS Services VM...](Exported%20image%2020260724102413-3.png)  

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
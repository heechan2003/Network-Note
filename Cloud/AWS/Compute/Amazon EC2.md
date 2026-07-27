---
type: concept
domain: cloud
status: imported
aliases:
  - EC2
  - Elastic Compute Cloud
---

# Amazon Elastic Compute Cloud (EC2)

Infrastructure as a Service Renting Virtual machines

- Elastic IP: Own Fixed Public IPv4 for the instance (Should be avoided)
    - Max 5 per account
- Regional vCPU quota exists / Unit of compute capacity per region
 
## EC2 User Data

Bootstrap (launching commands when machine starts) instances using EC2 user data script

- runs once at instance first start
- used to automate boot tasks
- runs with root user
 
## Sizing & Configuration Options

- OS: Linux, Windows, MAC OS
- CPU: Compute power & Cores
- RAM
- Storage space: EBS & EFS, EC2 Instance Store
- Network card
- Firewall rules
 
## Instance Types

![[Attachments/Cloud/Amazon EC2/Exported image 20260724101903-0.png|m5.2xlarge m instance class . 5 generation AWS imp...]]

EC2 instance naming convention
 
General Purpose (T, M): Balanced CPU, Memory and Networking

- Web servers and small databases

Compute Optimized (C): High-performance processors.

- Batch processing, media transcoding, High-performace servers

Memory Optimized (R, X, z): High RAM, workloads that process large data sets in memory

- distributed web scale cache store, In-memory database, Apps performing real-time processing of big unstructured data

Storage Optimized (I, D, H): Great for storage intensive tasks

- Relational & NoSQL database, Cache for in-memory database, Distributed file system
 
## Purchasing Options

On-demand instances: Short workload, predictable pricing, pay by second

- No long term commitment, short term uninturrupted
 
Reserved (1 & 3 years): Best for steady- state applications

- Reserve specific instance attribute (Instance Type, Region, Tenancy, OS)
- Scope: Regional or Zonal
- Possible to sell reserved instances on reserved instances marketplace
 
Savings plans: Flexible version of Reserved, commit to dollor-per-hour spend rather than specific instance type

- Locked to specific instance family & AWS region
- Flexible across instance size, OS and Tenancy
 
Spot Instances: Best for fault-tolerant, stateless or batch jobs

- AWS can reclaim instances with 2 min warning
- Instance deleted (default) or saved
- Spot Fleet: Automatically request spot instances with lowest price, optionally includes on-demand instances
 
Dedicated hosts: Physical servers dedicated

- For strict compliance
- Dedicated Instances: run on dedicated hardware may share hardware with other instances in same account
 
Capacity Reservation: Reserve capacity in specific AZ for any duration
 
## EC2 Hibernate

In-memory (RAM) state preserved

- Instance is Terminated by default boot takes faster with hibernate
- RAM state written to EBS Volume

![[Attachments/Cloud/Amazon EC2/Exported image 20260724101904-1.png|EC2 Instance Running RAM Root EBS Volume Encrypted...]]  

## Placement Group

Control over EC2 placement strategy
 
### Cluster

Clusters instances into low-latency group in a single AZ

- Great network between instances
- If AZ fails, all intances fails

![[Attachments/Cloud/Amazon EC2/Exported image 20260724101906-2.png|EC2 EC2 EC2 Placement group Cluster Same AZ Low la...]]  

### Spread

Spread instances across underlying hardware

- Max 7 instances per group per AZ
- Span across AZs, Reduce risk in simultaenous failure

![[Attachments/Cloud/Amazon EC2/Exported image 20260724101910-3.png|Useast1a Useast1b Useast1c EC2 EC2 EC2 Hardware 1 ...]]  

### Partition

Spreads instances across different partitions within an AZ

- Scales to 100s of EC2 instances prer group
- Up to 7 partitions per AZ
- Span across multiple AZs in same region

![[Attachments/Cloud/Amazon EC2/Exported image 20260724101912-4.png|useast1a useast1b EC2 EC2 EC2 EC2 EC2 EC2 EC2 EC2 ...]]  

## Nitro Systems

Next-gen EC2 platform with hypervisor offloading

- Delivers near bare-metal performance with enhanced security
- For high performance workloads requiring maximum compute efficiency
- Supports 100Gbps enhanced networking
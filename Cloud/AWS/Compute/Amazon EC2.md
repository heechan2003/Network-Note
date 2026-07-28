---
type: concept
domain: cloud
status: reviewed
aliases:
  - EC2
  - Elastic Compute Cloud
sources:
  - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-purchasing-options.html
  - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html
  - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-groups.html
  - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/dedicated-hosts-overview.html
  - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/reserved-instances-types.html
---

# Amazon Elastic Compute Cloud (EC2)

Infrastructure service for running virtual-machine and bare-metal instances
with customer-selected compute, storage, networking, image, and tenancy.

- An Elastic IP address is an account-allocated static public IPv4 address that
  can be mapped to a supported resource. Public IPv4 addresses incur charges,
  so allocate them only when the design requires them
    - The default Elastic IP quota is commonly five per Region and is
      adjustable; it is not one account-wide hard maximum.
- Regional vCPU-based quotas limit many running On-Demand and Spot instance
  families. Separate quotas and limits also apply to some instance types and
  purchasing models.

## EC2 User Data

Bootstrap (launching commands when machine starts) instances using EC2 user data script

- Cloud-init/user-data scripts commonly run on first boot by default, but AMI,
  operating-system, and agent configuration can change this behavior
- used to automate boot tasks
- Linux cloud-init typically runs scripts as root; Windows launch agents use
  Windows-specific behavior. Treat user data as sensitive because instance
  principals and console/API users can potentially retrieve it

## Sizing & Configuration Options

- OS: Linux, Windows, or macOS on supported instance families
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

- Batch processing, media transcoding, high-performance servers

Memory Optimized (R, X, z): High RAM, workloads that process large data sets in memory

- distributed web scale cache store, In-memory database, Apps performing real-time processing of big unstructured data

Storage Optimized (I, D, H): Great for storage intensive tasks

- Relational & NoSQL database, Cache for in-memory database, Distributed file system

## Purchasing Options

On-Demand Instances: No long commitment. Billing granularity, minimums, and
software charges vary by operating system and offering.

- No long-term commitment; useful for short-lived or unpredictable workloads
  that should not accept Spot interruption risk.

Reserved Instances (one- or three-year term): Billing discount for matching
usage, not a different instance type.

- Regional and Zonal scope have different flexibility; a Zonal Reserved
  Instance can also provide a capacity reservation, while a Regional one does
  not
- Scope: Regional or Zonal
- Eligible Standard Reserved Instances can be listed on the Reserved Instance
  Marketplace; Convertible Reserved Instances cannot.

Savings Plans: Commit to an hourly compute spend for one or three years.

- EC2 Instance Savings Plans are tied to an instance family and Region but are
  flexible across size, Availability Zone, operating system, and tenancy
- Compute Savings Plans are more flexible across EC2 family, size, Region,
  operating system, tenancy, and eligible Fargate/Lambda usage, usually in
  exchange for a different discount level

Spot Instances: Best for fault-tolerant, stateless or batch jobs

- AWS can interrupt capacity; a two-minute interruption notice is provided on a
  best-effort basis for most termination/stop interruptions, and rebalance
  recommendations can arrive earlier
- Interruption behavior can be terminate, stop, or hibernate where supported
  and configured. Instance-store data is not preserved by stop/hibernate
- EC2 Fleet and Spot Fleet support allocation strategies such as
  price-capacity-optimized and capacity-optimized; choosing only the lowest
  price can increase interruption risk

Dedicated Hosts: physical servers dedicated to the customer, with host-level
visibility and placement control.

- Useful for eligible bring-your-own-license models and requirements that need
  dedicated hardware; using one does not make a workload compliant by itself.
- Dedicated Instances run on hardware dedicated to one customer account but do
  not provide host placement or socket/core visibility.

On-Demand Capacity Reservation: reserves matching instance capacity in a
specific Availability Zone without a term commitment. Charges apply while the
reservation is active, whether or not matching instances use it.

## EC2 Hibernate

Hibernation stops a supported instance after writing RAM state to the encrypted
EBS root volume. Resuming can be faster than a cold application start.

- Hibernation is not termination, continues to incur storage charges, has
  instance/AMI/root-volume prerequisites, and is subject to maximum hibernation
  duration

![[Attachments/Cloud/Amazon EC2/Exported image 20260724101904-1.png|EC2 Instance Running RAM Root EBS Volume Encrypted...]]

## Placement Group

Control over EC2 placement strategy

### Cluster

Clusters instances into low-latency group in a single AZ

- Great network between instances
- A single-AZ cluster placement group shares that Availability Zone's failure
  domain

![[Attachments/Cloud/Amazon EC2/Exported image 20260724101906-2.png|EC2 EC2 EC2 Placement group Cluster Same AZ Low la...]]

### Spread

Spread instances across underlying hardware

- A rack-level spread placement group supports up to seven running instances
  per Availability Zone per group in an AWS Region.
- Span across Availability Zones to reduce the risk of simultaneous failure

![[Attachments/Cloud/Amazon EC2/Exported image 20260724101910-3.png|Useast1a Useast1b Useast1c EC2 EC2 EC2 Hardware 1 ...]]

### Partition

Spreads instances across different partitions within an AZ

- Scales to many instances by placing groups of instances in isolated
  partitions
- Up to 7 partitions per AZ
- Span across multiple AZs in same region

![[Attachments/Cloud/Amazon EC2/Exported image 20260724101912-4.png|useast1a useast1b EC2 EC2 EC2 EC2 EC2 EC2 EC2 EC2 ...]]

### Precision Time

Places supported instances on hardware with direct access to high-precision
time sources. It is a specialized placement strategy with instance-type and
Region constraints.

## Nitro Systems

Next-gen EC2 platform with hypervisor offloading

- Delivers near bare-metal performance with enhanced security
- For high performance workloads requiring maximum compute efficiency
- Network and storage offload capabilities and maximum bandwidth depend on the
  Nitro generation and instance type; current families can exceed 100 Gbit/s

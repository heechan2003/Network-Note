---
type: concept
domain: cloud
status: reviewed
aliases:
  - Migration
sources:
  - https://docs.aws.amazon.com/dms/latest/userguide/Welcome.html
  - https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Serverless.html
  - https://docs.aws.amazon.com/dms/latest/userguide/CHAP_SchemaConversion.html
  - https://docs.aws.amazon.com/dms/latest/userguide/CHAP_GettingStarted.SCT.html
  - https://docs.aws.amazon.com/mgn/latest/ug/what-is-mgn.html
  - https://docs.aws.amazon.com/application-discovery/latest/userguide/application-discovery-service-availability-change.html
  - https://docs.aws.amazon.com/migrationhub/latest/ug/whatishub.html
  - https://docs.aws.amazon.com/evs/latest/userguide/what-is-evs.html
  - https://www.broadcom.com/blog/vmware-cloud-on-aws-here-today-here-tomorrow
  - https://docs.aws.amazon.com/vm-import/latest/userguide/what-is-vmimport.html
---

# AWS Migration Services

## AWS Database Migration Service (DMS)

AWS DMS migrates data among supported relational databases, data warehouses,
NoSQL databases, and other data stores.

- A task can perform a one-time full load, replicate ongoing changes with
  change data capture (CDC), or combine both.
- A supported source can generally remain online during migration, but CDC
  prerequisites, source impact, endpoint limitations, validation, and final
  cutover still require planning.
- DMS Standard runs replication software on a provisioned replication
  instance. DMS Serverless automatically provisions and scales replication
  capacity within configured limits.
- Multi-AZ improves replication-resource availability. It does not eliminate
  application cutover or guarantee zero downtime.

![[Attachments/Cloud/AWS Migration Services/Exported image 20260724102408-0.png|Source DB EC2 instance Running DMS Target DB]]

## DMS Schema Conversion

DMS Schema Conversion assesses and converts supported database schemas and
code objects for a different target engine. It converts schema, not data; DMS
data migration moves the records.

- AWS recommends DMS Schema Conversion for new work.
- The downloadable AWS Schema Conversion Tool (AWS SCT) is the legacy
  alternative.
- Not every object can be converted automatically. Review the assessment and
  manually address action items before applying the result.

![[Attachments/Cloud/AWS Migration Services/Exported image 20260724102410-1.png|Oracle MySQL Source DB DMS SCT Target DB different...]]

## AWS Transform MGN

AWS Application Migration Service was renamed **AWS Transform MGN**. MGN is an
automated rehost service for physical, virtual, and cloud servers.

- It continuously replicates source-server disks into a staging area in the
  customer's AWS account.
- Tests and cutover launch converted EC2 instances. Application validation,
  dependency handling, traffic switching, and final cutover remain part of the
  migration plan.
- It is the successor to CloudEndure Migration.

![[Attachments/Cloud/AWS Migration Services/Exported image 20260724102411-2.png|Corporate Data Center Any cloud aws AWS Cloud Appl...]]

## AWS Application Discovery Service

Application Discovery Service collects configuration, utilization, process,
and dependency information for migration assessment.

- It closed to new customers on November 7, 2025. Existing customers can finish
  ongoing projects.
- AWS recommends AWS Transform for new discovery and assessment projects.

## AWS Migration Hub

Migration Hub provides a home-Region view for discovering servers, planning
migrations, grouping resources into applications, and tracking migration
status.

- Migration execution still occurs in connected tools such as DMS and MGN.

## VMware Workloads

**Amazon Elastic VMware Service (Amazon EVS)** deploys VMware Cloud Foundation
on EC2 bare-metal instances inside a customer VPC. It supports migrating
VMware-based workloads without changing the guest workload, while the customer
or a partner manages the VMware environment.

**VMware Cloud on AWS** is a separate Broadcom offering. Since April 30, 2024,
AWS and its channel partners no longer sell it directly; purchasing and
renewals are handled through Broadcom or an authorized Broadcom reseller.

![[Attachments/Cloud/AWS Migration Services/Exported image 20260724102413-3.png|Customer Data Center aws AWS Cloud AWS Services VM...]]

## VM Import/Export

VM Import/Export can import supported VM images as AMIs or stopped EC2
instances, import disks as EBS snapshots, and export eligible previously
imported VMs. Supported operating systems, image formats, licenses, drivers,
and export eligibility are constrained, so validate them before choosing this
workflow.

### Workflow

VMware VM
↓
VM Import
↓
AMI
↓
EC2

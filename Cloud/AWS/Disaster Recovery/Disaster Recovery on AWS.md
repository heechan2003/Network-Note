---
type: concept
domain: cloud
status: reviewed
aliases:
  - Data Recovery
  - Disaster Recovery
sources:
  - https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html
  - https://docs.aws.amazon.com/drs/latest/userguide/what-is-drs.html
  - https://docs.aws.amazon.com/drs/latest/userguide/best_practices_drs.html
---

# Disaster Recovery on AWS

Disaster recovery (DR) restores a workload after an event exceeds its normal
high-availability design. RPO and RTO are business objectives, not guarantees;
architecture, automation, dependencies, data replication, and tested runbooks
determine whether a workload can meet them.

![[Attachments/Cloud/Disaster Recovery on AWS/Exported image 20260724102345-0.png|Data loss Downtime RPO Disaster RTO]]

## RPO (Recovery Point Objective)

RPO is the maximum acceptable amount of data loss, measured as time before the
disruption.

- A 24-hour RPO permits recovery from data as much as 24 hours old.
- A seconds-level RPO requires much more frequent or continuous protection.

## RTO (Recovery Time Objective)

RTO is the maximum acceptable time to restore the workload's required business
function after a disruption.

- A longer RTO may permit a slower restore-and-redeploy process.
- A short RTO requires pre-provisioning, automation, rehearsed failover, and
  attention to every dependency.

## DR Strategy

### Backup & Restore

Back up data, code, configuration, and machine images, then redeploy
infrastructure and restore data in the recovery location after an event.

- This generally has the lowest steady-state recovery cost and the longest
  recovery time of the four strategies.
- Backup frequency limits the achievable RPO; restore and redeployment time
  influence RTO.
- Cross-Region backups or copies are needed when the recovery scope includes a
  Region failure.

![[Attachments/Cloud/Disaster Recovery on AWS/Exported image 20260724102350-1.png|Corporate data aws AWS Cloud aws AWS Cloud center ...]]

### Pilot Light

Keep the core data and critical components ready in the recovery Region while
most application capacity remains off.

- During recovery, provision the remaining infrastructure, scale capacity, and
  redirect traffic.
- It can achieve shorter RTO and RPO than backup and restore when correctly
  automated and tested.

![[Attachments/Cloud/Disaster Recovery on AWS/Exported image 20260724102351-2.png|53 Corporate data aws AWS Cloud center Route 53 EC...]]

### Warm Standby

Run a complete but reduced-capacity copy of the workload in the recovery
Region.

- Recovery scales the standby and redirects traffic.
- It costs more than pilot light but can reduce recovery time because the whole
  application stack is already operating.

![[Attachments/Cloud/Disaster Recovery on AWS/Exported image 20260724102353-3.png|Corporate data aws center 53 AWS Cloud Reverse Rou...]]

### Multi-Site Active/Active

Run the workload in two or more active locations and serve production traffic
from each.

- This is generally the highest-cost and most complex strategy and can target
  the shortest RTO.
- It does not guarantee zero downtime or zero data loss. DNS caching, health
  detection, traffic-routing behavior, asynchronous replication, data
  conflicts, capacity, and external dependencies still matter.

![[Attachments/Cloud/Disaster Recovery on AWS/Exported image 20260724102354-4.png|Corporate data aws center active 53 active AWS Clo...]]

## AWS Elastic Disaster Recovery (DRS)

AWS DRS continuously replicates supported physical, virtual, and cloud servers
at block level into a low-cost staging area in a selected AWS Region.

- Install the AWS Replication Agent on each supported source server.
- Launch recovery instances from the latest or a previous point-in-time state
  for drills or recovery.
- DRS launches and converts servers, but failover traffic redirection,
  application dependencies, validation, and runbooks remain the customer's
  responsibility.
- Regular non-disruptive drills are necessary; successful replication alone
  does not prove the application can recover.

![[Attachments/Cloud/Disaster Recovery on AWS/Exported image 20260724102356-5.png|Corporate Data Center Any cloud aws AWS Cloud Elas...]]

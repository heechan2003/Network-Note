---
type: concept
domain: cloud
status: reviewed
aliases:
  - ASG
  - Auto Scaling Group
---

# Amazon EC2 Auto Scaling

![[Attachments/Cloud/Amazon EC2 Auto Scaling/Exported image 20260724101952-0.png|Auto Scaling Group EC2 EC2 EC2 EC2 EC2 EC2 EC2 Ins...]]

## Goals

- Scale out: Add EC2 instances
- Scale in: Remove EC2 instances
    - Maintain balance between AZs
    - The selected termination policy considers Availability Zone balance,
      launch template/configuration, billing granularity, and other criteria;
      it is not simply “always terminate the oldest template”
- Minimum and Maximum running EC2 instances
- Automatically register new instances to load balancer
- Re-create an EC2 instance in case a previous one is terminated

![[Attachments/Cloud/Amazon EC2 Auto Scaling/Exported image 20260724101953-1.png|Users Elastic Load Balancer ELB can check the heal...]]

## Launch Template

![[Attachments/Cloud/Amazon EC2 Auto Scaling/Exported image 20260724101958-2.png|ASG Launch Template AMI Instance EBS Volumes Type ...]]

+ Min Size / Max Size / Initial Capacity / Scaling policies


## Auto Scaling

EC2 Auto Scaling can react to CloudWatch alarms and target-tracking policies,
scheduled actions, predictive scaling, health replacement, and capacity
rebalancing.

- Alarm monitors a metric, scale based on alarm

![[Attachments/Cloud/Amazon EC2 Auto Scaling/Exported image 20260724102001-3.png|O Auto Scaling Group trigger Scaling EC2 EC2 EC2 E...]]

## Scaling Cooldown

The group default cooldown is 300 seconds and primarily applies to simple
scaling policies. It prevents a policy from repeatedly acting on stale capacity
effects; it does not universally prohibit health replacement, scheduled
actions, or every other launch/termination. Target tracking and step scaling
use instance warmup behavior differently.

![[Attachments/Cloud/Amazon EC2 Auto Scaling/Exported image 20260724102002-4.png|Scaling Action Occurs Launch or No Default Teminat...]]

## Scaling Policies

### Dynamic Scaling

- Target Tracking Scaling: on specific metric e.g. (Average ASG CPU around 40%)
- Simple scaling makes one adjustment per alarm and waits for cooldown; step
  scaling chooses an adjustment based on breach magnitude. Target tracking is
  usually simpler, but “performance” depends on metric quality, warmup, and
  workload behavior

### Scheduled Scaling

Anticipate scaling based on known usage pattern

### Predictive Scaling

Use Machine Learning to forecast demand

### Metrics

CPUUtilization: Average CPU utilization across instances
`ALBRequestCountPerTarget`: Target-tracking metric that scales toward a desired
average request count per target
Average Network in/out
Any custom metric

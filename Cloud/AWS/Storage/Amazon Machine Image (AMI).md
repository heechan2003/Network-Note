---
type: concept
domain: cloud
status: reviewed
aliases:
  - AMI
sources:
  - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/creating-an-ami-ebs.html
  - https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/CopyingAMIs.html
---

# Amazon Machine Image (AMI)

An AMI is a Region-specific template used to launch EC2 instances. It includes
launch permissions, block-device mappings, and the information needed for the
root volume.

- A custom AMI can package an operating system, applications, configuration,
  and monitoring software to make launches repeatable and faster.
- Copy an AMI to another Region before launching it there. AMIs can also be
  shared with specific accounts, subject to permissions on their backing
  snapshots and KMS keys.

## EC2 Instance Launch Options

- AWS-owned or other trusted public AMIs
- Private or shared custom AMIs
- AWS Marketplace AMIs from third-party publishers

## AMI Process

- Start an EC2 instance and customize
- Create the AMI; for an EBS-backed instance, EC2 reboots the instance by
  default so snapshots are taken while data is at rest.
- The no-reboot option avoids downtime but can produce crash-consistent rather
  than application-consistent snapshots unless the workload is quiesced first.
- AMI creation produces snapshots for the included EBS volumes.
- Launch instances from the new AMI.

![[Attachments/Cloud/Amazon Machine Image (AMI)/Exported image 20260724102750-0.png|Custom AMI USEAST1A Launch USEAST1B Create AMI fro...]]

## Golden AMI

A golden AMI is an approved, maintained baseline image containing the operating
system, dependencies, security configuration, and often standard agents. Patch,
scan, test, and replace golden AMIs regularly rather than treating them as
permanent images.

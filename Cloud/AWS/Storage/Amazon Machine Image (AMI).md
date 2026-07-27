---
type: concept
domain: cloud
status: imported
aliases:
  - AMI
---

# Amazon Machine Image (AMI)

Customization of an EC2 Instance

- add own software, configuration, operating system, monitoring
- Faster boot / configuration time, all software pre-packaged
- Built for specific region
 
## EC2 Instance Launch Options

- Public AMI: AWS provided
- own AMI
- AWS marketplace AMI: Sold by other people
 
## AMI Process

- Start an EC2 instance and customize
- Stop Instance for data integrity
- Build AMI - also creates EBS snaptshot
- Launch instances from other AMIs

![[Attachments/Cloud/Amazon Machine Image (AMI)/Exported image 20260724102750-0.png|Custom AMI USEAST1A Launch USEAST1B Create AMI fro...]]  

## Golden AMI

Install applications, OS dependencies and launch EC2 instances from the Golden AMI
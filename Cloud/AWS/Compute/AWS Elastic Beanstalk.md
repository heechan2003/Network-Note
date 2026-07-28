---
type: concept
domain: cloud
status: reviewed
aliases:
  - Beanstalk
  - Elastic Beanstalk
---

# AWS Elastic Beanstalk

Managed application deployment service that orchestrates underlying AWS
resources while leaving the customer control over application code and many
environment settings.

- Can handle capacity provisioning, load balancing, scaling, deployment, and
  health monitoring for supported platforms
- The customer remains responsible for application security, supported
  platform versions, data, configuration, and underlying-resource choices

## Components

Application: Collection of Elastic Beanstalk components (environments, versions, configs)
Application Version: an iteration of your application code
Environment: Collection of AWS resources running an application version

- Create multiple environments (dev, test, prod, ...)

![[Attachments/Cloud/AWS Elastic Beanstalk/Exported image 20260724101917-0.png|update version Create Upload Launch Manage Applica...]]

### Tier

![[Attachments/Cloud/AWS Elastic Beanstalk/Exported image 20260724101918-1.png|Web Environment myapp.useast1.elasticbeanstalk.com...]]

## Deployment Modes

![[Attachments/Cloud/AWS Elastic Beanstalk/Exported image 20260724101919-2.png|Single Instance High Availability with Load Balanc...]]

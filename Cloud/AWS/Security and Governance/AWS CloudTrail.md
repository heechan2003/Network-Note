---
type: concept
domain: cloud
status: imported
aliases:
  - CloudTrail
---

# AWS CloudTrail

Provides governance, compliance and audit for AWS Account

- Logs Actions
- CloudTrail is enabled by default
- Intercepts and logs all API calls under the hood

![[Attachments/Cloud/AWS CloudTrail/Exported image 20260724102514-0.png|User DeleteTable API Call Log API call event alert...]]  

## Events

Events stored for 90 days in CloudTrail, To keep beyond the period log them to S3 and use Athena
 
### Management Events

Operations performed on actual infrastructure resources

- Logged by deafult
- e.g creating IAM user, configuring EC2 instance...
 
### Data Events

Resource operations performed within or on top of the resource itself

- Disabled by default
- e.g. Downloading a file into S3 bucket, or AWS Lambda executing its internal code payload
 
### Insights Events

Detect unusual activity in account

- e.g. inaccurate provisioning, server limit, bursts of IAM actions
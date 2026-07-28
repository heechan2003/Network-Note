---
type: concept
domain: cloud
status: imported
aliases:
  - Protections
sources:
  - https://docs.aws.amazon.com/waf/latest/developerguide/waf-chapter.html
  - https://docs.aws.amazon.com/waf/latest/developerguide/fms-chapter.html
  - https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_data-sources.html
  - https://docs.aws.amazon.com/inspector/latest/user/what-is-inspector.html
  - https://docs.aws.amazon.com/securityhub/latest/userguide/what-is-securityhub.html
  - https://docs.aws.amazon.com/macie/latest/user/what-is-macie.html
---

# AWS Security Protection Services

## WAF (Web Application Firewall)

Monitors and filters HTTP/HTTPS requests to supported application resources.

- Web ACLs can allow, block, count, CAPTCHA, or challenge matching Layer 7
  requests.

![[Attachments/Cloud/AWS Security Protection Services/Exported image 20260724102639-0.png|3 useast1 Application Load Balancer Users Global A...]]

### WAF Filter

- IP addresses and geographic origin
- SQL Injection (SQLi)
- Cross-Site Scripting (XSS)
- Rate-based rules for excessive requests
- Managed and custom rule groups

### WAF Deployable Services

- ALB
- API gateway
- CloudFront
- AppSync GraphQL API
- Cognito user pool
- App Runner, Verified Access, and Amplify

## Shield

AWS Shield provides managed DDoS protection.

### Shield Standard

All AWS accounts receive Shield Standard protection against common
network- and transport-layer attacks at no additional charge. Protection
capabilities depend on the AWS resource and architecture.

### Shield Advanced

- Advanced DDoS Detection
- Enhanced detection, mitigation, visibility, and cost-protection features for
  explicitly protected eligible resources
- Access to the AWS DDoS Response Team under the service's engagement
  requirements
- Subscription and data-transfer-related charges apply

## Firewall Manager

Centralized Management of Security Rules across multiple AWS Accounts

- Uses AWS Organizations and a delegated administrator to apply protection
  policies across in-scope accounts and resources.

### Manages

- WAF Rules
- Shield Advanced
- Security Groups
- Network ACLs
- Network Firewall Policies
- Route 53 Resolver DNS Firewall policies

## GuardDuty

Regional threat-detection service that analyzes AWS telemetry and threat
intelligence for suspicious or malicious activity.

- Foundational sources are an independent stream of CloudTrail management
  events, VPC flow-log data, and Route 53 Resolver DNS query data. Existing
  customer trails and flow logs do not need to be enabled for GuardDuty to use
  these sources.
- Optional protection plans add data for S3, EKS, runtime, malware, RDS, and
  Lambda use cases.
- Findings are detections to investigate, not automatic proof or remediation.

![[Attachments/Cloud/AWS Security Protection Services/Exported image 20260724102641-1.png|VPC Flow Logs CloudTrail Logs DNS Logs AWS DNS Gua...]]

## Inspector

Vulnerability-management service that discovers eligible resources and
continuously assesses supported workloads.

![[Attachments/Cloud/AWS Security Protection Services/Exported image 20260724102646-2.png|Lambda SSM Agent Function Amazon O Inspector Amazo...]]

### Scans

- EC2: package vulnerabilities and unintended network exposure, using
  agent-based or eligible agentless scanning
- ECR: enhanced scanning of eligible container images
- Lambda: package vulnerabilities, with optional code scanning
- Code Security: first-party code, dependencies, and infrastructure as code in
  connected repositories

## Detective

Amazon Detective supports investigation and visualization of related security
activity and findings.

- E.g. GuardDuty detects suspicious API calls -\> Detective investigates

Security Camera Alarm
↓
Detective
↓
Figure out what happened

### Services

It builds behavioral graphs from supported sources, including GuardDuty
findings and AWS telemetry. It assists investigation but does not replace log
retention, incident response, or remediation.

## AWS Security Hub CSPM

Aggregates normalized findings and assesses AWS environments against enabled
security standards and controls.

- Ingests findings from services such as GuardDuty, Inspector, and Macie and
  supported third parties.
- Most posture controls depend on AWS Config recording the relevant resources.
- It can automate finding updates and EventBridge responses, but findings still
  require ownership and remediation.

## Amazon Macie

Data-security service that inventories S3 and uses managed and custom data
identifiers to discover sensitive data and generate findings.

- Macie identifies risk; it does not automatically protect, encrypt, or
  remediate every object.

![[Attachments/Cloud/AWS Security Protection Services/Exported image 20260724102647-3.png|analyze notify integrations S3 Buckets Macie Amazo...]]

## AWS Artifact

Self-service portal for AWS compliance reports, certifications, and legal agreements

- Compliance documents

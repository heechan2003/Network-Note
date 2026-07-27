---
type: concept
domain: cloud
status: imported
aliases:
  - Protections
---

# AWS Security Protection Services

## WAF (Web Application Firewall)

Protects web applications from malicious HTTP/HTTPS request

- Filter Layer 7 Web traffic before it reaches app

![[Attachments/Cloud/AWS Security Protection Services/Exported image 20260724102639-0.png|3 useast1 Application Load Balancer Users Global A...]]

### WAF Filter

- IP addr
- SQL Injection (SQLi)
- Cross-Site Scripting (XSS)
- Rate-Based Attack: Clients making excessive request
- Custom Filter

### WAF Deployable Services

- ALB
- API gateway
- CloudFront
- AppSync GraphQL API
- Congnito User Pool
 
## Shield

AWS Shield protect against DDoS Attacks (Managed DDoS protection Service)
 
### Shield Standard

Automatic basic DDoS protection with No extra cost

- CloudFront
- Route 53
- Global Accelerator
- ELB
 
### Shield Advanced

- Advanced DDoS Detection
- Larger attack mitigation
- Detailed Attack visibility
- Access to AWS DDoS response Team (DRT)
 
## Firewall Manager

Centralized Management of Security Rules across multiple AWS Accounts

- Requires AWS Organizations
- Manage WAF, Shield and other security policies across many accounts from one place
 
### Manages

- WAF Rules
- Shield Advanced
- Security Groups
- Network Firewall Policies
 
## GuardDuty

Threat Detection Service that continuously monitors AWS accounts for suspicious activity - Detects threats and malicious behavior in AWS enviornments

- Monitors CloudTrail events, VPC Flow Logs, DNS Logs, EKS audit Logs, S3 Logs

![[Attachments/Cloud/AWS Security Protection Services/Exported image 20260724102641-1.png|VPC Flow Logs CloudTrail Logs DNS Logs AWS DNS Gua...]]  

## Inspector

Automated Vulnerability assessment service - Finds security vulnerabilities in workloads

![[Attachments/Cloud/AWS Security Protection Services/Exported image 20260724102646-2.png|Lambda SSM Agent Function Amazon O Inspector Amazo...]]

### Scans

- EC2: Missing patches, Known CVEs, Vulnerable Software
- Container Images (ECR): Vulnerable Packages
- Lambda Functions: Vulnerable Dependencies
 
## Detective

Detective investigates and visualizes security findings and relationships

- E.g. GuardDuty detects suspicious API calls -\> Detective investigates
 
Security Camera Alarm  
↓  
Detective  
↓  
Figure out what happened
 
### Services

CloudTrail  
VPC Flow logs  
GuardDuty Findings
 
## Security Hub

Aggergating and prioritizing security findings across AWS services and accounts into a dashboard

- Aggergates findings
 
## Amazon Macie

Data security and privacy service that discovers sensitive data - Finds and Protects sensitive data in S3

- Works primarily for S3

![[Attachments/Cloud/AWS Security Protection Services/Exported image 20260724102647-3.png|analyze notify integrations S3 Buckets Macie Amazo...]]  

## AWS Artifact

Self-service portal for AWS compliance reports, certifications, and legal agreements

- Compliance documents
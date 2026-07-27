---
type: concept
domain: cloud
status: imported
aliases:
  - EKS
  - Elastic Kubernetes Service
---

# Amazon Elastic Kubernetes Service (EKS)

AWS managed Kubernetes service

- Used when Kubernetes on-premises or on another cloud and want to migrate to AWS without changing their tooling, config files, or deployment materials

![[Attachments/Cloud/Amazon Elastic Kubernetes Service (EKS)/Exported image 20260724102057-0.png|aws AWS Cloud Availability Zone 1 Availability Zon...]]  

## Architecture

### Control Plane

Managed by AWS, handles Master nodes (brain of Kubernetes) across multiple AZs automatically
 
### Data Plane (Worker nodes)

Managed by you or Fargate, where the container actually runs

- Managed Node Groups: AWS provisions and provisions the EC2 instances
    - EC2 instances still visible in EC2 console
- AWS Fargate: True serverless desgin
 
## EKS Networking

Kubernetes has own networking, AWS bridges using VPC CNI (Container Network Interface)

- Every single pod (Container group) inside EKS gets its own actual private IP address directly from AWS VPC subnet
 
## Security

EKS stores Kubernetes secrets in etcd (Kubernetes internal database) / Not encrypted in EKS by default

- Use KMS to encrypt secrets
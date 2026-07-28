---
type: concept
domain: cloud
status: imported
aliases:
  - ECR
  - Elastic Container Registry
---

# Amazon Elastic Container Registry (ECR)

Managed registry for OCI-compatible container images and related artifacts.

- Services like ECS or EKS can pull them to run apps
- Private and Public Repositories to store images

![[Attachments/Cloud/Amazon Elastic Container Registry (ECR)/Exported image 20260724102051-0.png|ECR Repository Docker Docker Image A Image B pull ...]]

- Access is controlled with IAM and repository policies; image scanning,
  encryption, lifecycle rules, replication, and immutability require deliberate
  configuration

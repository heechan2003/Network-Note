---
type: concept
domain: cloud
status: imported
aliases:
  - EKS
  - Elastic Kubernetes Service
sources:
  - https://docs.aws.amazon.com/eks/latest/userguide/enable-kms.html
---

# Amazon Elastic Kubernetes Service (EKS)

AWS managed Kubernetes service

- Used when Kubernetes on-premises or on another cloud and want to migrate to AWS without changing their tooling, config files, or deployment materials

![[Attachments/Cloud/Amazon Elastic Kubernetes Service (EKS)/Exported image 20260724102057-0.png|aws AWS Cloud Availability Zone 1 Availability Zon...]]

## Architecture

### Control Plane

AWS operates the Kubernetes control plane across multiple Availability Zones.
The customer still manages Kubernetes versions/upgrades, add-ons, access
policy, workloads, and cluster configuration within the supported model.

### Data Plane (Worker nodes)

Managed by you or Fargate, where the container actually runs

- Managed node groups: EKS provisions and manages lifecycle operations for EC2
  worker groups, while the instances remain visible and customer-configurable
    - EC2 instances still visible in EC2 console
- AWS Fargate: AWS manages worker compute for supported pod configurations;
  Kubernetes and workload limits still apply

## EKS Networking

Kubernetes has own networking, AWS bridges using VPC CNI (Container Network Interface)

- With the default Amazon VPC CNI mode, pods receive VPC-routable addresses from
  configured subnets. Alternate CNIs, prefix delegation, IPv6, and network
  policies change addressing and capacity behavior

## Security

Kubernetes API data, including Secrets, is stored in the managed control-plane
data store. Base64 encoding is not encryption.

- EKS clusters running Kubernetes 1.28 or later protect all Kubernetes API data
  with default envelope encryption
- Older clusters can configure KMS envelope encryption for Secrets. Access
  control, in-memory exposure, pod permissions, secret rotation, and external
  secret stores remain separate concerns

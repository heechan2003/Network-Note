---
type: concept
domain: automation
status: reviewed
sources:
  - https://developer.hashicorp.com/terraform/intro
  - https://developer.hashicorp.com/terraform/tutorials/state/resource-drift
  - https://github.com/hashicorp/terraform
---

# Terraform
- Focused on deploying infrastructure resources on various cloud & on-prem platforms
- IaC tool developed by HashiCorp
- Current HashiCorp releases are source-available under the Business Source License 1.1; older releases were published under the Mozilla Public License 2.0
- Uses provider APIs rather than a persistent Terraform agent on each managed resource
- Terraform CLI is written in Go
- Configuration is commonly written in the HashiCorp Configuration Language (HCL), a domain-specific language

![[Attachments/Automation/Terraform/Exported image 20260724140848-5.png|Terraform Core Providers aws A Configuration Files...]]
1. Write: Define the desired state of infrastructure resources in configuration files
2. Plan: Preview proposed create, update, replace, and destroy actions
3. Apply: Execute an approved plan to manage the infrastructure resources
 
## Infrastructure Provisioning
Creates, updates, replaces, and deletes infrastructure resources such as compute, storage, networking, DNS, and software-as-a-service configuration.
- Terraform supports both in-place updates and replacement, depending on the provider and resource attribute
- Changes made outside Terraform can cause drift / normal plan refreshes remote state and can propose actions to reconcile that drift

## Declarative Approach
Define the desired end state
- Providers and Terraform's dependency graph determine the operations needed to move toward the declared state
- Declarative configuration can improve consistency, but plans still require review because they can include destructive actions

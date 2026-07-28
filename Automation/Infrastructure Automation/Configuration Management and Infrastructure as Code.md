---
type: concept
domain: automation
status: imported
aliases:
  - Configuration Management Tool
sources:
  - https://docs.ansible.com/projects/ansible/latest/getting_started/introduction.html
  - https://docs.ansible.com/projects/ansible-core/devel/playbook_guide/playbooks_intro.html
  - https://developer.hashicorp.com/terraform/intro
  - https://developer.hashicorp.com/terraform/tutorials/state/resource-drift
  - https://github.com/hashicorp/terraform
  - https://help.puppet.com/core/current/Content/PuppetCore/Markdown/agent.htm
  - https://docs.chef.io/client/18/
---

# Configuration Management and Infrastructure as Code

## Configuration Drift

Configuration drift is the divergence of a deployed system's actual configuration from its intended or approved state.

- Manual fixes, emergency changes, software updates, and incomplete automation can all introduce drift.
- Version-controlled configuration and regular reconciliation help detect and reduce drift.
 
## Configuration Provisioning

Configuration provisioning is the process used to apply configuration changes to systems or devices.

- Manual changes may be applied one system at a time.
- Automation tools can apply consistent changes across many systems.

![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140838-0.png|hostname hostname interface GigabitEthernet00 Temp...]]

## Infrastructure as Code (IaC)

Infrastructure as code is the practice of provisioning and managing infrastructure through version-controlled, machine-readable definitions rather than only through manual changes.

- It can improve consistency, repeatability, reviewability, and scale, but still requires testing, access control, and drift management.
 ![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140840-1.png|Ansible Puppet Chef Key Files defining actions Pla...]]
![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140841-2.png|Apply configuration changes maintain system state ...]]

## Ansible

- Open-source automation project sponsored and developed by Red Hat and its community
- The control software is primarily implemented in Python; modules can be implemented in other languages.
- Agentless: It normally does not require a persistent Ansible agent on managed nodes.
    - Transports include SSH, PowerShell remoting, network CLI over SSH, NETCONF, and HTTP APIs.
- Common playbook execution is push-style from a control node; `ansible-pull` also supports a pull-style workflow.
 
### Configuration Management

Manages existing infrastructure by installing software and applying configuration settings.

- Most modules compare current and desired state and avoid changes when the desired state is already present, but not every module or playbook is idempotent.
    
- Supports mutable infrastructure, where changes are applied in place, as well as orchestration workflows that replace components.

![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140844-3.png|VM 1 VM 1 Config v1.0 Update in place Config v1.1]]

### Ordered Tasks and Desired State

Playbooks execute tasks in a defined order, while many individual modules declare a desired state.

- Authors control task ordering and conditions.
- Test repeatability because not every command or module is idempotent.
 
### Text Files

Ansible content is commonly stored in YAML files, with Jinja templates and variables where needed.

| File or concept | Purpose |
|---|---|
|Playbooks|Ordered plays and tasks that describe automation|
|Inventory|Managed hosts and groups, together with relevant variables|
|Templates|Jinja templates rendered with variables to create configuration content|
|Variables|Named values used by playbooks, roles, inventories, and templates|
 ![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140846-4.png|Control Node A Inventory Push config to managed AN...]]

## Terraform

- Focused on deploying infrastructure resources on various cloud & on-prem platforms
- IaC tool developed by HashiCorp
- Current HashiCorp releases are source-available under the Business Source License 1.1; older releases were published under the Mozilla Public License 2.0.
- Uses provider APIs rather than a persistent Terraform agent on each managed resource
- Terraform CLI is written in Go.
- Configuration is commonly written in the HashiCorp Configuration Language (HCL), a domain-specific language.

![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140848-5.png|Terraform Core Providers aws A Configuration Files...]]

1. Write: Define the desired state of infrastructure resources in configuration files
2. Plan: Preview proposed create, update, replace, and destroy actions
3. Apply: Execute an approved plan to manage the infrastructure resources
 
### Infrastructure Provisioning

Creates, updates, replaces, and deletes infrastructure resources such as compute, storage, networking, DNS, and software-as-a-service configuration.

- Terraform supports both in-place updates and replacement, depending on the provider and resource attribute.
- Changes made outside Terraform can cause drift. A normal plan refreshes remote state and can propose actions to reconcile that drift.

![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140849-6.png|Destroy old instance VM 1 Config v1.0 Create update...]]

### Declarative Approach

Define the desired end state

- Providers and Terraform's dependency graph determine the operations needed to move toward the declared state.
- Declarative configuration can improve consistency, but plans still require review because they can include destructive actions.
 
## Puppet

- Configuration Management
- Declarative
- Typically agent-based: Puppet agent runs on each managed node.
- The agent requests a catalog from the Puppet primary server and applies it locally.
- Puppet HTTPS traffic uses TCP port 8140 by default.
 
### Text File

| File or concept | Purpose |
|---|---|
|Manifest|Puppet code that declares resources and desired state|
|Template|Generates configuration-file content from data; it does not generate manifests by default|

![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140854-7.png|Puppet Master Devices pull config from Puppet Mast...]]

## Chef

- Configuration Management
- Agent-based: Chef Infra Client runs on each managed node.
- The client synchronizes cookbooks from Chef Infra Server over HTTPS, normally using TCP port 443.
- Recipes are ordered, but their resources describe desired state and are generally designed to converge idempotently.
- Uses a Ruby-based domain-specific language.
 
### Text File

| File or concept | Purpose |
|---|---|
|Resource|Declares the desired state of a system component such as a package, file, or service|
|Recipe|Ordered collection of resources and supporting logic|
|Cookbook|Package of related recipes, attributes, templates, files, and other content|
|Run list|Ordered list of recipes or roles that Chef Infra Client applies to a node|
 ![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140855-8.png|Chef Client server Chef Client storage device Chef...]]

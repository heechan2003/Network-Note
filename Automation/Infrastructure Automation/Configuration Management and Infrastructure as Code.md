---
type: concept
domain: automation
status: imported
aliases:
  - Configuration Management Tool
---

# Configuration Management and Infrastructure as Code

## Configuration Drift

Individual changes made over time, device's configuration to deviate from the standard/correct configurations as defined by company

- Individual engineers make changes to devices (troubleshoot, fix issues, etc) configuration drift away from the standard
- Best to have standard configuration management
 
## Configuration Provisioning

How Configuration changes are applied to devices

- Traditional: Done one by one
- Tools allows configuration on a mass scale

![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140838-0.png|hostname hostname interface GigabitEthernet00 Temp...]]

## Infrastructure as Code (IaC)

### practice of Provisioning and managing infrastructure using machine-readable configuration files instead of manual configuration

- Automates infrastructure deployment and management, ensuring consistency, scalability and repeatability
 ![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140840-1.png|Ansible Puppet Chef Key Files defining actions Pla...]]
![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140841-2.png|Apply configuration changes maintain system state ...]]

## Ansible

- Owned by Redhat
- Written in Python
- Agentless / Doesn't require special software to run on managed devices
    - Uses SSH to connect to devices, make configuration changes, extract information
- Push model: SSH to push configuration and changes to them
 
### Configuration Management

### Manages exsiting infrastructure by installing software, configuring settings

### ensures consistency by applying, enforcing configurations on multiple devices / existing systems

- ### ensures consistency by applying, enforcing configurations on multiple devices / existing systems
    
- Mutable Infrastructure approach: can be modified after deployment / changes made in place

![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140844-3.png|VM 1 VM 1 Config v1.0 Update in place Config v1.1]]

### Procedural Approach

Follows explicit steps and specific order to acheive the desired outcome

- User must define each action / provides greater control
- Ansbile also has partial declarative approach
 
### Text Files

Create several text files after installation / Mostly YAML

|   |   |
|---|---|
|Playbooks|blueprints of automation tasks / logic and actions of tasks for ansible|
|Inventory|List the devices, characteristics (access switch, core switch, WAN router, etc) managed by Ansible|
|Templates|Represent device's configuration file / specific values for variables not provided|
|Variables|List variables and their values|
 ![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140846-4.png|Control Node A Inventory Push config to managed AN...]]

## Terraform

- Focused on deploying infrastructure resources on various cloud & on-prem platforms
- Open-source IaC tool developed by HashiCorp
- push model
- agentless
- Written in Go
- Files are written in HCL (Hashicorp Configuration Language): A DSL(Domain Specific Language)

![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140848-5.png|Terraform Core Providers aws A Configuration Files...]]

1. Write: Define the desired state of infrastructure resources in configuration files
2. Plan: Verify the changes that will be executed before applying
3. Apply: Execute the plan to provision and manage the infrastructure resources
 
### Infrastructure Provisioning

### Creates, modifies, and deletes infrastructure resources such as servers, network infrastructures / build infrastructure from scratch

- Immutable Infrastructure approach: Changes involve replacing previous resource with a new version
- No configuration drift

![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140849-6.png|Destroy old instance VM 1 Config v1.0 Create updat...]]

### Declarative Approach

Define the desired end state

- The tool figures out the steps needed to acheive the goal
- Easier to maintain and ensures consistency across deployment
 
## Puppet

- Configuration Management
- Declarative
- Written in Ruby
- Typically Agent-based: Specific software must be installed on managed device
    - Agentless: proxy agent runs on external host, proxy agent uses SSH to connect to the managed devices
- Puppet server = Pupper Master
- Pull Model: Pull configurations from Puppet master / client use TCP 8140 to communicate with master
 
### Text File

|   |   |
|---|---|
|Manifest|File defines the desired configuration state of a network device|
|Template|Generate Manifests|

![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140854-7.png|Puppet Master Devices pull config from Puppet Mast...]]

## Chef

- Configuration Management
- Procedural
- Written in Ruby
- Agent-based: Software installed on the managed devices
- Pull-model/ TCP 10002 to send configurations to clients
- DSL (Domain-Specific Language) based on Ruby
 
### Text File

|   |   |
|---|---|
|Resource|Ingredients in recipe, configurations managed by chef|
|Recipe|Recipes in a cookbook, Outline the logic and actions of the tasks performed on the resources|
|Cookbook|Set of related recipes grouped together|
|Run-list|Ordered list of recipes that are run to bring a device to desired configuration state|
 ![[Attachments/Automation/Configuration Management and Infrastructure as Code/Exported image 20260724140855-8.png|Chef Client server Chef Client storage device Chef...]]

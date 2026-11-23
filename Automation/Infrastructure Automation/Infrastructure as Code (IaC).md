---
type: concept
domain: automation
status: reviewed
aliases:
  - IaC
  - Configuration Management and Infrastructure as Code
  - Configuration Management
  - Configuration Management Tool
sources:
  - https://help.puppet.com/core/current/Content/PuppetCore/Markdown/agent.htm
  - https://docs.chef.io/client/18/
---

# Infrastructure as Code (IaC)
Infrastructure as code is the practice of provisioning and managing infrastructure through version-controlled, machine-readable definitions rather than only through manual changes.
- It can improve consistency, repeatability, reviewability, and scale, but still requires testing, access control, and drift management.
![[Attachments/Automation/Infrastructure as Code (IaC)/Exported image 20260724140840-1.png|Ansible Puppet Chef Key Files defining actions Pla...]]
![[Attachments/Automation/Infrastructure as Code (IaC)/Exported image 20260724140841-2.png|Apply configuration changes maintain system state ...]]

## Configuration Drift
Configuration drift is the divergence of a deployed system's actual configuration from its intended or approved state
- Manual fixes, emergency changes, software updates, and incomplete automation can all introduce drift
- Version-controlled configuration and regular reconciliation help detect and reduce drift
 
## Configuration Provisioning
Configuration provisioning is the process used to apply configuration changes to systems or devices
- Manual changes may be applied one system at a time
- Automation tools can apply consistent changes across many systems
- Orchestration coordinates these tasks into one workflow
![[Attachments/Automation/Infrastructure as Code (IaC)/Exported image 20260724140838-0.png|hostname hostname interface GigabitEthernet00 Temp...]]

## Mutable and Immutable Infrastructure
Mutable infrastructure: applies changes in place to existing systems.
![[Attachments/Automation/Infrastructure as Code (IaC)/Exported image 20260724140844-3.png|VM 1 VM 1 Config v1.0 Update in place Config v1.1]]

Immutable infrastructure: replaces existing systems with new ones built from the updated definition
![[Attachments/Automation/Infrastructure as Code (IaC)/Exported image 20260724140849-6.png|Destroy old instance VM 1 Config v1.0 Create update...]]

## Tools
Agentless options of agent-based tools: Puppet Bolt and Salt SSH

| Tool                                                          | Agent on Managed Node                          | Delivery Model                                       |
| ------------------------------------------------------------- | ---------------------------------------------- | ---------------------------------------------------- |
| [[Automation/Infrastructure Automation/Ansible\|Ansible]]     | None; connects over SSH, NETCONF, or HTTP APIs | Push from a control node; `ansible-pull` is optional |
| [[Automation/Infrastructure Automation/Terraform\|Terraform]] | None; calls provider APIs                      | Push from the Terraform CLI                          |
| Puppet                                                        | Puppet agent                                   | Agent pulls a catalog from the Puppet primary server |
| Chef                                                          | Chef Infra Client                              | Client pulls cookbooks from Chef Infra Server        |
| SaltStack                                                     | Salt minion                                    | Master sends commands to minions over ZeroMQ         |

### Puppet
- Configuration Management
- Declarative
- Typically agent-based: Puppet agent runs on each managed node
- The agent requests a catalog from the Puppet primary server and applies it locally
- Puppet HTTPS traffic uses TCP port 8140 by default
- Uses its own language (Puppet DSL)
- Puppet Bolt: agentless option with no Puppet server or agents
	- connects over SSH or WinRM and runs tasks immediately
 

| File or concept | Purpose                                                                                        |
| --------------- | ---------------------------------------------------------------------------------------------- |
| Puppet server   | Server functions / stores and compiles configuration                                           |
| Puppet agent    | Client functions / runs on each managed node                                                   |
| Puppet console  | Where users interact with Puppet and create code                                               |
| Module          | Collection of code or files                                                                    |
| Manifest        | Puppet code that declares resources and desired state / deployed to make configuration changes |
| Template        | Generates configuration-file content from data; it does not generate manifests by default      |
![[Attachments/Automation/Infrastructure as Code (IaC)/Exported image 20260724140854-7.png|Puppet Master Devices pull config from Puppet Mast...]]

### Chef
- Configuration Management
- Agent-based: Chef Infra Client runs on each managed node
- The client synchronizes cookbooks from Chef Infra Server over HTTPS, normally using TCP port 443
- Recipes are ordered, but their resources describe desired state and are generally designed to converge idempotently
- Uses a Ruby-based domain-specific language
- Three components: code is written on the Chef workstation, uploaded to the Chef server with `knife upload <cookbook-name>`, and pulled by nodes running the Chef client
 

| File or concept | Purpose |
|---|---|
|Chef server|Server functions / stores cookbooks for nodes|
|Chef client|Client functions / runs on each managed node|
|Workstation|Where users interact with Chef and create code|
|Resource|Declares the desired state of a system component such as a package, file, or service|
|Recipe|Ordered collection of resources and supporting logic|
|Cookbook|Package of related recipes, attributes, templates, files, and other content|
|Run list|Ordered list of recipes or roles that Chef Infra Client applies to a node|
![[Attachments/Automation/Infrastructure as Code (IaC)/Exported image 20260724140855-8.png|Chef Client server Chef Client storage device Chef...]]

### SaltStack
- Configuration management built on Python
- Agent-based: master and minions, comparable to Puppet server and agents
- Uses ZeroMQ messaging to run commands on minions in parallel
- Event-driven: reacts when a node drifts from its desired state


| File or concept | Purpose                                                                                     |
| --------------- | ------------------------------------------------------------------------------------------- |
| Master          | Server functions / sends commands to minions and stores pillar data                         |
| Minion          | Client functions / the salt-minion daemon runs on each managed node                         |
| Salt formula    | States written in YAML or Salt's DSL / designed to work out of the box                      |
| Reactor         | Runs on the master / acts on changes reported by beacons                                    |
| Beacon          | Runs on a minion / reports configuration and resource changes to the reactor                |
| Grains          | System information gathered on minions and reported to the master                           |
| Pillars         | Data stored on the master that only assigned minions can retrieve / used for sensitive data |

**Command Structure**
Target, `module.function`, and arguments / targets are a minion ID, `*` for all minions, or a glob such as `Minion*`
```bash
salt '*' cmd.run 'ls -l /etc'
```

**Salt SSH**
Agentless mode with no minion installed / the remote host needs SSH and Python
- Connection details are stored in a roster file
- Slower than ZeroMQ messaging


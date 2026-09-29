---
type: concept
domain: networking
status: reviewed
aliases:
  - Catalyst Center
  - Cisco DNA Center
  - DNA Center
sources:
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-2-x/user-guide/cisco-catalyst-center-user-guide-3-2-x/b_cisco_catalyst_center_ug_3_1_x_chapter_01110.html
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center-assurance/3-1-x/b_cisco_catalyst_assurance_3_1_x_ug/b_cisco_catalyst_assurance_3_1_x_ug_chapter_010.html
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/3-1-x/user_guide/b_cisco_catalyst_center_user_guide_3_1_x/m_design-the-network-hierarchy.html
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/2-3-7/user_guide/b_cisco_catalyst_center_user_guide_237/m_configure-network-settings.html
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/2-3-7/user_guide/b_cisco_catalyst_center_user_guide_237/b_cisco_dna_center_ug_2_3_7_chapter_0100.html
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/2-3-7/user_guide/b_cisco_catalyst_center_user_guide_237/m_configure-network-profiles.html
---

# Cisco Catalyst Center
SDN controller / Management Plane for SD-Access
- Available in supported appliance and virtual deployment forms
- Southbound management supports protocols such as NETCONF and RESTCONF
- Previously Cisco DNA Center
![[Cisco Catalyst Center-img-20260922-172330.png]]

## Northbound API
API exposes same functions as GUI over [[Automation/Network Programmability/REST API|REST]] with JSON payloads
- Authentication returns a token for subsequent requests
- Integrate with ITSM and Monitoring systems, and script provisioning or inventory tasks

## Onboarding
**Discovery**
Scans the network (CDP or LLDP neighbor discovery) to find devices, a CIDR prefix, or an IP address range
- Iterates through the configured credential sets on each discovered address until one works
- CLI / SNMP credentials are required
- NETCONF / HTTP(S) credentials are optional

**Inventory**
Centralized repository of devices under management
- Discovery hands discovered device list to Inventory
- Devices in Inventory are what Design, Policy, and Provision act on

## Workflow
Work is organized as intent expressed in four stages each feeding the next

### Design
- Network Hierarchy: sites as areas, buildings, and floors
- Network Settings: DHCP, DNS, AAA, and NTP servers, device credentials, IP address pools, and wireless settings
- Image Repository: software images and version per device family
- Network Profiles: LAN, WAN, and wireless settings applied to sites

### Policy
Virtual networks and group-based access policy, expressed as groups of users and devices rather than addresses
- Catalyst center translates policies into configurations for hardware devices
- Identity Service Engine (ISE): Cisco's AAA product to apply policies create through DNA center

### Provision
Provision devices to network and policies applied to devices
- Pushes design, policy, including fabric roles in SD-Access

### Assurance
Monitor entire network: Overview of devices, clients, applications
- Devices feed streaming telemetry, syslog, SNMP, and NetFlow into the Network Data Platform (NDP): Analytics engine that analyzes logging information
- Detected issue raised with probable cause and suggested remediation
- Application Experience Reporting shows application performance per site and per client

**Client 360 / Device 360**
Per-client or per-device detail view reached by searching a user, client, IP address, or MAC address
- Integrations with Active Directory, ISE, ServiceNow, and Infoblox make user context searchable / username resolves to that user's devices
- Gathers device type, OS version, MAC and IPv4 address, VLAN ID, connectivity status, when last seen, and what the device connects through

**Network Time Travel**
Streaming telemetry is recorded: past moment can be replayed
- Answers a report of a problem that has already cleared
	- Traditional network retains nothing to investigate
- Issue list is tied to the timeline: selecting a point in time shows the issues affecting that client then

**Path Trace**
Visual traceroute and diagnostic tool run from the Client 360 view
- Runs once, periodically, or continuously at a chosen refresh interval
- Shows the path as a topology view / Flags an ACL blocking the traffic
	- Expose ACL name
	- Interface and direction it is applied in
	- Result (Permit / Deny)

## AI-Powered Workflow
Machine learning features layered on top of Assurance / Availability and licensing vary by Catalyst Center and device release
- AI assistant answers questions, builds queries in natural language
- Predictive insight highlights trends likely to become problems

### AI Network Analytics
Cloud-based machine learning builds a baseline for the specific network and each site then raises issues against baseline
- Surfaces insights and recommendations for optimizing network performance

**Operation**
1. Baselines adapt as the devices, users, and applications change
2. Network event data is deidentified in Catalyst Center
3. Sent over a secure encrypted channel to the Cisco AI Network Analytics cloud
4. Raises anomalies against that baseline rather than against static thresholds

### Machine Reasoning Engine
Runs knowledge-base workflows that support root-cause analysis and guided troubleshooting when network issues arise
- Can recommend corrective actions or guide an operator through supported workflows

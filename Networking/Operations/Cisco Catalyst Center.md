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
---

# Cisco Catalyst Center
SDN controller / Management Plane for SD-Access
- Available in supported appliance and virtual deployment forms
- Southbound management supports protocols such as NETCONF and RESTCONF
- Previously Cisco DNA Center
![[Cisco Catalyst Center-img-20260922-172330.png]]

**Northbound API**
API exposes same functions as GUI over REST with JSON payloads
- Authentication returns a token for subsequent requests
- Integrate with ITSM and Monitoring systems, and script provisioning or inventory tasks

## Workflow
Work is organized as intent expressed in four stages each feeding the next

### Design
- Build network hierarchy: sites, buildings, etc
- IP Address Management: network, subnet addresses
- Network Settings: Configure DHCP, DNS, SNMP, Syslog servers, QoS, wireless
- Image repository: Mange IOS/IOS XE images of devices

### Policy
Virtual networks and group-based access policy, expressed as groups of users and devices rather than addresses
- Catalyst center translates policies into configurations for hardware devices
- Identity Service Engine (ISE): Cisco's AAA product to apply policies create through DNA center

### Provision
Provision devices to network and policies applied to devices
- Pushes design, policy, including fabric roles in SD-Access

### Assurance
Monitor entire network: Overview of devices, clients, applications
- collects device and client telemetry and turns it into health rather than raw counters
- Devices feed streaming telemetry, syslog, SNMP, and NetFlow into the Network Data Platform (NDP): Analytics engine that analyzes logging information
- Detected issue raised with probable cause and suggested remediation
- Application experience reporting shows application performance per site and per client

## AI-Powered Workflow
New releases add ML workflows / Features vary by release
- AI assistant answers questions, builds queries in natural language
- baselining learns normal behavior per site on device / Anomalies flagged against that rather than static thresholds
- Predictive insight highlights trends likely to become problems
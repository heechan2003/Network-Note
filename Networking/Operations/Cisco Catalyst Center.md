---
type: concept
domain: networking
status: reviewed
aliases:
  - Catalyst Center
  - Cisco DNA Center
  - DNA Center
sources:
  - https://www.cisco.com/c/en/us/support/cloud-systems-management/dna-center/products-user-guide-list.html
  - https://developer.cisco.com/docs/catalyst-center/
  - https://developer.cisco.com/docs/dna-center/swim/
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/2-3-7/admin_guide/b_cisco_catalyst_center_admin_guide_237/b_cisco_dna_center_admin_guide_2_3_7_chapter_010.html
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/2-3-7/user_guide/b_cisco_catalyst_center_user_guide_237/b_cisco_dna_center_ug_2_3_7_chapter_01000.html
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/Catalyst-Center-Platform-Documentation/3-3-x/user-guide/cisco-catalyst-center-platform-ug-3-3-x/b-dnac-platform-ug-3-3-x-chapter-01.html
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/dna-center-platform/2-2-1-0/user_guide/b_dnac_platform_ug_2_2_1/b_dnac_platform_ug_2_2_1_chapter_01.html
  - https://www.cisco.com/c/en/us/td/docs/cloud-systems-management/network-automation-and-management/catalyst-center/2-3-7/release_notes/b_cisco_catalyst_center_237_release_notes.html
---

# Cisco Catalyst Center
SDN controller / Management Plane for SD-Access
- Available in supported appliance and virtual deployment forms
- Southbound management supports protocols such as NETCONF and RESTCONF
- Previously Cisco DNA Center
![[Cisco Catalyst Center-img-20260922-172330.png]]

## Platform APIs

| Direction  | API                      | Purpose                                                                     |
| ---------- | ------------------------ | --------------------------------------------------------------------------- |
| Northbound | Intent API               | Same functions as the GUI for external apps and scripts                     |
| Westbound  | Integration API          | Integrates third-party IT systems such as ITSM and IPAM                     |
| Southbound | Multivendor SDK          | Device packages that let Catalyst Center manage non-Cisco devices           |
| Eastbound  | Events and Notifications | Pushes events such as Assurance issues to external systems through webhooks |

**Westbound API**
ITSM (IT Service Management) platform: tracks incidents and approves changes across IT teams / Assurance issues open pre-filled incidents automatically

**Northbound API**
Northbound calls use [[Automation/Network Programmability/REST API|REST]] over HTTPS with JSON payloads, in two path families
- System `/dna/system/api/v1/...`: platform functions such as authentication
- Intent `/dna/intent/api/v1/...`: network functions such as inventory, sites, and provisioning

### Authentication
Token-based: log in once then send the token with every call
1. POST to `/dna/system/api/v1/auth/token` with Basic authentication: Base64 `username:password` in the `Authorization` header
2. 200 OK returns the token in the `"Token"` key of the JSON body
3. Every later request carries the token in the `X-Auth-Token` header
- Token lifetime is 60 minutes / an expired token returns 401 Unauthorized and the client must request a new one

```http
POST https://<catalyst-center>/dna/system/api/v1/auth/token
Authorization: Basic <base64-credentials>
Content-Type: application/json
```

```json
{
  "Token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

### Device Inventory
GET `/dna/intent/api/v1/network-device` returns the devices in Inventory
- 200 OK with the device list as the array under `"response"`, next to `"version"`
- Each entry is one device: hostname, management IP, platform, software version, reachability, role
- `limit`: records per page, 1 to 500
- `offset`: first record to return, numbered from 1 / `?limit=1&offset=2` returns only the second device

```http
GET https://<catalyst-center>/dna/intent/api/v1/network-device?limit=1&offset=2
X-Auth-Token: <token>
```

```json
{
  "response": [
    {
      "hostname": "c9300-1.example.com",
      "managementIpAddress": "192.0.2.21",
      "platformId": "C9300-48U",
      "softwareType": "IOS-XE",
      "softwareVersion": "17.15.1",
      "reachabilityStatus": "Reachable",
      "role": "ACCESS"
    }
  ],
  "version": "1.0"
}
```

### Asynchronous Requests
Many intent API calls that change state run as background tasks
- 202 Accepted: request accepted but not finished / not a success result yet
	- Poll GET /dna/intent/api/v1/task/_taskId_ until task reports completion or failure
- Body under `"response"` carries a `taskId` and a task-status `url`
- Client polls that task URL to learn whether the task succeeded or failed

## Onboarding
**Discovery**
Scans the network (CDP or LLDP neighbor discovery) to find devices, a CIDR prefix, or an IP address range
- Iterates through the configured credential sets on each discovered address until one works
- CLI / SNMP credentials are required
- NETCONF / HTTP(S) credentials are optional
- Device Controllability (on by default): lets Catalyst Center configure devices itself
	- Discovery: pushes missing SNMP and NETCONF credentials
	- Site assignment: pushes syslog, SNMP trap, NetFlow, IPDT, and telemetry settings

**Plug and Play (PnP)**
Zero-touch day-0 onboarding for new, unconfigured devices
- Device boots with no config, finds Catalyst Center (DHCP option 43 or DNS), and is claimed to a site
- Catalyst Center pushes image and day-0 configuration then adds it to Inventory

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
	- Golden image: the version the organization marks as its standard
	- SWIM (Software Image Management): Intent API that lists, imports, distributes, and activates images
- Network Profiles: LAN, WAN, and wireless settings applied to sites
- CLI Templates (formerly Template Editor / Template Hub): Velocity or Jinja configuration with variables for per-device values / committed templates attach to network profiles and are pushed during provisioning

### Policy
Virtual networks and group-based access policy, expressed as groups of users and devices rather than addresses
- Catalyst center translates policies into configurations for hardware devices
- Group-based policy created here is pushed to [[Cybersecurity/Identity and Access/Authentication Servers#Cisco Identity Services Engine (ISE)|ISE]], which distributes it to network devices

### Provision
Provision devices to network and policies applied to devices
- Pushes design, policy, including fabric roles in SD-Access

### Compliance
Audits devices against intent and flags deviations
- Configuration: deviations from intent
- Hardware / Software: nonstandard images, end-of-life hardware
- Vulnerability: devices affected by high-priority Cisco security advisories
- Runs automatically, on demand, or on a daily schedule

### Assurance
Monitor entire network: dashboard shows health scores for the network, devices, and wired/wireless clients, plus top issues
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
- AI Assistant: natural-language questions
	- requires registering Catalyst Center with Cisco Catalyst Cloud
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
Automates root-cause analysis by running knowledge packs: workflows that encode expert troubleshooting steps
- Can recommend corrective actions or guide an operator through supported workflows

---
type: procedure
domain: networking
status: imported
sources:
  - https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/17-17/config-guide/b_wl_17_17_cg/m_data_dtls.html
---

# Wireless LAN Controller Configuration (Cisco)

This imported procedure and its screenshots describe a legacy Cisco AireOS WLC
workflow, not the current Catalyst 9800 IOS XE interface. Verify commands,
menus, supported security modes, and lifecycle status against the exact
controller model and software release before using it.

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103223-0.png|.100.100.100 WLC1 P Por Port 2 CAPWAP CAPWAP F01 F...]]

- WLC Connected to SW1 via Static LAG
- SW configured as both DHCP, NTP Server
 
## Switch

```text
vlan <vlan-id>
```
 
```text
interface range FastEthernet0/6 - 8
switchport mode access
switchport access vlan <vlan-id>
spanning-tree portfast
```
 
```text
interface range FastEthernet0/1 - 2
channel-group 1 mode on
interface Port-channel1
switchport mode trunk
switchport trunk allowed vlan <vlan-list>
```

Static link aggregation was required by several AireOS controller generations;
do not generalize this requirement to Catalyst 9800 controllers or every WLC.
 
```text
interface vlan <vlan-id>
ip address <address> <mask>
```
 
```text
ip dhcp pool VLAN<vlan-id>
network <network-address> <mask>
default-router <router-address>
option 43 ip <controller-address>
```

DHCP option 43 encoding and discovery behavior depend on the AP and controller
family; validate the required format rather than copying this example blindly.

```text
Required if WLC is not in the same subnet with the APs
```
 
`ntp master` makes a Cisco IOS device serve time derived from its local clock.
Prefer synchronization to reliable upstream sources; do not treat an
unsynchronized router clock as authoritative time.
 
## WLC Initial Setup

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103225-1.png|Welcome to the Cisco Wizard Configuration Tool Use...]]

- Management Interface setup
- LAG: NO by default / must type yes
- DHCP bridging mode: no
- Allow Static IP addr: yes
- RADIUS server: no
 
## CISCO WLC GUI

### CONTROLLER

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103227-2.png|1 2 3 4 5 6 7 8 CISCO CISCO 9 1 Service port 2 Con...]]

**Ports:** WLC physical ports that cables connect to

- **Service Port:** Dedicated Management port / used for out-of-band management / Must connect to switch access port as it only supports one VLAN
- **Distribution System Port**: Standard network ports that connect to DS, used for data traffic / Usually connect to switch trunk ports / can form a LAG
- **Console Port:** Standard console port RJ45, USB
- **Redundancy Port:** Connects to another compatible WLC to form a
  high-availability pair
 
**Interfaces:** WLC Logical Interfaces

- **Management Interface**: Management traffic such as Telnet, SSH, HTTP, HTTPS, RADIUS authentication, NTP, Syslog etc / CAPWAP tunnels are formed
- **Redundancy Management Interface:** Connect and manage standby WLC via active WLC when two WLCs are connected
- **Virtual Interface:** Interface used when communicating with wireless clients to relay DHCP requests, perform web authentication, support mobility management
- **Service Port Interface:** Logical interface bound to the service port
- **Dynamic Interface**: used to map a WLAN to a VLAN
 
// Internal Interface

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103229-3.png|Interfaces Entries 1 3 of 3 New ... Interface Name...]] ![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103230-4.png|Interfaces New Back Apply Interface Name Internal ...]] ![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103232-5.png|Interfaces Edit Back Apply General Information Int...]]

// Guest Interface

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103233-6.png|Interfaces New Back Apply Interface Name Guest VLA...]] ![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103237-7.png|Interfaces Edit Back Apply General Information Int...]]  

### WLAN

// New WLAN

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103239-8.png|WLANS Entries 1 1 of 1 Current Filter None Change ...]] ![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103240-9.png|WLANs New Back Apply Type WLAN Profile Name Guest ...]] ![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103242-10.png|General Security Qos PolicyMapping Advanced Profil...]]

- Enable status for new WLAN

// Configuration

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103243-11.png|WLANS Entries 1 1 of 1 Current Filter None Change ...]]

- Click 1 / WLAN ID

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103244-12.png|WLANs Edit Internal Back Apply General Security Qo...]]

// Layer 2 Security

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103246-13.png|WLANs Edit Internal Back Apply General Security Qo...]]

- The screenshot shows legacy WPA/WPA2 PSK configuration. Prefer WPA3 or an
  appropriate WPA2/WPA3 transition mode when client support permits.
- WPA2 PSKs are 8–63 ASCII characters or exactly 64 hexadecimal characters;
  use a high-entropy secret rather than merely satisfying the minimum length.

// QoS

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103251-14.png|WLANs Edit Internal Back Apply General Security Qo...]]

- Platinum: Voice
- Gold: Video
- Silver: Best Effort
- Bronze: Background
 
### WIRELESS

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103252-15.png|All APs Entries 1 2 of 2 Current Filter None Chang...]]

// AP Operational Modes

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103253-16.png|General Credentials Interfaces High Availability I...]]  

### MANAGEMENT

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103254-17.png|Summary SNMP Protocols v1Disabled v2cEnabled v3Ena...]]  

### SECURITY

// Access Control Lists

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103256-18.png|Access Control Lists New ... Apply Enable Counters...]] ![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103257-19.png|Access Control Lists New Back Apply Access Control...]] ![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103258-20.png|Access Control Lists Edit Back Add New Rule Genera...]] ![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103303-21.png|Access Control Lists Rules New Back Apply Sequence...]]

CPU ACLs restrict traffic addressed to the controller control plane. Prefer
encrypted management protocols such as SSH, HTTPS, and SNMPv3; disable Telnet,
HTTP, and SNMPv1/v2c where they are not explicitly required.

![[Attachments/Networking/Wireless LAN Controller Configuration (Cisco)/Exported image 20260724103304-22.png|CPU Access Control Lists Apply Enable CPU ACL ACL ...]]

![.100.100.100 WLC1 P Por Port 2 CAPWAP CAPWAP F01 F...](Exported%20image%2020260724103223-0.png)

- WLC Connected to SW1 via Static LAG
- SW configured as both DHCP, NTP Server
 
### Switch

// Global Configuration Mode  
vlan vlan-num
 
```
int range f0/6 - f0/8  
// Interface Configuration Mode: f0/6 - f0/8  
sw mode access  
sw access vlan-num  
spanning-tree portfast
```
 
```
int range f0/1 - f0/2  
// Interface Configuration Mode: f0/1 - f0/2  
channel-group 1 mode on / Only static can be used for WLC  
interface port-channel 1  
sw mode trunk  
sw trunk allowed vlan vlan-nums
```
 
```
int vlan vlan-num  
// Interface Configuration Mode: Vlans  
ip add ip-addr netmask
```
 
```
ip dhcp pool VLANvlan-num  
// DHCP Configuration Mode  
network netwrork-addr netmask  
default-router router-addr  
option 43 ip WLC-ip-addr: tells the APs of the IP adress of their WLC
```

```
Required if WLC is not in the same subnet with the APs
```
 
// Global Configuration Mode  
ntp master: configure device as ntp server
 
### WLC Initial Setup

![Welcome to the Cisco Wizard Configuration Tool Use...](Exported%20image%2020260724103225-1.png)

- Management Interface setup
- LAG: NO by default / must type yes
- DHCP bridging mode: no
- Allow Static IP addr: yes
- RADIUS server: no
 
## CISCO WLC GUI

### CONTROLLER

![1 2 3 4 5 6 7 8 CISCO CISCO 9 1 Service port 2 Con...](Exported%20image%2020260724103227-2.png)

**Ports:** WLC physical ports that cables connect to

- **Service Port:** Dedicated Management port / used for out-of-band management / Must connect to switch access port as it only supports one VLAN
- **Distribution System Port**: Standard network ports that connect to DS, used for data traffic / Usually connect to switch trunk ports / can form a LAG
- **Console Port:** Standard console port RJ45, USB
- **Redundancy Port:** Connect to another WLC to form High avaliability pair
 
**Interfaces:** WLC Logical Interfaces

- **Management Interface**: Management traffic such as Telnet, SSH, HTTP, HTTPS, RADIUS authentication, NTP, Syslog etc / CAPWAP tunnels are formed
- **Redundancy Management Interface:** Connect and manage standby WLC via active WLC when two WLCs are connected
- **Virtual Interface:** Interface used when communicating with wireless clients to relay DHCP requests, perform web authentication, support mobility management
- **Service Port Interface:** Service port is used, inteface is bound to it
- **Dynamic Interface**: used to map a WLAN to a VLAN
 
// Internal Interface

![Interfaces Entries 1 3 of 3 New ... Interface Name...](Exported%20image%2020260724103229-3.png) ![Interfaces New Back Apply Interface Name Internal ...](Exported%20image%2020260724103230-4.png) ![Interfaces Edit Back Apply General Information Int...](Exported%20image%2020260724103232-5.png)

// Guest Interface

![Interfaces New Back Apply Interface Name Guest VLA...](Exported%20image%2020260724103233-6.png) ![Interfaces Edit Back Apply General Information Int...](Exported%20image%2020260724103237-7.png)  

### WLAN

// New WLAN

![WLANS Entries 1 1 of 1 Current Filter None Change ...](Exported%20image%2020260724103239-8.png) ![WLANs New Back Apply Type WLAN Profile Name Guest ...](Exported%20image%2020260724103240-9.png) ![General Security Qos PolicyMapping Advanced Profil...](Exported%20image%2020260724103242-10.png)

- Enable status for new WLAN

// Configuration

![WLANS Entries 1 1 of 1 Current Filter None Change ...](Exported%20image%2020260724103243-11.png)

- Click 1 / WLAN ID

![WLANs Edit Internal Back Apply General Security Qo...](Exported%20image%2020260724103244-12.png)

// Layer 2 Security

![WLANs Edit Internal Back Apply General Security Qo...](Exported%20image%2020260724103246-13.png)

- WPA - WPA2, Key Management: PSK used in CCNA
- ASCII with longer than 8 characters

// QoS

![WLANs Edit Internal Back Apply General Security Qo...](Exported%20image%2020260724103251-14.png)

- Platinum: Voice
- Gold: Video
- Silver: Best Effort
- Bronze: Background
 
### WIRELESS

![All APs Entries 1 2 of 2 Current Filter None Chang...](Exported%20image%2020260724103252-15.png)

// AP Operational Modes

![General Credentials Interfaces High Availability I...](Exported%20image%2020260724103253-16.png)  

### MANAGEMENT

![Summary SNMP Protocols v1Disabled v2cEnabled v3Ena...](Exported%20image%2020260724103254-17.png)  

### SECURITY

// Access Control Lists

![Access Control Lists New ... Apply Enable Counters...](Exported%20image%2020260724103256-18.png) ![Access Control Lists New Back Apply Access Control...](Exported%20image%2020260724103257-19.png) ![Access Control Lists Edit Back Add New Rule Genera...](Exported%20image%2020260724103258-20.png) ![Access Control Lists Rules New Back Apply Sequence...](Exported%20image%2020260724103303-21.png)

// CPU Access Control Lists  
Limit access to the CPU of the WLC / Limits devices able to connect to the WLC via Telnet/SSH, HTTP/HTTPS, SNMP info, etc

![CPU Access Control Lists Apply Enable CPU ACL ACL ...](Exported%20image%2020260724103304-22.png)
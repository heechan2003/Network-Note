---
type: concept
domain: networking
status: imported
aliases:
  - Wireless
  - Wireless Link
sources:
  - https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/technical-reference/wireless-rf-reference-guide.html
  - https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/17-17/config-guide/b_wl_17_17_cg/m_data_dtls.html
---

# Wireless Networking

**Hosts:** Laptops, Phones, IoT  
**Base Station / AP:** Connects hosts to the wired network
 
Characteristics

|   |   |
|---|---|
|Attenuation|Signal weakens with distance/objects|
|Interference|Other devices on same frequency causes collision|
|Multipath|Reflections create delays/error|
|SNR|High SNR = lower error rate, higher reliable throughput|
 
## Radio Frequency

Measured in Megahertz or Gigahertz (1 billion cycles per second)

- Channels are frequency allocations defined by IEEE channelization and local
  regulatory rules
- Higher-frequency bands often offer more spectrum and wider channels, but
  frequency alone does not guarantee capacity or performance
 
### Amplitude

### Maximum strength of the electric and magnetic fields
 
### Frequency

### Measures the number of up/down cycles per a given unit of time

- Hertz: Cycles per second
- kHz: 1000 cycles per second
- MHz: 1,000,000 cycles per second
- GHz: 1,000,000,000 cycles per second
- THz: 1,000,000,000,000 cycles per second
 
### Period

### Amount of time of one cycle

![[Attachments/Networking/Wireless Networking/Exported image 20260724103617-0.png|1 SECOND 1 2 3 4 0.25 sec 0.25 sec 0.25 sec 0.25 s...]]  

### Bandwidth

### Amount of frequencies in use, also measured in Hertz

- 2.4GHz, 5GHz, 6GHz

![[Attachments/Networking/Wireless Networking/Exported image 20260724103619-1.jpeg|Amp Bandwidth fu Freq Circuit Globe]]  
![[Attachments/Networking/Wireless Networking/Exported image 20260724103620-2.png|2.4 GHz Spectrum for 802.11 North America 20 MHZ 2...]]

### **Channels:** Devices configure to transmit and receive traffic on one (or more) of the channels

- AP chooses a channel from 802.11 spectrum divided channels
- With 20-MHz operation, channels 1, 6, and 11 form a common non-overlapping
  2.4-GHz plan in many regulatory domains
- Available 5-GHz channels, transmit power, DFS requirements, and usable
  channel count depend on regulatory domain and channel width
 
## Signal Coverage Issue

|   |   |
|---|---|
|Absorption|Wireless signal passes through a material, weakening the original signal|
|Reflection|When a signal bounces off the material, ie. metal|
|Refraction|Wave is bent when entering a medium, ie. glass, water|
|Diffraction|Encounters object and travels around it / blind spot|
|Scattering|Material causes a signal to scatter in all direction|
 
### CSMA/CA (Carrier Sense Multiple Access Collision Avoidance)

Device wait for other devices to stop transmitting before it transmits data itself

- Facilitate Half-duplex connections

![[Attachments/Networking/Wireless Networking/Exported image 20260724103621-3.png|Wait for random period of time Assemble frame NO T...]]  

RTS/CTS used RTS \> CTS \> DATA \> ACK

![[Attachments/Networking/Wireless Networking/Exported image 20260724103623-4.png|Screenshot 20250805 at 5.26.57 PM.png]]  

## Wi-Fi Networks (802.11)

### Standards

![[Attachments/Networking/Wireless Networking/Exported image 20260724103625-5.png|Standard Frequencies Max Data Rate theoretical Alt...]]

The Wi-Fi Alliance certifies interoperability profiles built on IEEE 802.11
standards; certification is not the same as certifying every clause of 802.11.
 
### Service Sets

Groups of wireless network devices, fundamental building block of WiFi network

- Multiple BSSs can connect via a switch/router forming LAN
- **SSID (Service Set Identifier):** Human-readable name which identifies the service set
    - Up to 32 octets, not necessarily 32 human-readable characters
    - Suppressing the SSID in beacons does not provide meaningful security
 
**IBSS (Independent BSS):** Legacy ad hoc network in which stations communicate
directly without an AP.
 
**BSS (Basic Service Set)**: Infrastructure Mode service set, clients connect to each other via an AP

- **BSSID:** Identifies one BSS and is commonly derived from an AP radio MAC;
  one physical AP can advertise several BSSIDs
- BSA (Basic Service Area): Physical area around an AP where its signal is usable

![[Attachments/Networking/Wireless Networking/Exported image 20260724103626-6.png|BSS X SSID Jeremys WiFi BSSID aaaa.aa12.3456]]  

**ESS (Extended Service Set):** Multiple infrastructure BSSs connected through
a distribution system and presented as one logical service.

- Same SSID
- Different BSSID, Channel
- Roaming: A client reassociates from one AP/BSS to another; interruption and
  authentication time depend on client behavior and fast-roaming support
- Design coverage using the application's required RSSI, SNR, data rates,
  capacity, and roaming behavior, validated by a site survey. Percentage
  overlap alone is only a rough planning rule.

![[Attachments/Networking/Wireless Networking/Exported image 20260724103632-7.png|ESS SSID Jeremys WiFi BSSID aaaa.aa56.7890 BSS2 . ...]]  

**MBSS (Mesh Basic Service Set):** APs use wireless links for backhaul as well
as client service. Designs may use dedicated or shared radios.

- Used when it's difficult to run Ethernet connections to every AP
- **RAP (Root Access Point):** At least one AP connected to the wired network
- **MAPs(Mesh Access Point):** All other AP
- Protocol is used to determine routes to each AP
 
### DS (Distribution System)

The logical system that interconnects BSSs; it is commonly Ethernet but need not
be physically wired in every architecture.

- Typically forming ESS
- WLAN-to-VLAN mapping depends on the controller and switching architecture
- Multiple WLANs can map to separate VLANs, and one WLAN can use dynamic
  policy-based segmentation
- Each BSS has a BSSID; one WLAN/SSID can be advertised by many BSSs

![[Attachments/Networking/Wireless Networking/Exported image 20260724103634-8.png|DS SSID Jeremys WiFi BSSID aaaa.aa12.3456 VLAN 10 ...]]  

### Association process

When a wireless device joins a WiFi network, it must associate with an AP
 
**States**

- Not Authenticated, Not associated
- Authenticated, Not associated
- Authenticated and associated: The station has completed basic 802.11
  association, but protected networks can require additional key establishment
  or access control before ordinary data is allowed
 ![[Attachments/Networking/Wireless Networking/Exported image 20260724103638-9.png|Screenshot 20250805 at 6.32.00 PM.png]] ![[Attachments/Networking/Wireless Networking/Exported image 20260724103640-10.png|probe request probe response authentication reques...]]  

### **Message Types**

|   |   |
|---|---|
|Management|Manage the BSS: beacons and probe, authentication, and association requests/responses|
|Control|Coordinate medium access and frame delivery: RTS, CTS, and ACK|
|Data|Carry upper-layer data|
 
### 802.11 Frame Format & Addressing

802.11 frames can use up to four address fields depending on To DS/From DS
bits, mesh use, and frame type; traffic does not always follow a simple
host-to-AP-to-router path.

![[Attachments/Networking/Wireless Networking/Exported image 20260724103642-11.png|2 bytes 2 bytes 6 bytes 6 bytes 6 bytes 2 bytes 6 ...]]

|   |   |
|---|---|
|Frame Control|Message type and subtype|
|Duration / ID|1. The time the channel will be dedicated for transmission of the frame<br>2. Identifier for the Association (connection)|
|Addresses|Up to 4 addresses<br><br>- Destination address: final recipient<br>- Source address: original sender<br>- Receiver address: immediate recipient<br>- Transmitter address: immediate sender|
|Sequence Control|Reassemble fragments and eliminate duplicate frames|
|QoS control|QoS to prioritize certain traffic|
|HT (High Throughput) Control|802.11n / enable high throughput operations|
|FCS (Frame Check Sequence)|Error checking|
 
## AP (Access Point)

### Repeater AP

Extends the range of a BSS by retransmitting traffic between clients and the
upstream AP. Repeating consumes airtime and can reduce throughput.
 
### Workgroup Bridge AP (WBG)

Used to connect wired devices to the wireless network / Support wireless for devices that doesn't support wireless

![[Attachments/Networking/Wireless Networking/Exported image 20260724103645-12.png|PC1 WGB AP SW1]]  

### Autonomous AP

Self contained systems that doesn't rely on a WLC (Wireless LAN controller)

- Configure by Console Cable, Telnet/SSH, HTTP/HTTPS web connection
- IP address for remote management should be configured
- RF parameters manually configured (transmit power, channel, etc
- Security, QoS Configured individually
- VLAN reach depends on the switching and tunneling design; autonomous APs do
  not inherently require every VLAN to span the entire network
- Used in small networks

![[Attachments/Networking/Wireless Networking/Exported image 20260724103646-13.png|Trunk VLAN10 wlan10 VLAN20 wlan 20 VLAN99 manageme...]]  

**Outdoor Bridge AP**: Connect networks over a long distance without a physical cable connecting them / uses specialized antennas that focus signal power to one direction
 
### Lightweight AP

Functions of an AP split between AP and WLC

- Split-MAC architecture
- real-time operation, transmitting/receiving RF traffic
- Encryption/Decryption of traffic sending out beacons/probes
- CAPWAP (Control and Provisioning of Wireless Access Points): Protocol to communicate between lightweight AP and WLC / Two tunnels created to/from WLC's management interface
    - Control tunnel (UDP 5246): Configures and manages APs; protected by DTLS
    - Data tunnel (UDP 5247): Carries centrally switched wireless frames
        - Data DTLS encryption is optional/configurable on supported platforms;
          control-channel DTLS does not imply that all client data is encrypted
- AP switch-port mode depends on architecture. Centrally switched APs often use
  access ports, while local switching, multiple management networks, or other
  designs can require a trunk.

![[Attachments/Networking/Wireless Networking/Exported image 20260724103651-14.png|CAPWAP tunnels CAPWAP tunnels CAPWAP tunnels CAPWA...]]  

**Modes**

|   |   |
|---|---|
|Local|Default Mode where AP offers a BSS for clients to associate with|
|FlexConnect|Can locally switch selected WLAN traffic. Surviving controller loss depends on WLAN authentication, local-switching, and feature configuration.|
|Sniffer|does not offer BSS / Dedicated to capturing 802.11 frames and sending them to a device running software|
|Monitor|Does not offer BSS / dedicated to receiving 802.11 frames to detect rogue devices|
|Rogue-detector|AP does not use the radio / listens to traffic on wired network only, receives list of suspected rogue clients from WLC|
|SE-Connect|Does not offer BSS / Dedicated to RF spectrum analysis on all channels|
|Bridge/Mesh|Connect network segments wirelessly; deployments can use directional antennas or a multi-AP mesh|
|Flex plus Bridge|Bridge/Mesh + Flex Plus Bridge|
 
### WLC (Wireless LAN Controller)

### security/QoS management

- ### security/QoS management
    
- ### Dynamic RF Feature: Adjust signal strength automatically
    
- ### Easy Deployment Process: Centralized client authentication/association/roaming for users and Vlans
    
- Easy Upgrade Process: Controller Image auto deployed to access points
- Can be in the same subnet as an AP or reached through routing and discovery
- Uses certificates and DTLS to authenticate and protect CAPWAP control
- Band Select can influence dual-band clients toward 5 GHz by selectively
  delaying or suppressing some 2.4-GHz responses; the client still chooses
- Cisco's Embedded Wireless Controller on AP is now a legacy product with a
  published end-of-life notice; verify the supported Catalyst 9800 deployment
  model for a new design

### Dynamic RF Feature: Adjust signal strength automatically

### Easy Deployment Process: Centralized client authentication/association/roaming for users and Vlans
 
**WLC Deployment**

|   |   |
|---|---|
|Physical appliance|Dedicated controller hardware; capacity depends on the exact Catalyst 9800 model and license|
|Virtual controller|Catalyst 9800-CL deployed on a supported virtualization or cloud platform; capacity depends on sizing and release|
|Embedded or legacy integrated controller|Controller function integrated into another platform; availability and scale are product specific|
|Mobility Express / EWC on AP|Legacy controller-on-AP product families; consult lifecycle notices before retaining or deploying them|
 
### Cloud-Based AP

Between autonomous AP and split-MAC architecture / Autonomous APs centrally managed in the cloud

- Cisco Meraki (cloud-based wifi solution): Dashboard Configure AP, monitor network, generate reports etc
    - Data traffic not sent to the cloud / Sent directly to wired network like autonomous AP

![[Attachments/Networking/Wireless Networking/Exported image 20260724103652-15.png|CISCO Meraki INTERNET Trunk 3 VLAN10 wlan10 VLAN20...]]  
![[Attachments/Networking/Wireless Networking/Exported image 20260724103654-16.png|UserManagement Data Meraki Cloud Segregation M Mer...]]

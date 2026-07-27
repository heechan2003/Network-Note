---
type: concept
domain: networking
status: imported
aliases:
  - Wireless
  - Wireless Link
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

- Channels: Groups of frequencies, numbered by IEEE
- Higher the frequency, easier to find wide channels with bigger bandwidth
 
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
- 2.4 GHz:Recommended Channels 1, 6, 11
- 5 GHz: Consists of non-overlapping channels / up to 23 non overlapping channels
 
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

Wi-Fi Alliance: Tests and certifies equipment for 802.11 standard compliance interoperability with other devcies
 
### Service Sets

Groups of wireless network devices, fundamental building block of WiFi network

- Multiple BSSs can connect via a switch/router forming LAN
- **SSID (Service Set Identifier):** Human-readable name which identifies the service set
    - At most 32 characters long / can be hidden or broadcast(default) in a WLAN
 
**IBSS (Independent BSS)**: ad hoc network, wireless network in which two or more wireless devices are connected diretly without an AP / not scalable
 
**BSS (Basic Service Set)**: Infrastructure Mode service set, clients connect to each other via an AP

- **BSSID (Basic SSID)**: uniquely identify AP
- BSA (Basic Service Area): Physical area around an AP where its signal is useable

![[Attachments/Networking/Wireless Networking/Exported image 20260724103626-6.png|BSS X SSID Jeremys WiFi BSSID aaaa.aa12.3456]]  

**ESS (Extended Service Set**): Infrastructure Mode service set, Multiple Wireless Cells from different APs linked together to provide larger coverage area. Creates larger wireless LANs beyond range of single AP

- Same SSID
- Different BSSID, Channel
- Roaming: Clients connect between APs without reconnection
- BSA must overlap 10 ~ 15 %

![[Attachments/Networking/Wireless Networking/Exported image 20260724103632-7.png|ESS SSID Jeremys WiFi BSSID aaaa.aa56.7890 BSS2 . ...]]  

**MBSS (Mesh Basic Service Set):** Uses two radios; one to provide BSS to clients, one to form backhaul network: bridge traffic from AP to AP

- Used when it's difficult to run Ethernet connections to every AP
- **RAP (Root Access Point)**: At lease one AP connected to the wired network
- **MAPs(Mesh Access Point):** All other AP
- Protocol is used to determine routes to each AP
 
### DS (Distribution System)

Upstream wired network linkage that connects different BSS and wireless cells to the rest of the network

- Typically forming ESS
- Each wireless BSS or ESS is mapped to a VLAN in the wired network
- Multiple WLAN mapped to seperate VLAN connected via a trunk
- WLAN uses unique BSSID

![[Attachments/Networking/Wireless Networking/Exported image 20260724103634-8.png|DS SSID Jeremys WiFi BSSID aaaa.aa12.3456 VLAN 10 ...]]  

### Association process

When a wireless device joins a WiFi network, it must associate with an AP
 
**States**

- Not Authenticated, Not associated
- Authenticated, Not associated
- Athenticated and Associated: Only state able to send traffic to AP
 ![[Attachments/Networking/Wireless Networking/Exported image 20260724103638-9.png|Screenshot 20250805 at 6.32.00 PM.png]] ![[Attachments/Networking/Wireless Networking/Exported image 20260724103640-10.png|probe request probe response authentication reques...]]  

### **Message Types**

|   |   |
|---|---|
|Management|Manage the BSS￼Beacon, (Probe , Authentication, Association) Requests / Responses|
|Control|Control Access to medium, assists with delivery of management and data frames￼RTS, CTS, ACK|
|Data|Actual Data packet messages|
 
### 802.11 Frame Format & Addressing

WiFi frames go from host \> AP \> router, 802.11 frames need to be included

![[Attachments/Networking/Wireless Networking/Exported image 20260724103642-11.png|2 bytes 2 bytes 6 bytes 6 bytes 6 bytes 2 bytes 6 ...]]

|   |   |
|---|---|
|Frame Control|Message type and subtype|
|Duration / ID|1. The time the channel will be dedicated for transmission of the frame<br>2. Identifier for the Association (connection)|
|Addresses|Up to 4 addresses<br><br>- Dest Addr: Final Recipient<br>- Source ADdr: Original Sender<br>- Receiver Addr: Immediate Recipient<br>- Transmitter Addr: Immediate Sender|
|Sequence Control|Reassemble fragments and eliminate duplicate frames|
|QoS control|QoS to prioritize certain traffic|
|HT (High Throughput) Control|802.11n / enable high throughput operations|
|FCS (Frame Check Sequence)|Error checking|
 
## AP (Access Point)

### Repeater AP

Extend range of a BSS / retransmit any singal received from the AP
 
### Workgroup Bridge AP (WBG)

Used to connect wired devices to the wireless network / Support wireless for devices that doesn't support wireless

![[Attachments/Networking/Wireless Networking/Exported image 20260724103645-12.png|PC1 WGB AP SW1]]  

### Autonomous AP

Self contained systems that doesn't rely on a WLC (Wireless LAN controller)

- Configure by Console Cable, Telnet/SSH, HTTP/HTTPS web connection
- IP address for remote management should be configured
- RF parameters manually configured (transmit power, channel, etc
- Security, QoS Configured individually
- VLAN stretch across the entire network
- Used in small networks

![[Attachments/Networking/Wireless Networking/Exported image 20260724103646-13.png|Trunk VLAN10 wlan10 VLAN20 wlan 20 VLAN99 manageme...]]  

**Outdoor Bridge AP**: Connect networks over a long distance without a physical cable connecting them / uses specialized antennas that focus signal power to one direction
 
### Lightweight AP

Functions of an AP split between AP and WLC

- Split-MAC architecture
- real-time operation, transmitting/receiving RF traffic
- Encryption/Decryption of traffic sending out beacons/probes
- CAPWAP (Control and Provisioning of Wireless Access Points): Protocol to communicate between lightweight AP and WLC / Two tunnels created to/from WLC's management interface
    - Control Tunnel (UDP 5246): cofigure APs, Control/Manage operations, encrypted by default
    - Data Tunnel (UDP 5247): all traffic from wireless client sent through tunnel to WLC
        - DTLS (Datagram Transport Layer Security) to encrypt
- APs connect to switch access ports, not trunk

![[Attachments/Networking/Wireless Networking/Exported image 20260724103651-14.png|CAPWAP tunnels CAPWAP tunnels CAPWAP tunnels CAPWA...]]  

**Modes**

|   |   |
|---|---|
|Local|Default Mode where AP offers a BSS for clients to associate with|
|FlexConnect|Offers BSS, Allows AP to locally switch traffic between the wired and wireless networks if WLC go down|
|Sniffer|does not offer BSS / Dedicated to capturing 802.11 frames and sending them to a device running software|
|Monitor|Does not offer BSS / dedicated to receiving 802.11 frames to detect rogue devices|
|Rogue-detector|AP does not use the radio / listens to traffic on wired network only, receives list of suspected rogue clients from WLC|
|SE-Connect|Does not offer BSS / Dedicated to RF spectrum analysis on all channels|
|Bridge￼/Mesh|Connect networks over a long distance without a physical cable connecting them / uses specialized antennas that focus signal power to one direction / Forms mesh connection|
|Flex plus Bridge|Bridge/Mesh + Flex Plus Bridge|
 
### WLC (Wireless LAN Controller)

### security/QoS management

- ### security/QoS management
    
- ### Dynamic RF Feature: Adjust signal strength automatically
    
- ### Easy Deployment Process: Centralized client authentication/association/roaming for users and Vlans
    
- Easy Upgrade Process: Controller Image auto deployed to access points
- Can be located in same subnet as AP or different
- Uses digital certificats with authentication between APs
- Band Select: AP ignores client's request on 2.4Ghz frequency, forces client to try 5Ghz
- EWC (Embedded Wireless Controller): Small scale WLC that exists as code

### Dynamic RF Feature: Adjust signal strength automatically

### Easy Deployment Process: Centralized client authentication/association/roaming for users and Vlans
 
**WLC Deployment**

|   |   |
|---|---|
|Unified|WLC is a hardware appliance in a central location of the network￼Up to 6000 APs<br><br>- Cisco Unified Wifi network analyzes client load / background noise and dynamically assigns a channel|
|Cloud-based|WLC is a running VM on a server / private cloud in data center￼Up to 3000 APs|
|Embedded|WLC is integrated within a switch￼Up to 200 APs|
|Mobility Express|WLC is integrated within a AP￼Up to 100 APs|
 
### Cloud-Based AP

Between autonomous AP and split-MAC architecture / Autonomous APs centrally managed in the cloud

- Cisco Meraki (cloud-based wifi solution): Dashboard Configure AP, monitor network, generate reports etc
    - Data traffic not sent to the cloud / Sent directly to wired network like autonomous AP

![[Attachments/Networking/Wireless Networking/Exported image 20260724103652-15.png|CISCO Meraki INTERNET Trunk 3 VLAN10 wlan10 VLAN20...]]  
![[Attachments/Networking/Wireless Networking/Exported image 20260724103654-16.png|UserManagement Data Meraki Cloud Segregation M Mer...]]

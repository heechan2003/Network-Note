---
type: concept
domain: networking
status: imported
aliases:
  - WAN
  - Wide Area Network
---

# Wide Area Network (WAN)

Network that extends over a large geographic area  
Connect geographically separate LANs

- Typically refered to an enterprise's private connections that connect their offices, data centers, sites etc
 
## WAN Connections

### Leased Line

Dedicated physical link, connecting two sites

- Uses Serial Connection (PPP or HDLC encapsulation)
- High cost, higher installation lead time, slower speed
 
**Leased Line Standard**

|   |   |
|---|---|
|T1|1.544 Mbps bandwidth|
|T2|6.312 Mbps bandwidth|
|T3|44.736 Mbps bandwidth|
|E1|2.048 Mbps bandwidth|
|E2|8.448 Mbps bandwidth|
|E3|34.368 Mbps bandwidth|
 
### DSL (Digital Subscriber Line)

Provide Internet connectivity to customer over phone lines / can share phone lines already installed in most homes  
**DSL Modem (Modulator-demodulator):** Convert data into a format suitable to be sent over the phone line
 
### Cable Internet

Provides internet access via the same CATV (Cabel Television) line used for TV service  
**Cable Modem:** Convert data into a format suitable to be sent over cable line

- Preferred in SOHO
 
## Redundant Internet Connections

![[Attachments/Networking/Wide Area Network (WAN)/Exported image 20260724103528-0.png|Customer Customer SERVICE SERVICE PROVIDER 1 PROVI...]]

- Along with Dynamic Routing for advanced scalability/reliability
 
## MPLS (Multi Protocol Label Switching) VPN

MLPS networks are shared infrastructure, many customer enterprises connect to and share the same infrastructure to make WAN connections
 
### Terms

- CE (Customer Edge) Router
    - Doesn't use MLPS
    - Layer 3: Uses OSPF to share routing info
    - Layer 2: As CE Routers are directly connected / WAN interfaces in the same subnet
- PE (Provider Edge) Router
    - Layer 3: Uses OSPF to share routing info
- P (Provider Core) Router
 
### Operation

- PE routers receive frame from CE router / add a label to the frame
- Labels are used to make forwarding decisions / not IP addresses
- Multiple technologies can be used to connect to a service provider's MPLS network for WAN service / ie. wifi, ethernet(fiber), serial etc
 
**Layer 3 MPLS VPN**

![[Attachments/Networking/Wide Area Network (WAN)/Exported image 20260724103530-1.png|SERVICE PROVIDER CE PE P PE CE Office A T Office B...]]

CE and PE form routing protocol peers
 
**Layer 2 MPLS VPN**

![[Attachments/Networking/Wide Area Network (WAN)/Exported image 20260724103531-2.png|CE CE Office A Office B OSPF OSPF]]

### CE routers form routing protocol peerings with each other

### Entire service provider network is transparent to the customer

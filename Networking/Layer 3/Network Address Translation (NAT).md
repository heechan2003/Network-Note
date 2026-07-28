---
type: concept
domain: networking
status: imported
aliases:
  - NAT
  - NAT (Network Address Translation)
---

# Network Address Translation (NAT)

![[Attachments/Networking/Network Address Translation (NAT)/Exported image 20260724103510-0.png|Screenshot 20250805 at 7.27.12 PM.png]]  

## Private IPv4 Address (RFC1918)

**Ranges**  
10.0.0.0/8 (10.0.0.0 to 10.255.255.255)  
172.16.0.0/12 (172.16.0.0 to 172.31.255.255)  
192.168.0.0/16 (192.168.0.0 to 192.168.255.255)

- RFC 1918 addresses are not globally routed on the public Internet, but they
  can be used within private networks
 
## Source NAT

![[Attachments/Networking/Network Address Translation (NAT)/Exported image 20260724103512-1.png|R1 translates 192.168.0.167 to 203.0.113.1 Src Dst...]]

Changes the source address of selected traffic. Source NAT can map one address
to another address or a pool; when ports are also translated so many hosts can
share an address, the technique is PAT/NAT overload.

- Basic source NAT replaces the source IP; PAT can also replace the source port
- Maintain NAT translation table
- Incoming packets are mapped back
 
|   |   |
|---|---|
|inside local|IP address of the inside host / from local network perspective|
|inside global|ip address of the inside host / from outside host perspective|
|outside local|ip address of the outside host / from local network perspective|
|outside global|ip address of the outside host / from outside network perspective|
 
### Static NAT

Statically configuring one-to-one mappings of private IP addresses to public IP addresses

- Permanent

![[Attachments/Networking/Network Address Translation (NAT)/Exported image 20260724103513-2.png|Src Dst Src Dst 192.168.0.167 8.8.8.8 100.0.0.1 8....]]  

### Dynamic NAT

Router dynamically maps inside local addresses to inside global addresses as needed

- Temporary
- ACL identifies which traffic should be translated
    - source IP permitted, source IP will be translated
    - source IP denied, source IP not translated / not dropped
- NAT pool is used to define the available inside global addresses
- **Exhausted NAT pool:** A new translation cannot be created until an address
  becomes available; affected traffic is dropped or left untranslated
  according to the configured rule and implementation

![[Attachments/Networking/Network Address Translation (NAT)/Exported image 20260724103515-3.png|On R1 ACL 1 permit 192.168.0.024 deny any POOL1 10...]]  

### PAT (Port Address Translation / NAT Overload)

Translates IP address and port number

- Unique port for each communication flow, single public IP address = different internal hosts
- Ports not changed for internal local if already unique
 ![[Attachments/Networking/Network Address Translation (NAT)/Exported image 20260724103516-4.png|Src Dst Src Dst 192.168.0.16754321 8.8.8.853 100.0...]]

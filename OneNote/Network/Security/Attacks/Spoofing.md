# Spoofing

Spoof address: Fake Source Address (IP or MAC address)
 
## DHCP Exhaustion

Attacker uses spoofed MAC address to flood DHCP discover messages  
Target server's DHCP pool becomes full, resulting in DoS to other devices

![DHCP POOL DHCP Discover FULL Src AA.BB.CC.11.22.33...](Exported%20image%2020260724141206-0.png)  

## DNS Spoofing/Poisoning

Attacker palnt bogus addresses, thus diverting a user request to malicious servers  
Intercepts and changes the DNS response message to redirect users to a malicious website or IP address

![Client DNS server Real website 1. Request to real ...](Exported%20image%2020260724141207-1.png)  

## Switch Poisoning

Attacker fills up switching table with bogus MAC addresses forcing switch to broadcast all incoming data frame to all outgoing ports

- Attacker has control of a device attached to one of the port
- Mitigated by MAC address authentication
 
## VLAN Hopping

Attack allowing an attacking host on a VLAN to gain access to resources on other VLANs that would normally be restricted

- Switch spoofing: Attacker impersonates a trunking switch responding to tagging and trunking protocols
- Double tagging: Sending frame to more than one VLAN by inserting two VLAN tags to frame it transmits
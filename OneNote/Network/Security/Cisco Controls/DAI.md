# Dynamic ARP Inspection

Filter ARP messages received on untrusted ports

- All ports untrusted by default
- Typically, ports connected to devices should be trusted, ports connected to end hosts should be untrusted
 
## Attacks

### ARP Poisoning (Man-in-the-Middle)

Similar to DHCP poisoning, Involves manipulating target's ARP tables so traffic is sent to the attacker

- Attacker can send gratutious ARP messages using another device's IP address
- Other devices receive GARP and update their ARP tables causing them to send traffic to the attacker
 
## Operation

- Inspect Sender MAC and sender IP fields of ARP messages received on untrusted ports
- Checks that there is matching entry in the DHCP snooping binding table / Forwarded when there is matching entry
- ARP ACLs can be manually configured to map IP addresses/MAC addresses for DAI to check / Hosts that don't use DHCP
- Supports rate-limiting
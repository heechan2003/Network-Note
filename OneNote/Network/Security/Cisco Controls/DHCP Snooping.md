# DHCP Snooping

Filter DHCP messages received on untrusted ports

- All ports untrusted by default / usually uplink configured as trusted, downlink as untrusted

Downlinks/Untrusted Uplinks/Trusted

![Check OK, Check OK, DHCP message forward as normal...](Exported%20image%2020260724141310-0.png)  

## Attacks

### DHCP Starvation

Attacker used spoofed MAC addresses to flood DHCP discover messages  
Server's DHCP becomes full, resulting in DoS
 
### DHCP Poisoning (Man-in-the-Middle)

Similar to ARP poisoning  
Suprious DHCP server replies to clients' DHCP discover msg, assigns them IP addresses  
Clients use Suprious DHCP server as their default gateway
 
## DHCP Messages

### DHCP Server Message

OFFER￼ACK￼NAK: Opposite of ACK, used to decline a client's request
 
### DHCP Client Message

DISCOVER￼REQUEST￼RELEASE: Tell server that the client no longer needs its IP address￼DECLINE: Decline the IP address offered by a DHCP server
 
## Operation

Trusted port received DHCP message: Forward it as normal  
Untrusted port

- DHCP server message: discard
- DHCP client message: perform checks
    - DISCOVER/REQUEST msg: frame's source MAC addr must match DHCP msg's CHADDR (Client Hardware Adress: Indicates MAC address of the client / indicated in DHCP msg) fields
    - RELEASE/DECLINE msg: packet's source IP addr and receiving interface match the entry in the DHCP Snooping Binding Table
 
### DHCP Option 82

DHCP Relay agent information option

- Provides additional info about which DHCP relay agent received the client's msg, on which interface, in which VLAN, etc
- DHCP relay agents can add option 82 to messages they forward to remote DHCP server
- Added by default for DHCP snooping enabled switches
- Dropped by default when received on an untrusted port

![DISCOVER 82 DISCOVER X G01 PC1 R1 .1 GO2 G00 G00 G...](Exported%20image%2020260724141315-1.png)
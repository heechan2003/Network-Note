# Link Aggregation Group / EtherChannel

Groups multiple interfaces together to act as a single interface

- Traffic among the EtherChannel will be load balanced among the physical interfaces in the group
 
## Load-Balancing

Load Balances based on Flows
 
### Flow

Communication between two nodes in the network

- Frames in the same flow will be forwarded using the same physical interface
 
### Selection Calculation

Possible inputs that can be used

- Source MAC
- Dest MAC
- Source Mac and Dest MAC
- Source IP
- Dest IP
- Source and Dest IP
 
## Configuration

Member Interfaces must have matching configurations￼Non Matching configurations \> interface exclusion from channel group

- duplex
- speed
- switchport mode (access/trunk)
- same allowed VLAN
 
### PAgP (Port Aggregation Protocol)

Dynamically negotiates the creation/maintenance of the EtherChannel

- Cisco Proprietary Protocol
 
### LACP (Link Aggregation Control Protocol)

Dynamically negotiates the creation/maintanence of the EtherChannel

- Industry standard Protocol (IEEE 802.3ad)
- Up to 8 active interfaces and 8 standby interfaces can be active in an Etherchannel
 
### Static Etherchannel

Protocol used to determine if an EtherChannel should be formed, statically configured
 ![ASW1 Po1 DSW1 GO0 GOO GO1 GO1 GO2 GO2 G03 GO3 .1 ....](Exported%20image%2020260724103736-0.png)

- IP address is configured on port channel interface
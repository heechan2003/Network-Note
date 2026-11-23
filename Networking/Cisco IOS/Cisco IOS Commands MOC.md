---
type: moc
domain: networking
status: reviewed
sources:
  - https://www.cisco.com/c/en/us/support/docs/dial-access/asynchronous-connections/17016-techtip-conventions.html
---

# Cisco IOS Commands
## Prompt Markers
Command references omit the device name and use these compact markers:

|Marker|IOS context|
|---|---|
|`>`|User EXEC|
|`#`|Privileged EXEC|
|`(config)#`|Global configuration|
|`(config-if)#`|Interface configuration|
|`(config-if-range)#`|Interface-range configuration|
|`(config-line)#`|Line configuration|
|`(config-router)#`|Routing-protocol configuration|
|`(config-router-af)#`|Routing-protocol address-family configuration|
|`(config-router-af-interface)#`|EIGRP address-family interface configuration|
|`(config-router-af-topology)#`|EIGRP address-family topology configuration|
|`(config-vlan)#`|VLAN configuration|
|`(config-mst)#`|MST configuration|
|`(config-subif)#`|Router subinterface configuration|
|`(config-access-map)#`|VLAN access-map configuration|
|`(config-route-map)#`|Route-map configuration|
|`(config-cmap)#`|Class-map configuration|
|`(config-pmap)#`|Policy-map configuration|
|`(config-pmap-c)#`|Policy-map class configuration|
|`(config-cp)#`|Control-plane configuration|
|`(config-std-nacl)#`|Standard named ACL configuration|
|`(config-ext-nacl)#`|Extended named ACL configuration|
|`(dhcp-config)#`|DHCP pool configuration|
|`(config-keychain)#`|Key-chain configuration|
|`(config-keychain-key)#`|Key-chain key configuration|
|`(config-applet)#`|EEM applet configuration|
## Syntax Notation
Syntax symbols describe what can be entered and are not typed literally:

| Form           | Meaning                                        |
| -------------- | ---------------------------------------------- |
| `keyword`      | Fixed keyword or value entered literally       |
| `<value>`      | Required user-supplied value                   |
| `[element]`    | Optional element                               |
| `{a \| b}`     | One required choice                            |
| `[a \| b]`     | One optional choice                            |
| `[x {a \| b}]` | Optional group with a required internal choice |
| `...`          | Preceding element can repeat                   |
## Command references
### Device and Interface Fundamentals
- [[Networking/Cisco IOS/Commands/AAA (Cisco IOS)|AAA]]
- [[Networking/Cisco IOS/Commands/Configuration (Cisco IOS)|Configuration]]
- [[Networking/Cisco IOS/Commands/Enable (Cisco IOS)|Enable]]
- [[Networking/Cisco IOS/Commands/Interfaces (Cisco IOS)|Interfaces]]

### Layer 1
- [[Networking/Cisco IOS/Commands/Inline Power (Cisco IOS)|Inline Power]]

### Layer 2
- [[Networking/Cisco IOS/Commands/CDP and LLDP (Cisco IOS)|CDP and LLDP]]
- [[Networking/Cisco IOS/Commands/DAI (Cisco IOS)|DAI]]
- [[Networking/Cisco IOS/Commands/DHCP Snooping (Cisco IOS)|DHCP Snooping]]
- [[Networking/Cisco IOS/Commands/Errdisable Recovery (Cisco IOS)|Errdisable Recovery]]
- [[Networking/Cisco IOS/Commands/Link Aggregation and EtherChannel (Cisco IOS)|Link Aggregation and EtherChannel]]
- [[Networking/Cisco IOS/Commands/MAC Address Table (Cisco IOS)|MAC Address Table]]
- [[Networking/Cisco IOS/Commands/Port Security (Cisco IOS)|Port Security]]
- [[Networking/Cisco IOS/Commands/STP (Cisco IOS)|STP]]
- [[Networking/Cisco IOS/Commands/VLAN (Cisco IOS)|VLAN]]

### Layer 3
- [[Networking/Cisco IOS/Commands/ACL (Cisco IOS)|ACL]]
- [[Networking/Cisco IOS/Commands/BGP (Cisco IOS)|BGP]]
- [[Networking/Cisco IOS/Commands/CoPP (Cisco IOS)|CoPP]]
- [[Networking/Cisco IOS/Commands/DHCP (Cisco IOS)|DHCP]]
- [[Networking/Cisco IOS/Commands/EIGRP (Cisco IOS)|EIGRP]]
- [[Networking/Cisco IOS/Commands/First Hop Redundancy Protocols (Cisco IOS)|First Hop Redundancy Protocols]]
- [[Networking/Cisco IOS/Commands/GRE (Cisco IOS)|GRE]]
- [[Networking/Cisco IOS/Commands/IP Prefix Lists (Cisco IOS)|IP Prefix Lists]]
- [[Networking/Cisco IOS/Commands/IPsec (Cisco IOS)|IPsec]]
- [[Networking/Cisco IOS/Commands/IPv6 (Cisco IOS)|IPv6]]
- [[Networking/Cisco IOS/Commands/Multicast (Cisco IOS)|Multicast]]
- [[Networking/Cisco IOS/Commands/NAT (Cisco IOS)|NAT]]
- [[Networking/Cisco IOS/Commands/OSPF (Cisco IOS)|OSPF]]
- [[Networking/Cisco IOS/Commands/Route Maps (Cisco IOS)|Route Maps]]
- [[Networking/Cisco IOS/Commands/Routing (Cisco IOS)|Routing]]
- [[Networking/Cisco IOS/Commands/uRPF (Cisco IOS)|uRPF]]
- [[Networking/Cisco IOS/Commands/VRF (Cisco IOS)|VRF]]
- [[Networking/Cisco IOS/Commands/Zone-Based Policy Firewall (Cisco IOS)|Zone-Based Policy Firewall]]

### Operations
- [[Networking/Cisco IOS/Commands/Debugging (Cisco IOS)|Debugging]]
- [[Networking/Cisco IOS/Commands/IP SLA (Cisco IOS)|IP SLA]]
- [[Networking/Cisco IOS/Commands/NetFlow (Cisco IOS)|NetFlow]]
- [[Networking/Cisco IOS/Commands/QoS (Cisco IOS)|QoS]]
- [[Networking/Cisco IOS/Commands/SPAN (Cisco IOS)|SPAN]]

### Application and Management Services
- [[Networking/Cisco IOS/Commands/DNS (Cisco IOS)|DNS]]
- [[Networking/Cisco IOS/Commands/FTP (Cisco IOS)|FTP]]
- [[Networking/Cisco IOS/Commands/Logging (Cisco IOS)|Logging]]
- [[Networking/Cisco IOS/Commands/Clock Synchronization (Cisco IOS)|NTP]]
- [[Networking/Cisco IOS/Commands/SNMP (Cisco IOS)|SNMP]]
- [[Networking/Cisco IOS/Commands/Remote Access Lines (Cisco IOS)|Remote Access Lines]]

### Automation and Programmability
- [[Networking/Cisco IOS/Commands/EEM (Cisco IOS)|EEM]]
- [[Networking/Cisco IOS/Commands/NETCONF and RESTCONF (Cisco IOS)|NETCONF and RESTCONF]]

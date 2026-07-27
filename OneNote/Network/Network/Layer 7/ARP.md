# ARP (Address Resolution Protocol)

Resolve IP -\> MAC address within a subnet

|   |   |
|---|---|
|ARP request|broadcast, send to all hosts on the network|
|ARP Response|unicast, send to only one host (the host that sent request)|
 
**Broadcast Domain:** Group of devices that receive a broadcast frame sent by any of the members

- FFFF.FFFF.FFFF: broadcast MAC address
 
1. Broadcast ARP request with target IP
2. Target responds with its MAC address
3. Mapping is saved in ARP table with TTL (Time to Live) e.g. 20mins

![it is a two message exchange request and reply DNS...](Exported%20image%2020260724140625-0.png)  
![ally it is a two message exchange request and repl...](Exported%20image%2020260724140626-1.png)  

### Gratutious ARP

Message is an ARP reply that is sent without receiving an ARP request

- Sent to Broadcast MAC address
- Allows other devices to learn the MAC address of the sending device without having to send ARP request

![PC1 .10 ARP Reply Src IP 192.168.1.11 PC2 Dst IP 1...](Exported%20image%2020260724140628-2.png)
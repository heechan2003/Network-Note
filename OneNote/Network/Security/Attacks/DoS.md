# Denial-of-Service

Threaten the availability of a system
 
## TCP SYN Flood

1. TCP three-way handshake: SYN | SYNACK |~~ACK~~
2. The attacker sends countless TCP SYN msg to the target
3. The target sends a SYN-ACK msg in response to each SYN received
4. Attacker never replies with the final ACK of the TCP three-way handshake
5. Incomplete connections fill up target's TCP connection table
6. Attacker continues sending SYN msg
7. Target no longer able to make legitimate TCP connection

![SYN SYNACK SYN SYNACK SYN Attacker SYNACK Target I...](Exported%20image%2020260724141139-0.png)  

## DNS DDoS

Attacker uses multiple compromised devices / Botnet to send a high volume of DNS requests to a DNS server, overwhelming its capacity
 ![Attacker Bot Legitimate Bot User DMS Resolver Bot](Exported%20image%2020260724141140-1.png)  

## Broadcast Storms

Prevented by STP

![ARP Request 10.0.0.024 Dst FFFF.FFFF.FFFF SW1 SW2 ...](Exported%20image%2020260724141142-2.png)  

### MAC Address Flapping

Frame arriving on switchport the switch uses the source MAC address field to learn the MAC addres and update the table. Switch continuously updates the interface in its MAC address table
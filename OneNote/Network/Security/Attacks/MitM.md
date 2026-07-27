# Man-in-the-Middle Attack

Attacker between the source and dest to eavesdrop on communications, or to modify the traffic before it reaches dest
 
## ARP Spoofing / Poisoning

- Compromises Confidentiality and Integrity
- Mitigated by per port address limit, trusted binding table for verification
- Host sends ARP request, asks for MAC address of another device
- Target sends an ARP reply, informing the requester of its MAC address
- Attacker waits and sends another ARP reply after the legitimate replier
- Attacker ARP reply arrives last, overwrite the legitimate ARP entry in PC1's ARP table
- PC1's traffic to SRV1 is forwarded to Attacker
- Attacker can also modify the traffic before forwarding to SRV1

![ARP request Who is 10.0.0.1? 10.0.0.10 10.0.0.1 AR...](Exported%20image%2020260724141156-0.png)  

## DNS Hijacking

PiTM attack, attacker changes User's DNS setting pointing to a fake DNS resolver. Attacker can then direct users to a different website or IP address

![Step 2 Forward the traffic to the malicious server...](Exported%20image%2020260724141157-1.png)
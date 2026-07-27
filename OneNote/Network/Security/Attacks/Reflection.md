# Reflection

Attacker sends traffic to a reflector, spoofs the source address of its packets using the target's IP address  
Reflector (ie. DNS server) sends the reply to target's IP address

- Large amount of traffic leads to DoS

![5.6.7.8 X httpswww.cloudflare.comlearningddosdnsam...](Exported%20image%2020260724141152-0.png)  

### Amplification

Amount of traffic sent by the attacker is small, but triggers large amount of traffic to be sent from the reflector to the target
 
## DNS Amplification / Reflection

DDoS

1. Attacker sends a DNS query with spoofed source IP address to a DNS server
2. DNS server responds with a much larger packet size than original query
3. Results in a flood of traffic of the victim's system, overwhelming it
---
type: concept
domain: cybersecurity
status: imported
---

# Tor

Distributed anonymous communication service using an overlay newtork

- Privacy and security on the internet
 
## Components

![[Attachments/Cybersecurity/Tor/Exported image 20260724140936-0.png|Unencrypted Link Tor Network Encrypted Link Client...]]

**Client**: User of Tor network, Onion Proxy (OP) fetches directories and creates virtual circuits on the network behalf of users
 
**Destination Server**: Target TCP applications such as web servers
 
**Tor Router (Onion Router)**: OR relays the application data
 
**Directory Server**: Servers holding database of current active ORs
 
## Cell

Data send in fixed size (bytes)

![[Attachments/Cybersecurity/Tor/Exported image 20260724140938-1.png|2 1 509 bytes CircID CMD DATA 2 1 2 6 2 1 498 Circ...]]

## Operation

- Circuit is built incrementally hop by hop / rotated every ~10 mins
- Onion-like encryption
    - AES key negotiated with each router
    - Messages divided into equal sized cells

![[Attachments/Cybersecurity/Tor/Exported image 20260724140939-2.png|Alice Bob C2 M OR2 M M C2 C3 C3 OR1 OR3 C1 C2 C3 P...]]

1. Client opens Tor Browser
    1. downloads list of all available Tor Realys from directory
    2. Selects Three relays to form a circuit (Entry, Middle, Exit Nodes)
2. Traffic hits the entry node
    1. Only the outer layer of the encryption can be peeled off
3. Forwards the traffic to the middle node
    1. Peels the second layer
4. Forwards traffic to the exit node
    1. Peels off the final layer revealing the actual request
    2. Sends request to the destination server / Knows destination but doesn't know who sent it, only knows the middle node
 
## Hidden Services

Anonymizes the server as well, Neither side know other's IP
 
### Operation

1. Server picks relays to act as instruction points, publishes them to distributed directory
2. Request Connection, Tor client finds introduction points
3. Both client and server agree on rendezvous point, neutral relay where two circuits meet
 ![[Attachments/Cybersecurity/Tor/Exported image 20260724140941-3.png|You your circuit 3 hops rendezvous point servers c...]]

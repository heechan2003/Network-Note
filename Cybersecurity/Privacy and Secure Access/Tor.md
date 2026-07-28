---
type: concept
domain: cybersecurity
status: reviewed
sources:
  - https://spec.torproject.org/intro/
  - https://spec.torproject.org/dir-spec/client-operation.html
---

# Tor

Tor is a distributed overlay designed to anonymize low-latency TCP-based
applications.

- It reduces what any one relay normally learns, but does not guarantee
  anonymity against endpoint compromise, application identification, global
  traffic correlation, malicious downloads, or user mistakes
- End-to-end TLS is still needed to protect traffic between an exit and an
  ordinary Internet destination
 
## Components

![[Attachments/Cybersecurity/Tor/Exported image 20260724140936-0.png|Unencrypted Link Tor Network Encrypted Link Client...]]

**Client**: User of Tor network, Onion Proxy (OP) fetches directories and creates virtual circuits on the network behalf of users
 
**Destination Server**: Target TCP applications such as web servers
 
**Tor Router (Onion Router)**: OR relays the application data
 
**Directory authorities and caches:** Authorities vote on and sign a network
consensus; directory caches distribute consensus documents and relay
descriptors.
 
## Cell

Tor transports relay messages in cells. Modern specifications include multiple
cell formats; do not infer one universal byte length from the accompanying
diagram.

![[Attachments/Cybersecurity/Tor/Exported image 20260724140938-1.png|2 1 509 bytes CircID CMD DATA 2 1 2 6 2 1 498 Circ...]]

## Operation

- Circuits are built incrementally hop by hop. Tor creates and reuses circuits
  according to purpose and isolation rules; a “new circuit about every ten
  minutes” is a simplified client behavior, not a guarantee that all existing
  circuits are immediately rotated
- Onion-like encryption
    - Separate symmetric relay keys are established for each circuit hop
    - Relay messages are carried in Tor cells; the exact framing is
      specification-version-dependent

![[Attachments/Cybersecurity/Tor/Exported image 20260724140939-2.png|Alice Bob C2 M OR2 M M C2 C3 C3 OR1 OR3 C1 C2 C3 P...]]

1. Client opens Tor Browser
    1. downloads a signed network-status consensus and sufficient relay
       descriptors
    2. For a typical exit circuit, selects a guard, middle, and exit according
       to path-selection rules
2. Traffic hits the entry node
    1. The guard removes its relay-encryption layer and learns the next hop,
       but not the final exit destination from that layer
3. Forwards the traffic to the middle node
    1. Peels the second layer
4. Forwards traffic to the exit node
    1. Peels off the final layer revealing the actual request
    2. Sends traffic to the destination. The exit sees the destination and
       plaintext not protected end to end, and sees the previous relay rather
       than the client's IP; correlation or application data can still reveal
       the user
 
## Onion Services

Onion services provide responder-location anonymity and end-to-end
authentication within Tor. The client and service normally do not learn each
other's network IP, but application behavior or compromise can still reveal
identity.
 
### Operation

1. The service establishes introduction points and publishes an encrypted,
   signed descriptor through onion-service directories
2. Request Connection, Tor client finds introduction points
3. The client selects a rendezvous point and communicates it through an
   introduction point; client and service circuits meet there
 ![[Attachments/Cybersecurity/Tor/Exported image 20260724140941-3.png|You your circuit 3 hops rendezvous point servers c...]]

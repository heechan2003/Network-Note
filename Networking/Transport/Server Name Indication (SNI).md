---
type: concept
domain: networking
status: reviewed
aliases:
  - SNI
  - Server Name Indication
sources:
  - https://www.rfc-editor.org/rfc/rfc6066
  - https://www.rfc-editor.org/rfc/rfc9849
---

# Server Name Indication (SNI)
The [[Networking/Transport/Transport Layer Security (TLS)|TLS]] `server_name` extension lets a client identify the hostname it wants
before the server selects a certificate and virtual-host configuration. This
allows multiple HTTPS sites with different certificates to share an IP address.
 
Before broad SNI support, hosting unrelated certificates often required
separate IP addresses. Wildcard or multi-name certificates could still cover
multiple related hostnames.
- The client connected to an IP address without conveying the desired hostname early enough for certificate selection
- The server had to select a certificate using information available for that listener
 
## SNI
Multiple TLS certificates can be served from a single IP address.
- The client includes the desired DNS hostname in the ClientHello `server_name` extension
- The server uses it to choose the appropriate virtual host and certificate

Ordinary SNI is visible in the ClientHello. TLS Encrypted Client Hello (ECH)
can protect the private ClientHello, including SNI, when both endpoints and the
deployment support it. DNS queries and destination IP addresses can still
reveal related metadata.

---
type: concept
domain: networking
status: imported
aliases:
  - SNI
  - Server Name Indication
---

# Server Name Indication (SNI)

Extension to TLS protocol, Allows server to host multiple HTTPS websites with different SSL/TLS certificates on a single IP address
 
Pre-SNI  
Dedicated IP address assigned to each domain name and SSL/TLS certificate

- Client wants secure connection to IP address od certain domain
- Server receives connection on certain IP address and responds with SSL/TLS certificate assgined to the IP address / Domain name
 
## SNI

Multiple SSL/TLS certificate assigned to a single IP address

- Client wants secure connection to certain domain, connects to IP address of server sending domain name as well using SNI
- Server receives connection on the IP address. Reads the domain name using SNI, looks up internal virtual host config, sends back SSL/TLS cert specific for the domain name

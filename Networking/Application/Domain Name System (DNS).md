---
type: concept
domain: networking
status: imported
aliases:
  - DNS
  - DNS (Domain Name System)
---

# Domain Name System (DNS)

Translates hostname to IP addresses, provides aliasing (CNAME, MX) and load distribution

- Uses UDP by default
- Domain: Component of URL that indicates the location or organization type
 
## DNS Hierarchy

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140455-0.png|Root NS Generic 1 Countries TLDs Top Level Domains...]]

### Inverted Tree

Made up of nodes and links between nodes

- Each node connected to its parent by a single link
 
### Domain

Groups of related nodes

- Subtree of the namespace
- Identified by a domain name / The domain name of the node at the apex of subtree

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140458-1.png|com edu gov mil]]  

**Subdomain**  
Domains contained within another domain

- Apex of subdomain within the parent domain
- e.g. hp.com ends in com
 
### Label

Between 0 and 63 bytes in length

- Root Node has a special reserved label written ""
- All children node have different label
- Not sufficient to identify a node in the tree
 
### Domain Name

The series of labels from the node to the root, Read with dots separating the labels

- e.g. robot.cs.washington.edu

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140459-2.png|httpapi.www.example.com. . Root Protocol TLD SLD S...]]  

**Fully Qualified Domain Name (FQDN)**  
Absolute domain name that ends in a dot (indicates that the name is complete and is relative to the root of the name space)

- Like a file system path that starts with a leading slash /
 
**Relative Name**  
Domain name that does not end in a dot, Often has origin (domain name of the zone) automatically appened to them for convenience

- e.g. infoblocks.com -\> [www.infoblocks.com](http://www.infoblocks.com)
 
### Delegation

Allows organization to assign control of a subdomain to another organization

- Parent contains pointers to the source of data in the subdomain
- Parent and child are now separate administrative containers, separate zones

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140501-3.png|DELEGATION CREATES ZONES com edu gov mil]]  

## DNS Server

Name Servers

- Name servers load data in zones, the administrative units in DNS
- No name server loads the entire namespace
- A name server that loads an entire zone is the authoritative for that zone

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140502-4.png|query query resolver name name server query server...]]  

**Authoritative Name Server**  
Primary function is to answer iterative queries for data in its authoritative zone
 
**Recursive Name Server:** Name server willing to handle recursive queries

- All recurisve name servers also cache / Also referred to as Caching Name server
 
### Zone Transfer

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140504-5.png|primary zone transfer carAndory name server ne DNS...]]

Primary Name Server: Zone data received from disk  
Secondary Name Server: Zone data received from primary name server through zone transfer
 
### BIND DNS Server

Berkeley Internet Name Domain

- Open Source
- BIND version 9 (2000)
- Configuration largerly through named.conf and zone data files
 
### Windows DNS Server

Integrated with Microsoft's Active Directory

- Popular as internal name server
 
## Name Resolver

Client Half of the DNS's Client-Server System

- Not a separate pieces of software like DNS server / Often part of Operating System
- Low level format of a DNS message is complex, resolver obviate need for all applications to understand it
 
### Operation

1. Take application requests for data in DNS and translates them into DNS queries
2. Resolver awaits for response
    1. Retransmits after timeout
    2. Fallback to querying a different name server, or a different naming service
3. Reponse received, resolver unmarshals it into data structure and passes to application
 
### Convenience

**Local Domain**  
Single Domain suffix that system automatically appends when incomplete hostname is typed

- e.g. local domain set to example.com and pinged to server1, resolver automatically appends to server1.example.com
 
**Search List**  
Ordered list of domain suffixes the resolver will try one by one

- e.g. List contains eng.example.com, example.com and pinged to server1, resolver first tries server1.eng.example.com and tries server1.example.com if failed
 
## Resolution

Process by which resolvers and name servers cooperate to locate data stored in DNS

- Top-Down by default
 ![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140506-6.png|com edu gov mil infoblox]]

1. From root name servers, if no better match is found
2. The roots can refer any querier to the name servers authoritative for top-level zone
3. Qurier then queries the name servers for that top-level zone, which refer it to the name servers for second-level zone
 
### Iterative Query

local DNS queries each level step by step

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140507-7.png|Screenshot 20250803 at 10.52.23 PM.png]]  

### Recursive Query

Burden the search on contacted DNS server to resolve and return IP address

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140512-8.png|Screenshot 20250803 at 10.53.35 PM.png]]

**Server Selection:** Recursive name server chooses which name server to query

- Most zones have more the one name server
- BIND name servers use RTT to choose
    - Time how long a response takes
    - Favor quickest name server to respond
 
**Forwarder:** Recursive Name server that receives recursive query, forwards to another name server

- Forwarder assumes the responsibility for resolving the query
- Replies to first name server, which realys the answer to resolver
 
## DNS Messages

DNS Queries and Responses

- Usually UDP
- Both Message types shares common format
 
### Format

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140515-9.png|header question answer authority additional]]

Header

- qr bit: query or response
- rd bit: recursive or non-recursive (iterative)
 
Question

- Domain name: the domain name the querier is interested in
- Class: Almost always IN for InterNet
- Type: Type of data (Record) querier is interested in
 
Answer, Authority and Additional

- Carry Resource Records (answering questions or referring querier to other name servers)
 
## DNS caching

TLD (Top level domain) servers are usually cached in local servers

- Local database of address mappings that improves name resolution performance
- Cached with TTL (Time to Live), once TTL is over, cache deleted
- Caches entries may be out-of-date, if name host changes IP address it might not be known until TTL expires
 
## Resource Records

### Resource Record Sets / RRSet

Group of resource records that share the same

- Owner
- Class
- Type
 
**RRSet Order**

- Round Robin: First record rotated in the end in next response
- Random: Records returned in random order
- Fixed: Record always returned in same order, order in which they appear in zone data
 
### A Record

Hostname (name) to IPv4 addresses (value)

- To map single domain name to multipe IPv4, use multiple A records

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140516-10.png|Presentation format ownername TTL IN A 32bit IPv4 ...]]  

### AAAA Record

Hostname (name) to IPv6 addresses (value)

- If domain name has both A and AAAA record, client decides

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140517-11.png|Presentation format ownername TTL IN AAAA 128bit I...]]  

### PTR Record

Pointer Record, Functional opposite of A/AAAA record. Maps IP address back to domain name

- Two special domains in namespace handle reverse mapping
    - in-addr.arpa: Labels of domain name are octets of an IPv4 address in reverse
    - ip6.arpa: Labels are hexadecimal digits of an IPv6 address in reverse

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140519-12.png|Presentation format ownername TTL IN PTR domainnam...]]  

### CNAME Record

Type of DNS record that maps an alias domain name to canonical (true) domain name (e.g. [www.google.com](http://www.google.com) (name) to google.com (value))

- Singletons, if domain name has CNAME attached may not have other record types
- Queries for record type other than CNAME wouldn't match CNAME

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140520-13.png|Presentation format ownername TTL IN CNAME domainn...]]  

### MX Record

Mail eXchange, specify which mail server is responsible for receiving email messages (e.g. to user@gmail.com, email server consults DNS record for gmail.com(value))

- MX Records list the mail exchangers for an email destination

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140522-14.png|Presentation format ownername TTL IN MX 16bit pref...]]  

### SRV Record

SRV-smart client looks up SRV records for destination before falling back to A or AAAA

- If more than one target shares a priority, the client chooses which one to connect to in proportion to their weights

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140527-15.png|Presentation format ownername TTL IN SRV 16bit pri...]]  

### TXT Record

Associate free-format text with a domain name

- Single, double-quoted string can be up to 255 bytes
- Possible to use multiple double-quoted strings, treated as they were concatenated

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140528-16.png|Presentation format ownername TTL IN TXT string st...]]  

### SOA Record

Fundamental DNS record that contains administrative information about a DNS zone  
Defines how zone is managed, replicated and cached

- Every DNS zone must have exactly one SOA record
 
MNAME: Domain name of the primary name server of the zone  
RNAME: Special encoding of the email address of a person responsible for the zone  
negative-caching-TTL: NXDOMAIN (No domain name), NODATA (No data of that type)
 
Serial Numebrs: 32 bit value that acts as version indicator / Compared using clock arithmetic

- Manually edited zones: YYYYMMDDVV format
- Automatically edited zones: Incremeted each time a change is made

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140530-17.png|Presentation format ownername TTL IN SOA mname rna...]]  

**Refresh Process**  
Serial Number drives zone replication mechanism

- At every refresh interval, secondary server sends SOA query to primary to check if serial number has increased
- If its higher, initiates zone transfer
 
**Retry and Expiration**  
If a refresh query fails

- Waits retry interval tries again
- If refreshes fail for duration of the expiration interval, stops answering queries for that zone entirely, returning SERVFAIL (Server Fail)

### NS Record

Domain (name) to hostname of authoritative name server for this domain (value)  
Delegation Purpose: Stitches enitre DNS namespace by telling resolvers that server is authoritative

- Stitches namespace together
- Domain names of the root name servers provided as NS records
- Parent zone sends a recursive name server a referral (NS record)
- Glue Address Records: A and AAAA records for the name servers to complete delegation

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140532-18.png|Presentation format ownername TTL IN NS name serve...]]  

### Wildcard Names

Type of label in a domain name replaced with "*"

- Match one or more labels

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140533-19.png|For example, take this zone data in infoblox.com I...]]  

## DNSSEC (DNS Security Extension)

Uses digital signatures to verify the authenticity of DNS records and prevent  
cache poisoning attacks

- Response signed by private key of a DNS server
- Requester verify using the corresponding public key
- Digital signature also provides the integrity of the response data, confidentiality is not an issue for DNS records

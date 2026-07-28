---
type: concept
domain: networking
status: reviewed
aliases:
  - DNS
  - DNS (Domain Name System)
sources:
  - https://www.rfc-editor.org/rfc/rfc1034
  - https://www.rfc-editor.org/rfc/rfc1035
  - https://www.rfc-editor.org/rfc/rfc4033
  - https://www.rfc-editor.org/rfc/rfc2308
---

# Domain Name System (DNS)

DNS is a distributed naming database. It stores many kinds of records,
including address mappings (A/AAAA), aliases (CNAME), mail-routing data (MX),
service metadata, and delegation information.

- Traditional DNS uses both UDP and TCP port 53. UDP is common for ordinary
  queries; TCP is required for operations such as zone transfer and is also
  used when responses are large or transport policy requires it.
- A domain is a subtree of the DNS namespace. Labels such as `.com` do not
  reliably identify an organization's type or physical location.
 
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

An ordinary label is 1 to 63 octets in wire format.

- The root node has a special zero-length label
- All children node have different label
- Not sufficient to identify a node in the tree
 
### Domain Name

The series of labels from the node to the root, Read with dots separating the labels

- e.g. robot.cs.washington.edu

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140459-2.png|httpapi.www.example.com. . Root Protocol TLD SLD S...]]  

**Fully Qualified Domain Name (FQDN)**  
An absolute domain name. In presentation form, a trailing dot explicitly
indicates the root, for example `www.example.com.`.

- Like a file system path that starts with a leading slash /
 
**Relative Name**  
A domain name that does not end in a dot. A resolver or zone-file parser can
append a configured origin or search suffix, depending on context.

- For example, with origin `example.com.`, the relative name `www` can be
  expanded to `www.example.com.`
 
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
Answers authoritatively for data in one or more zones. Whether the incoming
query requests recursion is separate from whether the server is authoritative.
 
**Recursive Name Server:** Name server willing to handle recursive queries

- Recursive servers commonly cache answers, but recursion and caching are
  distinct functions
 
### Zone Transfer

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140504-5.png|primary zone transfer carAndory name server ne DNS...]]

Primary server: Provides the editable source version of a zone
Secondary server: Obtains zone data using full or incremental zone transfer
from a configured transfer source. A deployment can have multiple transfer
relationships rather than one fixed primary-to-secondary chain.
 
### BIND DNS Server

Berkeley Internet Name Domain

- Open Source
- The actively maintained major release family is BIND 9
- Configuration is largely managed through `named.conf` and zone data files
 
### Windows DNS Server

Integrated with Microsoft's Active Directory

- Popular as internal name server
 
## Name Resolver

Client side of DNS resolution.

- A stub resolver may be an operating-system library or service; a host can
  also run a local caching or validating resolver
- Resolver APIs keep applications from having to construct DNS wire messages
 
### Operation

1. Take application requests for data in DNS and translates them into DNS queries
2. The resolver waits for a response
    1. Retransmits after timeout
    2. Fallback to querying a different name server, or a different naming service
3. When a response arrives, the resolver parses it into a data structure and
   returns the result or error to the application
 
### Convenience

**Local Domain**  
Single Domain suffix that system automatically appends when incomplete hostname is typed

- e.g. local domain set to example.com and pinged to server1, resolver automatically appends to server1.example.com
 
**Search List**  
Ordered list of domain suffixes the resolver will try one by one

- e.g. List contains eng.example.com, example.com and pinged to server1, resolver first tries server1.eng.example.com and tries server1.example.com if failed
 
## Resolution

Process by which resolvers and name servers cooperate to locate data stored in DNS

Stub resolvers usually send recursive queries to a configured recursive
resolver. That resolver may follow referrals iteratively from the root or use
forwarders and cached data.
 ![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140506-6.png|com edu gov mil infoblox]]

1. From root name servers, if no better match is found
2. The roots can refer any querier to the name servers authoritative for top-level zone
3. The querier then asks a name server for the top-level zone, which can refer
   it to an authoritative server for a delegated child zone
 
### Iterative Query

The requester asks each server for the best answer or referral that server can
provide and follows the referral itself.

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140507-7.png|Screenshot 20250803 at 10.52.23 PM.png]]  

### Recursive Query

The contacted server assumes responsibility for returning a final answer or
error, potentially resolving several record types rather than only an IP
address.

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140512-8.png|Screenshot 20250803 at 10.53.35 PM.png]]

**Server Selection:** Recursive name server chooses which name server to query

- Most zones have more than one name server
- BIND name servers use RTT to choose
    - Time how long a response takes
    - Favor quickest name server to respond
 
**Forwarder:** Recursive Name server that receives recursive query, forwards to another name server

- Forwarder assumes the responsibility for resolving the query
- Replies to the first name server, which relays the answer to the resolver
 
## DNS Messages

DNS Queries and Responses

- Usually UDP for ordinary queries, with TCP available and required in several
  cases
- Both Message types shares common format
 
### Format

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140515-9.png|header question answer authority additional]]

Header

- QR bit: query or response
- RD bit: recursion desired
- RA bit: recursion available
 
Question

- Domain name: the domain name the querier is interested in
- Class: Almost always IN for InterNet
- Type: Type of data (Record) querier is interested in
 
Answer, Authority and Additional

- Carry Resource Records (answering questions or referring querier to other name servers)
 
## DNS caching

TLD (Top level domain) servers are usually cached in local servers

- Local database of address mappings that improves name resolution performance
- Cached records count down their TTL and normally become unusable when it
  expires; explicitly configured stale-answer behavior is an exception
- Cached data can be out of date until its TTL expires, so record changes
  should account for existing caches
 
## Resource Records

### Resource Record Sets / RRSet

Group of resource records that share the same

- Owner
- Class
- Type
 
The order of same-type records in an RRset generally has no protocol meaning and
clients must not depend on it. Servers may rotate, randomize, or preserve an
order. Record types such as MX and SRV carry explicit preference or priority
fields with defined semantics.
 
### A Record

Hostname (name) to IPv4 addresses (value)

- To map one owner name to multiple IPv4 addresses, use multiple A records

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
- Except for limited protocol-required records such as DNSSEC data, a CNAME
  owner must not also have other record types. When another type is requested,
  DNS processing returns the CNAME and follows its target.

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

- Each DNS `<character-string>` can contain up to 255 octets
- A TXT record can contain multiple character-strings. Whether an application
  concatenates them is defined by that application's protocol, not by generic
  DNS semantics alone.

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140528-16.png|Presentation format ownername TTL IN TXT string st...]]  

### SOA Record

Fundamental DNS record that contains administrative information about a DNS zone  
Defines how zone is managed, replicated and cached

- Every DNS zone must have exactly one SOA record
 
MNAME: Domain name of the primary name server of the zone  
RNAME: DNS-name encoding of a mailbox responsible for the zone
MINIMUM: Used with the SOA record's TTL to derive the negative-cache TTL for
NXDOMAIN and NODATA responses
 
Serial number: 32-bit zone version value compared using serial-number
arithmetic

- Manually edited zones: YYYYMMDDVV format
- Automatically edited zones: Incremented each time a change is made

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140530-17.png|Presentation format ownername TTL IN SOA mname rna...]]  

**Refresh Process**  
Serial Number drives zone replication mechanism

- At every refresh interval, secondary server sends SOA query to primary to check if serial number has increased
- If its higher, initiates zone transfer
 
**Retry and Expiration**  
If a refresh query fails

- Waits retry interval tries again
- If refreshes fail for the duration of the expire interval, a secondary stops
  serving the expired zone; resulting client behavior can include trying other
  authoritative servers or receiving `SERVFAIL`

### NS Record

Domain (name) to hostname of authoritative name server for this domain (value)  
Delegation stitches the DNS namespace together by identifying the authoritative
name servers for a child zone.

- Stitches namespace together
- Domain names of the root name servers provided as NS records
- Parent zone sends a recursive name server a referral (NS record)
- Glue address records: A/AAAA records supplied by the parent when needed to
  reach an in-bailiwick delegated name server

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140532-18.png|Presentation format ownername TTL IN NS name serve...]]  

### Wildcard Names

An asterisk label can be the source of synthesized answers when a queried name
does not exist and the DNS closest-encloser rules permit it. DNS wildcards are
not general regular expressions and do not override an existing closer name or
a delegation.

![[Attachments/Networking/Domain Name System (DNS)/Exported image 20260724140533-19.png|For example, take this zone data in infoblox.com I...]]  

## DNSSEC (DNS Security Extension)

Uses digital signatures and a chain of trust so validating resolvers can check
the origin and integrity of signed DNS RRsets, including authenticated denial
of existence.

- Zone data is signed with a zone private key; signing need not occur on the
  authoritative server that answers the query
- A validating resolver verifies signatures through DNSKEY and DS records
- DNSSEC helps detect forged signed data but does not provide confidentiality,
  availability, or protection for unsigned zones

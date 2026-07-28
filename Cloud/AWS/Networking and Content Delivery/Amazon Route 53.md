---
type: concept
domain: cloud
status: reviewed
aliases:
  - Route 53
sources:
  - https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/ResourceRecordTypes.html
  - https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/resource-record-sets-choosing-alias-non-alias.html
  - https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-determining-health-of-endpoints.html
  - https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geoproximity.html
  - https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-ipbased.html
---

# Amazon Route 53

Managed authoritative DNS, domain registration, health-checking, and DNS
resolver service. Route 53 is authoritative for domains delegated to its public
hosted zones; it is not the authoritative server for every domain registered
elsewhere.

- A registrar records domain registrations; registration and DNS hosting are
  separate functions
- DNS maps names to record data such as IP addresses or other names
- A domain registered with another registrar can delegate authoritative DNS to
  a Route 53 public hosted zone

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102259-0.png|example.com? 53 Amazon Route 53 Client 54.22.33.44...]]

## Records

- Domain/Subdomain name
- Record type, including A, AAAA, CNAME, NS, MX, TXT, CAA, HTTPS, and other
  supported types
    - CNAME maps one name to another and cannot be created at the hosted-zone
      apex
    - A Route 53 alias is an extension that can point supported record types to
      selected AWS resources or another record in the same hosted zone
        - Aliases can be used at the zone apex when the record type and target
          support it
        - Route 53 does not charge DNS queries for alias records that point to
          eligible AWS resources, though target-service charges can apply
        - Health evaluation is available only for supported targets and
          configurations
        - The alias inherits the target's TTL instead of accepting a separate
          TTL
- Value
- Routing Policy
- TTL (time to live): Recursive resolvers and clients can cache the record for
  this duration
    - A high TTL reduces authoritative queries but can prolong stale answers
    - A low TTL speeds planned changes but increases queries and does not force
      all clients to discard already cached responses

## Hosted Zones

Container for records that define DNS responses for a domain and its
subdomains.

### Public Hosted Zone

Contains records that specify how to route traffic on the internet (public domain names)

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102300-1.png|Public Hosted Zone example.com? Client 54.22.33.44...]]

### Private Hosted Zone

Contains records visible through Route 53 Resolver in associated VPCs and
supported hybrid-resolution paths.

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102304-2.png|Private Hosted Zone VPC Private Hosted Zone Amazon...]]

## Route 53 Resolver

Provides recursive DNS resolution in a VPC for public names, private hosted
zones associated with the VPC, and AWS-provided private DNS names.

### Hybrid DNS

Resolver endpoints and forwarding rules support hybrid DNS between VPCs and
other DNS resolvers.

**Inbound endpoint:** Allows resolvers outside the VPC to send queries to Route
53 Resolver, including for associated private hosted zones.

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102305-3.png|3 useast1 Private Hosted Zone OnPremises Data Cent...]]

**Outbound endpoint:** Sends queries that match forwarding rules from Route 53
Resolver to external resolvers.

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102306-4.png|useast1 Private Hosted Zone OnPremises Data Center...]]

## Health Checks

Route 53 endpoint health checkers originate outside the VPC and must be able to
reach the configured public IP address or domain. Health checks can inform DNS
failover, but DNS caching means failover is not instantaneous.

### Monitor endpoint (App, server, other AWS resources)

Health checkers in multiple AWS Regions probe the endpoint independently.

- The default failure threshold is 3 and the standard interval is 30 seconds;
  both have supported configuration choices
- Supported endpoint protocols include HTTP, HTTPS, and TCP
- Route 53 currently considers the endpoint healthy when more than 18% of its
  health checkers report healthy; AWS documents that this percentage can change
- Configure endpoints to allow incoming requests from health checkers

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102310-5.png|Health Checker Health Checker Health Checker useas...]]

### Calculated Health checks

Combine results of multiple health checks into one calculated health check.

- OR, AND, or NOT
- Monitor up to 256 child health checks
- Can override or combine child status during planned maintenance

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102311-6.png|53 Amazon Route 53 Health Check Parent Health Chec...]]

### Private Hosted Zone

For a private endpoint, publish a meaningful CloudWatch metric, create a
CloudWatch alarm, and create a Route 53 health check that monitors the alarm.

- Endpoint health checkers cannot directly reach private-only addresses

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102313-7.png|VPC Private subnet Health Checker useast1 T2 monit...]]

## Routing Policies

Define how Route 53 responds to DNS queries

### Simple

Provides ordinary DNS records without a specialized Route 53 routing policy.

- Specify multiple values in the same record
- Route 53 returns all configured values in a randomized order; the recursive
  resolver or client chooses which to use
- Can't be associated with health checks

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102314-8.png|Single Value foo.example.com A 11.22.33.44 53 Clie...]]

### Weighted

Returns records in proportion to relative weights. DNS caching and resolver
behavior mean weights approximate query distribution, not exact end-user
request percentages.

- Assign each record a relative weight
- Weights do not need to sum to 100
- DNS records must have the same name and type
- Can be associated with health checks
- Weight 0 normally stops selection when a healthy nonzero-weight record is
  available; if all eligible records have weight 0, Route 53 treats them
  equally

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102316-9.png|Weight 70 70 53 20 Amazon Weight 20 Route 53 10 We...]]

### Latency-Based

Selects the record for the AWS Region that Route 53 estimates provides the
lowest latency to the DNS requester.

- The estimate generally uses the recursive resolver's location, with EDNS
  Client Subnet information when available; it is not an active measurement
  from every end user
- Can be associated with health checks

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102318-10.png|5 ALB useast1 ALB apsoutheast1]]

### Failover (Active - Passive)

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102319-11.png|EC2 Instance Health Check Primary DNS Requests man...]]

### Geolocation

Routes according to the estimated geographic origin of the DNS query.

- Specify location by continent, country or by US state
- A default record is recommended as a catch-all; without one, unmatched
  locations receive no answer
- Can be associated with health checks

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102323-12.png|A 11.22.33.44 Netherlands Belgium Germany Luxembou...]]

### Geoproximity

Routes to the geographically nearest configured resource and can bias the
calculated distance.

- A positive bias expands and a negative bias shrinks the resource's geographic
  draw area
- For AWS resources specify a supported Region or Local Zone Group; for
  non-AWS resources specify latitude and longitude
- Geoproximity records can be configured directly. Traffic Flow remains useful
  for visualizing and managing complex policy trees but is not mandatory

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102324-13.png|uswest1 useast1 Bias 0 Bias 50]]

### IP-based

Routes according to CIDR mappings in a reusable Route 53 CIDR collection.

- Provide known client or resolver CIDRs and corresponding record locations
- Route 53 can use EDNS Client Subnet information when the recursive resolver
  supplies it; otherwise the resolver's source address affects the match
- Can optimize performance or transit costs using knowledge Route 53 does not
  have, but is not supported for private hosted zones

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102326-14.png|User B User A 200.5.4.100 203.0.113.56 53 Route 53...]]

### Multi-value

Returns up to eight healthy records, selected approximately at random.

- Records can be associated with health checks
- It is not a substitute for a load balancer: DNS responses are cached and
  Route 53 does not track per-connection target load

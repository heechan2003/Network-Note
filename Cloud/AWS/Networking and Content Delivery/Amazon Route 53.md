---
type: concept
domain: cloud
status: imported
aliases:
  - Route 53
---

# Amazon Route 53

Highly available, scalable, fully managed and authoritative (customer can update the DNS records) DNS

- Domain Registrar: Where you Buy and Own domain name
- DNS Service: System that translates domain name into an IP address so traffic reaches server
- Domain from 3rd party, Route 53 can still be used as DNS service provider

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102259-0.png|example.com? 53 Amazon Route 53 Client 54.22.33.44...]]  

## Records

- Domain/Subdomain name
- Record type: Supported (A / AAAA / CNAME / NS)
    - CNMAE: HostName to HostName
        - Only for ROOT DOMAIN
    - Alias (A or AAAA): Points Hostname to an AWS Resource
        - For both ROOT and NON-ROOT DOMAIN
        - Free of charge
        - Native health check
        - can't set TTL
        - Targets: ELB, CloudFront, API gateway, Elastic Beanstalk, S3 website, VPC interface endpoint, global accelerator, Route 53 record
- Value
- Routing Policy
- TTL (Time To Live): Client will cache the DNS record for TTL
    - High TTL: Less traffic on route 53, possibly outdated
    - Low TTL: More traffic on route 53, easy to change record
 
## Hosted Zones

Container for records that define how to route traffic to a domain its subdomain
 
### Public Hosted Zone

Contains records that specify how to route traffic on the internet (public domain names)

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102300-1.png|Public Hosted Zone example.com? Client 54.22.33.44...]]  

### Private Hosted Zone

Contain records that specify how you route traffic within one or more VPCs

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102304-2.png|Private Hosted Zone VPC Private Hosted Zone Amazon...]]  

## Route 53 Resolver

Automatically answers DNS queries (Local domain name / Private Hosted Zone records / Public Name server records) by default
 
### Hybrid DNS

Resolving DNS queries between VPC (Route 53 Resolver) and your networks (other DNS Resolvers)
 
**Inbound Endpoint:** Allow DNS resolvers to resolve domain names for AWS resources and records in private hosted zones

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102305-3.png|3 useast1 Private Hosted Zone OnPremises Data Cent...]]  

**Outbound Endpoint:** Route 53 Resolver forwards DNS queries to DNS resolvers

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102306-4.png|useast1 Private Hosted Zone OnPremises Data Center...]]  

## Health Checks

HTTP health checks are only for public resources / Automated DNS failover
 
### Monitor endpoint (App, server, other AWS resources)

About 15 health checkrs will check the endpoint health

- Healthy/Unhealthy threshold: 3 (default)
- Interval 30sec
- Supported protocol: HTTP, HTTPS, TCP
- \> 18% of health checkers needed to be considered healthy
- Configure endpoints to allow incoming requests from health checkers

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102310-5.png|Health Checker Health Checker Health Checker useas...]]  

### Calculated Health checks

Combine results of multiple health checks into a sinlge health check

- OR, AND, or NOT
- Monitor up to 256 child health checks
- e.g. Perform maintenance on website without casing all health checks to fail

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102311-6.png|53 Amazon Route 53 Health Check Parent Health Chec...]]  

### Private Hosted Zone

Create CloudWatch Metric and associate a cloudwatch alarm, then create a health check that checks the alarm

- Route 53 health checkers are outside the VPC / Cant acces private endpoints

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102313-7.png|VPC Private subnet Health Checker useast1 T2 monit...]]  

## Routing Policies

Define how Route 53 responds to DNS queries
 
### Simple

Route Traffic to a single resource

- Specify multiple values in the same record
- Random one chosen by client if multi value
- Can't be associated with health checks

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102314-8.png|Single Value foo.example.com A 11.22.33.44 53 Clie...]]  

### Weighted

Control the % of the requests that go to each specific resource

- Assign each record a relative weight
- Weights dont need to sum up to 100
- DNS records must have the same name and type
- Can be associated with health checks
- Assign weight of 0 to stop sending traffic to a resource / all records 0 than returned equally

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102316-9.png|Weight 70 70 53 20 Amazon Weight 20 Route 53 10 We...]]  

### Latency-Based

Redirect the resource that has the least latency close to us

- Latency is baed on traffic between user and the AWS region
- Can be associated with health checks

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102318-10.png|5 ALB useast1 ALB apsoutheast1]]  

### Failover (Active - Passive)

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102319-11.png|EC2 Instance Health Check Primary DNS Requests man...]]  

### Geolocation

Routing based on user location

- Specify location by continent, country or by US state
- Must Create default record
- Can be associated with health checks

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102323-12.png|A 11.22.33.44 Netherlands Belgium Germany Luxembou...]]  

### Geoproximity

Route traffic to resources based on the geographic location of user and resources

- ability to shift traffic to resources based on the defined bias
- To change size of the geographic region, specify bias values
- Resources: AWS (specify AWS region) and non-AWS (specify Latitude and Longitude)
- Must use Route 53 traffic flow to use the feature

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102324-13.png|uswest1 useast1 Bias 0 Bias 50]]  

### IP-based

Routing based on client's IP addresses

- Provide list of CIDRs fo your clients and corresponding endpoints/locations
- Optimze perforamce, reduce network costs

![[Attachments/Cloud/Amazon Route 53/Exported image 20260724102326-14.png|User B User A 200.5.4.100 203.0.113.56 53 Route 53...]]  

### Multi-value

Used when routing traffic to multiple resources

- Route 53 return multiple values/resources
- Can be associated with health checks
- up to 8 healthy records are returned for each multi-value query
- Not subsititue for having an ELB
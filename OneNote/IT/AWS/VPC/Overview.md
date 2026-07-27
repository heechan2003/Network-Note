# Virtual Private Cloud (VPC)

Private Network inside AWS

- Exists within a single AWS Region
- Can span multiple Availability Zones
- Has own IP address range
- Contains Subnets, Route tables, Security Controls

![Amazon DynamoDB Region VPC Flow Logs Internet VPC ...](Exported%20image%2020260724102800-0.png)  

### CIDR Block

Classless Inter-Domain Routing
 
### AWS Reserved IP

.0: Network Address  
.1: VPC Router  
.2: DNS￼.3: Future Use  
.255: Broadcast Reservation
 
### IPv4

32-bit address  
Limited Supply  
Used Everywhere
 
### IPv6

128-bit address  
Massive Address Space  
No NAT required  
AWS supports Dual-Stacking (Both IPv4 and IPv6)
 
## Default VPC

AWS automatically creates one in every region

- Has public subnets
- Has Internet Gateway Attached
- Instances can access the internet immediately
 
## Custom VPC

Created by User

- Full Control
- Design own CIDRs
- Design own Subnets
- Design own Routing
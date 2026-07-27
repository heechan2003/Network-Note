# VPC Routing & Internet Access

![F Region Internet VPC www Public Subnet Private Su...](Exported%20image%2020260724102835-0.png)  

### Traffic Flow

Private EC2  
↓  
Route Table  
↓  
NAT Gateway  
↓  
Internet Gateway  
↓  
Internet
 
## Subnet

Smaller network inside a VPC

- E.g. 10.0.0.0/16 into
    - 10.0.1.0/24
    - 10.0.2.0/24
    - 10.0.3.0/24
- Organize workloads
- Improve security
- Separate public and private resources
- Distribute resources across AZs (Subnet belongs to exactly one AZ)
 
### Public Subnet

Subnet considered public when (Both conditions required)

- VPC CIDR -\> local
- Route table contains 0.0.0.0/0 -\> IGW
- Instance has a public IP
 
### Private Subnet

Private Subnet points to NAT - No IGW route

- VPC CIDR -\> local
- 0.0.0.0/0 -\> NAT Gateway
 
## Route Table

Route Table contains rules that tell AWS where to send traffic

- Every subnet is associated with a route table
 
### Example

Dest 1.0.0.0/16, Target: local  
Dest 0.0.0.0/0, Target: igw-123
 
### Local Route

Every VPC automatically gets  
Dest: VPC CIDR (e.g. 10.0.0.0/16), Target: local

- Anything inisde VPC can communicate directly
 
### Default Route

0.0.0.0/0
 
## NAT Gateway

Outbound Internet access for private subnets

- Prevents inbound internet connections
- Must be in Public Subnet
- Good Design: Each private subnet uses a NAT in the same AZ

![High Availability Internet www M Region Internet I...](Exported%20image%2020260724102837-1.png)  

### Regional NAT Gateway

High available NAT Gateway Associated with VPC

- RNAT has its own Route Tables
- Eliminates need for per-AZ depolyment

![Internet Internet Gateway VPC igw1234 Destination ...](Exported%20image%2020260724102838-2.png)  

## Internet Gateway

An Internet Gateway allows communication between a VPC and the internet

- VPC can have one attached IGW
 
### Egress IGW

IGW for IPv6
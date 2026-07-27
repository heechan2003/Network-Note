# VPC Peering

Privately connect two VPCs using AWS network

- Behave as if they were in the same network
- Must not have overlapping CIDRs
- Not transitive
    - VPC-A -\> VPC-B
    - VPC-B -\> VPC-C
    - A can't talk to C (Not transitive)
- Must update route table in each VPC's subnets

![VPC Peering Region Internet VPC NACL NACL do www P...](Exported%20image%2020260724102808-0.png)  
![1 VPC A VPC Peering A B VPC Peering A C VPC B VPC ...](Exported%20image%2020260724102810-1.png)  

# Transit Gateway

A central Networking Hub (Router for VPCs)

- Hub and Spoke model
- One central Hub
- Transitive Routing Supported
- Replaced CloudHub (Feature of AWS VPN that allows multiple sites to communicate through AWS)

![AWS Direct Connect Gateway Amazon VPC Amazon VPC T...](Exported%20image%2020260724102813-2.png)  

## Transit Gateway + VPN ECMP

ECMP = Equal Cost multi-path routing

- Routing Strategy to allow to forward a packet over multiple best path

![VPC VPC attachment Corporate data center VPC VPC a...](Exported%20image%2020260724102815-3.png)  

## Transit Gateway + Direct Connect

Direct Connect between multiple accounts

![aws AWS Cloud Corporate M Region data center Accou...](Exported%20image%2020260724102816-4.png)
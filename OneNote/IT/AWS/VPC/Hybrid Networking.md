## Site-to-Site VPN

Site-to-Site VPN securely connects an on-premise network to AWS over the public internet

- Deployed quickly

![Route Table Route Propagation enabled VPC Private ...](Exported%20image%2020260724102819-0.png)  

### Customer Gateway (CGW)

Lives on-premises
 
### Virtual Private Gateway (VGW)

Lives in AWS attached to VPC
 
## Direct Connect (DX)

Provides dedicated private connection from a remote network to VPC

- Dedicated connection must be setup between DC and AWS direct connection locations
- Requires Virtual Private Gateway on VPC
- No congestion, High bandwidth
- Hosted: 50Mbps, 500Mbps, 10Gbps
- Dedicated: 1Gbps, 10Gbps

![Region useast1 VPC Corporate data center Private S...](Exported%20image%2020260724102821-1.png)  

### Direct Connection Gateway

Setup direct Connect to one or more VPC in many different regions

![M Region Region useast1 uswest1 VPC VPC Customer n...](Exported%20image%2020260724102826-2.png)  

## Direct Connect + Site-to-Site VPN

![Region useast1 VPC Availability Zone useast1a Corp...](Exported%20image%2020260724102829-3.png)

- Set up Site-to-Site VPN Back up or another Direct Connect
 
## Bastion Host

EC2 instance used as a secure entry point into private subnets

- Only server exposed to the internet while private instances remain inaccessible directly from outside the VPC
- SSH into private EC2 instances
 ![Users SSH VPC Co Public Subnet Security Group Bast...](Exported%20image%2020260724102831-4.png)
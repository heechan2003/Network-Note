# Amazon Machine Image

Customization of an EC2 Instance

- add own software, configuration, operating system, monitoring
- Faster boot / configuration time, all software pre-packaged
- Built for specific region
 
### EC2 instance Launch options

- Public AMI: AWS provided
- own AMI
- AWS marketplace AMI: Sold by other people
 
## AMI Process

- Start an EC2 instance and customize
- Stop Instance for data integrity
- Build AMI - also creates EBS snaptshot
- Launch instances from other AMIs

![Custom AMI USEAST1A Launch USEAST1B Create AMI fro...](Exported%20image%2020260724102750-0.png)  

## Golden AMI

Install applications, OS dependencies and launch EC2 instances from the Golden AMI
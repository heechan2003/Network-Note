# Systems Manager (SSM)

Manage, automate, patch, and remotely access AWS resources

- No SSH access, bastion hosts, or SSH keys needed
- No port 22 needed

![Amazon SNS notification EventBridge trigger Amazon...](Exported%20image%2020260724102457-0.png)  

## Run Command

Execute document(script) - or just run a command

- Across multiple instances
- Execute command to many servers
 
## Patch Manger

Automates process of patching managed instances

- OS, app, security updates
- Supports EC2, on-premise servers

![AWS Console AWS SDK Maintenance Windows run AWSRun...](Exported%20image%2020260724102459-1.png)  

## Maintenance Windows

Defines a schedule for when to perform actions on instances

- OS patching, updating drivers, installing software
 
## Automation

Simplifies common maintenance and deployment tasks of EC2 instances and other AWS resources

- Runbooks: SSM document to define actions performed on EC2 instances or AWS resources

![AWS Console AWS SDK Maintenance Amazon AWS Config ...](Exported%20image%2020260724102503-2.png)  

## Session Manager

Allows Admin to access EC2 instances directly through session manager

- Original Workflow: Admin -\> SSH -\> EC2
    - Requires open inbound ports, bastion hosts, key pairs, public IPs
 
## Parameter Store

Used to store config values, Secrets, Application settings

- Store private values instead of hardcoding them in code
- For configuration values

![Applications Plaintext Encrypted configuration con...](Exported%20image%2020260724102505-3.png)
# CloudFormation

Creates entire AWS environment from code

- Supports Repeatable Deployments
- Used heavily in DR automation
- IaC
 
### CloudFormation - Service Role

IAM Role that allows CloudFormation to CRUD stack resources on your behalf

- Give ability to users to CRUD the stack resources even if they don't have permissions to work with the resources in the stack
 ![x Permissions cloudformation User iamPassRole Temp...](Exported%20image%2020260724102019-0.png)  

## CDK (Cloud Development Kit)

Infrastructure as Code framework that defines AWS resources using programming languages.

- Higher-level tool that uses CloudFormation underneath
 
CDK  
↓  
Generates CloudFormation  
↓  
CloudFormation creates resources
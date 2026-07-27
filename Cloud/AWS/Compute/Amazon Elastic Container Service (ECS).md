---
type: concept
domain: cloud
status: imported
aliases:
  - ECS
  - Elastic Container Service
---

# Amazon Elastic Container Service (ECS)

AWS's native container orchestration service

- Run and scale docker containers in the cloud
 
## Architectural Hierarchy

![[Attachments/Cloud/Amazon Elastic Container Service (ECS)/Exported image 20260724102009-0.png|EC2 Instance ECS Task ECS Task 80443 EC2 Instance ...]]  

### Task Definition

JSON text file that tells ECS exactly how to run container

- Specifies Docker Image name
- How much CPU/memory it needs
- port numbers and environment variables
 
### Task (Container)

Actual Running instance of container created from the Task Definition Blueprint
 
### Service (Manager)

Handles scaling and longevity

- Ensures that exact number of tasks you want are running across multiple AZ
- Service automatically terminates crashed task and launches a new one
- Links tasks directly to an ALB
 
### Cluster (Boundary)

A logical grouping of tasks and services
 
## Launch Type

### AWS Fargate

Serverless

- Define CPU/RAM the task needs
- AWS provisions, patches, and manages the underlying virtual machines entirely in the background

![[Attachments/Cloud/Amazon Elastic Container Service (ECS)/Exported image 20260724102011-1.png|New Docker Container AWS Fargate ECS Cluster]]  

### EC2

Self-Managed

- Provision fleet of traditional EC2 instances into your cluster
- Responsiple for patching the OS, updating ECS agent, scaling the instances

![[Attachments/Cloud/Amazon Elastic Container Service (ECS)/Exported image 20260724102012-2.png|Amazon ECS ECS Cluster New Docker Container EC2 In...]]  

## IAM Roles

![[Attachments/Cloud/Amazon Elastic Container Service (ECS)/Exported image 20260724102013-3.png|EC2 Instance Profile KIDOT ECS EC2 Instance docker...]]  

### Task Execution Role / Instance Profile

(EC2 Launch Type only) Role used by ECS infrastructure agent itself before container boots up

- Used by ECS agent
- give ECS permission to pull docker image from Amazon ECR and push systemlogs to CloudWatch
 
### Task Role

Role belongs to application code running inside the container

- App code inside container needs to read a file from a S3 bucket or write to a DynamoDB table
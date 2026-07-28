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

- Runs OCI-compatible container workloads using ECS services, standalone tasks,
  scheduled tasks, and related capacity options

## Architectural Hierarchy

![[Attachments/Cloud/Amazon Elastic Container Service (ECS)/Exported image 20260724102009-0.png|EC2 Instance ECS Task ECS Task 80443 EC2 Instance ...]]

### Task Definition

JSON text file that tells ECS exactly how to run container

- Specifies Docker Image name
- How much CPU/memory it needs
- port numbers and environment variables

### Task (Container)

A running instantiation of a task definition. A task can contain one or more
cooperating containers; a task is not synonymous with one container.

### Service (Manager)

Handles scaling and longevity

- Maintains desired task count and can distribute tasks across configured
  capacity and Availability Zones
- Service automatically terminates crashed task and launches a new one
- Can register tasks with supported Elastic Load Balancing target groups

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
- Responsible for patching the OS, updating the ECS agent, and scaling the instances

![[Attachments/Cloud/Amazon Elastic Container Service (ECS)/Exported image 20260724102012-2.png|Amazon ECS ECS Cluster New Docker Container EC2 In...]]

## IAM Roles

![[Attachments/Cloud/Amazon Elastic Container Service (ECS)/Exported image 20260724102013-3.png|EC2 Instance Profile KIDOT ECS EC2 Instance docker...]]

### Task Execution Role

Role used by the ECS/Fargate infrastructure on the task's behalf for supported
operations such as pulling private ECR images, retrieving referenced secrets,
and sending logs. It is used by both Fargate and EC2 launch types when those
features require it; application containers do not automatically receive its
credentials.

### EC2 Container Instance Role

For the EC2 launch type, the EC2 instance profile lets the ECS container agent
register and interact with ECS and other configured infrastructure services.

### Task Role

Role whose temporary credentials are delivered to containers in the task for
application AWS API calls. It should be separate from the execution role and
least-privileged.

- App code inside container needs to read a file from a S3 bucket or write to a DynamoDB table

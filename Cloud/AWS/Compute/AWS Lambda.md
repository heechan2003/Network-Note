---
type: concept
domain: cloud
status: imported
aliases:
  - Lambda
---

# AWS Lambda

Virtual Functions (No servers to manage/provision)

- Never hardocde passwords or database credentials into Lambda code

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102027-0.png|Users Log in Static content REST API S3 bucket API...]]  

## Limitations

Execution Timeout: Single Lambda can run for a maximum 15 minutes  
Temporary Storage: Functions have a local ephemeral storage ranging from 512MB to 10GB  
Deployment Size: 50MB zipped, 250MB unzipped

- If app code or dependencies are larger must deploy Lambda as a Docker Container Image
- Cold Start: Delay when AWS creates a new execution environment before running the function
 
## Network

Lambda by default Launched outside own VPC (in AWS-owned VPC)

- Can't access resources in own VPC (RDS, ElastiCache, internal ELB)

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102028-1.png|Default Lambda Deployment aws AWS Cloud Public WWW...]]  

### Lambda in VPC

Must define VPC ID, the subnets and security groups

- Lambda will create an ENI in own subnets

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102029-2.png|Lambda Function Private subnet Lambda Security gro...]]  

## Concurrency

Lambda scales out horizontally by creating new execution enviornments to handle incoming traffic
 
### Reserved Concurrency

Sets a hard limit on the maximum number of concurrent instances a specific function can scale to

- Use this to stop Lambda from scaling so fast that it overwhelms and crashes database
 
### Provisioned Concurrency

Pre-initializes a set number of execution environments so they sit warm and ready

- Completely eliminate Cold starts for latency-sensitive applications
 
## Invocations

### Synchronous (Wait for Response)

Client waits for Lambda to finish and return a value

- If fail, client must handle retry logic
 
### Asynchronous (Fire and Forget)

The Client drops the event and leaves (e.g. Amazon S3 Event, Amazon SNS)

- Lambda automatically retries failed executions 2 more times
 
## Edge Customization

### CloudFront Function

Lightweight Javascript Function

- High-scale, latency sensitive CDN customizations
- Sub-ms startup time, millions of requests/second
- No network file system access (Can't query external APIs or databases)

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102031-3.png|Client Viewer Viewer Request Response CloudFront O...]]  

### Lambda@Edge

Lambda functions written in NodeJS or Python

- Scales to 1000s of requests/second
- Full Network Access (Can call external APIs, fetch DynamoDB data, etc)

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102035-4.png|Client Viewer Viewer Request Response CloudFront O...]]  

## RDS Proxy

Improves scalability by pooling and sharing DB connections

- If Lambda function directly access databse, they may open too many connections under high load
- Lambda functions must be deployed in own VPC (RDS proxy never publicly accessible)

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102037-5.png|VPC Lambda functions ... Private subnet RDS Proxy ...]]  

## AWS Step Functions

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102038-6.png|RIDUTION Stephane Madrek www In Progress Succeeded...]]

Build Serverless visual workflow to orchestrate Lambda functions

- Sequence, Parellel, Conditions, Timeouts, Error handling
- Can Integrate with EC2, ECS, On-Premises Servers, API Gateway, SQS queues etc
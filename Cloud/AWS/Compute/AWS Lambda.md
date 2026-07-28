---
type: concept
domain: cloud
status: imported
aliases:
  - Lambda
sources:
  - https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html
  - https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html
---

# AWS Lambda

Managed event-driven compute for running function code or supported container
images. Customers do not manage Lambda's standard execution hosts, but remain
responsible for code, dependencies, identity, data, configuration, quotas, and
downstream capacity.

- Never hardcode passwords or database credentials in code or environment
  configuration; retrieve and authorize access to managed secrets at runtime

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102027-0.png|Users Log in Static content REST API S3 bucket API...]]

## Limitations

Execution timeout: A standard function invocation can run for at most 900
seconds (15 minutes).

Temporary storage: `/tmp` is configurable from 512 MB to 10,240 MB per
execution environment and is ephemeral, although a warm environment can retain
files between invocations.

ZIP package: Up to 50 MB for direct API/SDK upload and 250 MB uncompressed,
including layers and custom runtimes. Larger ZIP archives can be uploaded
through S3 but the 250 MB uncompressed limit still applies. Container images
can be up to 10 GB uncompressed.

- A container image is one option when the ZIP uncompressed limit is too small;
  refactoring dependencies or using another compute service can also be better
- Cold Start: Delay when AWS creates a new execution environment before running the function

## Network

By default, a function runs in a Lambda-managed VPC with outbound access to
public endpoints according to service configuration.

- It cannot directly route to private addresses in the customer's VPC unless
  VPC connectivity is configured

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102028-1.png|Default Lambda Deployment aws AWS Cloud Public WWW...]]

### Lambda in VPC

Select subnets and security groups in the customer VPC.

- Lambda uses service-managed Hyperplane ENIs for subnet/security-group
  combinations. Placing a function in a public subnet does not itself assign a
  public IP; Internet egress normally needs suitable routing through NAT or
  private service endpoints

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102029-2.png|Lambda Function Private subnet Lambda Security gro...]]

## Concurrency

Lambda scales horizontally by creating or reusing execution environments,
subject to regional concurrency, per-function scaling, and invocation-rate
quotas.

### Reserved Concurrency

Reserves part of the account concurrency pool for a function and also caps that
function at the reserved value. Setting it to zero throttles the function.

- Use this to stop Lambda from scaling so fast that it overwhelms and crashes database

### Provisioned Concurrency

Pre-initializes a set number of execution environments so they sit warm and ready

- Reduces initialization latency for the configured versions/aliases and
  provisioned level. Cold starts can still occur above provisioned capacity or
  when an environment is reset

## Invocations

### Synchronous (Wait for Response)

Client waits for Lambda to finish and return a value

- If fail, client must handle retry logic

### Asynchronous (Fire and Forget)

The caller queues the event and does not wait for the function response (for
example, an SNS-triggered asynchronous invocation).

- For function errors, Lambda's default asynchronous policy retries twice, but
  maximum retry attempts and maximum event age are configurable; throttling and
  system-error retries follow different timing
- Source services can have their own delivery/retry behavior, so end-to-end
  processing must be idempotent and should use destinations or dead-letter
  handling where appropriate

## Edge Customization

### CloudFront Function

Lightweight Javascript Function

- High-scale, latency-sensitive viewer-request/response customization
- Runs in a restricted JavaScript runtime with no network access, filesystem,
  or arbitrary AWS SDK calls; CloudFront KeyValueStore is a distinct supported
  feature

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102031-3.png|Client Viewer Viewer Request Response CloudFront O...]]

### Lambda@Edge

Lambda functions written in NodeJS or Python

- Runs supported Node.js or Python functions at CloudFront edge locations with
  event-type-specific limits
- Can make network calls to reachable public endpoints, but Lambda@Edge does
  not support VPC attachment and has substantial Lambda feature restrictions

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102035-4.png|Client Viewer Viewer Request Response CloudFront O...]]

## RDS Proxy

Improves scalability by pooling and sharing DB connections

- Direct database access from many concurrent environments can exhaust database
  connections
- Lambda functions must be deployed in own VPC (RDS proxy never publicly accessible)

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102037-5.png|VPC Lambda functions ... Private subnet RDS Proxy ...]]

## AWS Step Functions

![[Attachments/Cloud/AWS Lambda/Exported image 20260724102038-6.png|RIDUTION Stephane Madrek www In Progress Succeeded...]]

Managed workflow service for orchestrating AWS services, activities, and
application logic; workflows are not limited to Lambda.

- Sequence, parallel branches, conditions, timeouts, retries, and error handling
- Can Integrate with EC2, ECS, On-Premises Servers, API Gateway, SQS queues etc

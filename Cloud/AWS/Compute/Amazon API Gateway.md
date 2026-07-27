---
type: concept
domain: cloud
status: imported
aliases:
  - API Gateway
---

# Amazon API Gateway

Fully managed service that makes it easy for developers to create, publish, maintain, monitor and secure APIs at any scale

![[Attachments/Cloud/Amazon API Gateway/Exported image 20260724102043-0.png|REST API PROXY REQUESTS CRUD Client API Gateway La...]]  

## Endpoint Type

Edge Optimized: Default, For global clients, requests routed through the CloudFront Edge locations

- API Gateway still lives in only one region
 
Regional: For clients within same region

- Could manually combine with CloudFront
 
Private: Can only be accessed from own VPC using interface VPC endpoint (ENI)

- Use resource policy to define access
 
## API Type

### REST API

Built for Advanced and enterprise features

- Supports Private Endpoints
- Supports API Keys. request validation and usage plans
 
### HTTP API

Built for Low latency and Low Cost

- Public Endpoints only
- Basic Routing/CORS only
 
## Caching

API gateway can cache response from backend for a specified TTL

- If million users ask for same data, API gateway serves it from memory without hitting backend
 
## Throttling

Prevents backends from being overwhelmed by traffic spikes or malicious Denial of Service (DoS) attacks

- Set Limit on Request Per Second (RPS)
 
## Authorization

### IAM Permissions

#### Best for internal AWS callers
 
### Amazon Cognito

Give Users an Identity to interact with web or mobile app
 
**Amazon Cognito User Pools**

#### Best for consumer-facing apps, Users log into Cognito, get a token, and API Gateway automatically validates that token before letting them through

- Simple Login: username/password, MFA

![[Attachments/Cloud/Amazon API Gateway/Exported image 20260724102045-1.png|Cognito User Pools Authenticate Cognito User Pools...]]  

**Amazon Cognito Identity Pools (Federated Identities)**  
Get identities for users so they obtain temporary AWS credentials

- User source can be Cognito User Pools, 3rd party logins etc
- Users then access AWS services directly or through API Gateway

![[Attachments/Cloud/Amazon API Gateway/Exported image 20260724102047-2.png|Login and Get Token G f Web Mobile Exchange token ...]]  

### Lambda Authorizers (Custom)

#### Best if you need to check credentials against a 3rd-party OAuth Provider or a custom external database

- API gateway passes the bearer token to a custom Lambda function to verify access
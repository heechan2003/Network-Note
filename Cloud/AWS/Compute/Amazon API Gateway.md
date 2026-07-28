---
type: concept
domain: cloud
status: reviewed
aliases:
  - API Gateway
sources:
  - https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-vs-rest.html
  - https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-execution-service-limits-table.html
---

# Amazon API Gateway

Managed service for creating and operating REST, HTTP, and WebSocket APIs.
Features, endpoint types, quotas, and pricing differ by API type.

![[Attachments/Cloud/Amazon API Gateway/Exported image 20260724102043-0.png|REST API PROXY REQUESTS CRUD Client API Gateway La...]]

## Endpoint Type

For REST APIs:

**Edge-optimized:** Uses an API Gateway-managed CloudFront distribution for
geographically distributed clients.

- API Gateway still lives in only one region

**Regional:** Regional endpoint that can serve any reachable client and can be
placed behind a customer-managed CloudFront distribution.

**Private:** REST API reachable through allowed interface VPC endpoints and
private connectivity.

- Use resource policy to define access

HTTP APIs use Regional endpoints; endpoint options are not identical across API
types.

## API Type

### REST API

Feature-rich API type with request/response transformation, API keys and usage
plans, caching, validation, and private API endpoints.

- API keys identify usage-plan clients but are not an authentication mechanism;
  use IAM, JWT/OIDC/Cognito, Lambda authorizers, or another appropriate
  authentication control

### HTTP API

Lower-cost, lower-latency API type for common HTTP proxy and serverless use
cases.

- Public Endpoints only
- Supports routing, CORS, JWT/OIDC authorizers, Lambda authorizers, mutual TLS,
  private integrations through VPC links, custom domains, and other features
- Does not have every REST API feature, such as REST API caching, API keys, and
  usage plans; compare current feature tables before choosing

### WebSocket API

Maintains bidirectional WebSocket connections and routes messages to
integrations. Connection duration, payload, idle timeout, and throughput quotas
must be designed explicitly.

## Caching

REST API stages can use a provisioned cache with configurable TTL and cache
keys. HTTP APIs do not provide the same API Gateway cache feature.

- If million users ask for same data, API gateway serves it from memory without hitting backend

## Throttling

Account, stage, route/method, and usage-plan throttles can reduce traffic
spikes, but throttling is best-effort and is not a complete denial-of-service
control.

- Set Limit on Request Per Second (RPS)

## Authorization

### IAM Permissions

#### Best for internal AWS callers

### Amazon Cognito

Give Users an Identity to interact with web or mobile app

**Amazon Cognito User Pools**

#### Common for consumer-facing apps

After users authenticate, configure the relevant Cognito user-pool or JWT
authorizer so API Gateway validates token issuer, audience/scopes, signature,
and expiry. Token validation is not automatic merely because Cognito exists.

- Simple Login: username/password, MFA

![[Attachments/Cloud/Amazon API Gateway/Exported image 20260724102045-1.png|Cognito User Pools Authenticate Cognito User Pools...]]

**Amazon Cognito Identity Pools (Federated Identities)**
Get identities for users so they obtain temporary AWS credentials

- User source can be Cognito User Pools, 3rd party logins etc
- Users then access AWS services directly or through API Gateway

![[Attachments/Cloud/Amazon API Gateway/Exported image 20260724102047-2.png|Login and Get Token G f Web Mobile Exchange token ...]]

### Lambda Authorizers (Custom)

#### Custom authorization logic

- API Gateway passes configured identity/request data to a Lambda authorizer,
  which returns an authorization result. Prefer native JWT authorizers when
  they meet the requirement to reduce latency and custom security code

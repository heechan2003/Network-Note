---
type: concept
domain: cloud
status: imported
aliases:
  - Cost
  - AWS Cost Management
sources:
  - https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html
  - https://docs.aws.amazon.com/cost-management/latest/userguide/ce-what-is.html
  - https://docs.aws.amazon.com/cur/latest/userguide/what-is-cur.html
  - https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html
  - https://docs.aws.amazon.com/compute-optimizer/latest/ug/what-is-compute-optimizer.html
---

# AWS Billing and Cost Management

## Budget

AWS Budgets tracks cost, usage, reservation, or Savings Plans thresholds and
can alert on actual or forecast values.

- Billing data is not real time, so budget alerts are not a hard spending cap
  and can arrive after usage occurs.
- Budget actions can require approval or run automatically, and supported
  actions include applying IAM policies or service control policies and
  targeting certain EC2 or RDS resources.

## Cost Explorer

Cost Explorer analyzes historical cost and usage, reservations and Savings
Plans, and forecasts.

- Granularity and lookback vary by data type and enabled features; hourly and
  resource-level data are not universally available for every service.
- Common dimensions include service, account, Region, usage type, and activated
  cost-allocation tags.

## Cost and Usage Report (CUR)

AWS Cost and Usage Reports provide detailed cost and usage line items.

- Reports are delivered to S3 and support CSV; Data Exports also supports
  curated export tables and Parquet.
- Data can be hourly, daily, or monthly and is updated at least daily. Current
  period values remain estimates until billing is finalized.

## Organization

AWS Organizations centrally manages multiple AWS accounts and supports
consolidated billing in the management account.

- Eligible usage can aggregate for volume pricing, Reserved Instance, and
  Savings Plans benefits, but sharing and discount rules vary by service and
  can be configured or constrained.

## Compute Optimizer

AWS Compute Optimizer analyzes utilization and configuration to recommend
rightsizing for supported resource types.

- Supported resources include EC2 instances and Auto Scaling groups, EBS
  volumes, Lambda functions, ECS services on Fargate, and selected database and
  licensing resources.
- Recommendations are inputs to engineering decisions, not guarantees; validate
  performance, resilience, and licensing requirements before applying them.

## Pricing Calculator

Web-based planning tool to estimate the cost for architecture before building

- Pre-deployment
- Exportable

## Trusted Advisor

Provides best-practice checks and recommendations across cost optimization,
performance, security, fault tolerance, operational excellence, and service
quotas. Available checks and automated features depend on the AWS Support plan.

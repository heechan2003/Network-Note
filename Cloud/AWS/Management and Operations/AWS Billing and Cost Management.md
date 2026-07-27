---
type: concept
domain: cloud
status: imported
aliases:
  - Cost
  - AWS Cost Management
---

# AWS Billing and Cost Management

## Budget

Tool that allows to set custom budgets to track cost or usage and receive alert when exceed threshold

- Proactive service (sends alerts before or at the the moment limit is hit)
- Budget Actions: Automate responses (apply IAM policy or Service Control policy)
 
## Cost Explorer

Visual tool used to view and analyze historical spending, identify trends and forecast future costs

- Shows daily, hourly, monthly data
- Filtering: Service, Region, Instance type, cost allocation tags
 
## Cost and Usage Report (CUR)

Comprehensive and detailed dataset for AWS costs and usage available

- Delivers CSV or Parquet file to S3 bucket
- Metadata about services, pricing, tags at horly daily level
 
## Organization

Central management feature that allows you to consolidate payment for multiple AWS accounts under on management account

- Volume discount: All accounts in organization as one
 
## Compute Optimizer

ML based service that analyzes resource utilization to recommend optimal AWS resource

- Analyzes EC2 instances, EBS volumes, Lambda functions, and Fargate
- Identifies Over-provisioned or Under-Provisioned
 
## Pricing Calculator

Web-based planning tool to estimate the cost for architecture before building

- Pre-deployment
- Exportable
 
## Trusted Advisor

Provides best-practice checks for cost, security, performance, fault tolerance, and service limits

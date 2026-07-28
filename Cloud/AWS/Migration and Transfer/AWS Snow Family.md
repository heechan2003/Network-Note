---
type: concept
domain: cloud
status: imported
aliases:
  - Snow Family
sources:
  - https://docs.aws.amazon.com/snowball/latest/developer-guide/snowball-edge-availability-change.html
---

# AWS Snow Family

The AWS Snow Family historically provided rugged appliances for offline data
transfer and disconnected or edge compute.

## Availability

AWS Snowball Edge is no longer available to new customers. With that change,
AWS no longer offers any Snow Family device for new customers to order.
Existing Snowball Edge customers can continue using the service.

AWS recommends evaluating:

- AWS DataSync for online transfers
- AWS Data Transfer Terminal or partner solutions for physical transfers
- AWS Outposts for edge computing

The appropriate transfer method depends on data volume, available bandwidth,
network reliability, location, security requirements, and migration deadline.

![[Attachments/Cloud/AWS Snow Family/Exported image 20260724102534-0.png|Direct upload to S3 www 10Gbits client Amazon S3 b...]]

## Historical Edge-Compute Capability

Supported Snowball Edge configurations can process data locally where it is
generated, including in disconnected environments. Available compute and
storage features depend on the device type and configuration.

- Do not design a new deployment around ordering Snow Family hardware unless
  AWS has confirmed that the account is an eligible existing customer.

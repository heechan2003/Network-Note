---
type: concept
domain: cloud
status: reviewed
aliases:
  - CloudTrail
sources:
  - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html
  - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-management-events-with-cloudtrail.html
  - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html
  - https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-lake-service-availability-change.html
---

# AWS CloudTrail

AWS CloudTrail records supported account and resource activity as events for
auditing, governance, operations, and security investigations.

- CloudTrail event history is available by default and contains the previous 90
  days of management events in each Region.
- Event coverage depends on the AWS service, event type, and logging
  configuration; CloudTrail does not promise to record every internal action or
  every API call.
- Create a trail for ongoing delivery to S3 and optional CloudWatch Logs.

![[Attachments/Cloud/AWS CloudTrail/Exported image 20260724102514-0.png|User DeleteTable API Call Log API call event alert...]]

## Events

Event history retains management events for 90 days. Use a trail for longer
retention in S3. CloudTrail Lake is closed to new customers as of May 31, 2026;
existing customers can continue using it, while AWS directs new similar
analytics designs toward CloudWatch.

### Management Events

Control-plane operations that configure or manage AWS resources.

- Included in event history by default.
- Examples include creating an IAM user or changing an EC2 security group.

### Data Events

High-volume resource-level operations.

- Disabled by default
- Examples include S3 object operations and Lambda `Invoke` calls.
- Configure selectors on a trail to capture the required resources while
  controlling volume and cost.

### Insights Events

CloudTrail Insights identifies unusual rates of supported write-management API
calls or API error responses relative to a baseline.

- Insights must be enabled on a trail or eligible event data store and incurs
  charges. A finding is an anomaly indicator, not proof of compromise.

---
type: concept
domain: cloud
status: imported
aliases:
  - CloudWatch
sources:
  - https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html
  - https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch-metrics-basic-detailed.html
  - https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Metric-Streams.html
  - https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/Subscriptions.html
  - https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_QuerySyntax.html
---

# Amazon CloudWatch

Amazon CloudWatch collects and analyzes metrics, logs, traces, events, and
synthetic observations for AWS and other workloads. It supports dashboards,
alarms, investigations, and automated responses.

## CloudWatch Metrics

Numerical data points over time

Metric frequency varies by service and metric. For EC2, basic monitoring
publishes selected metrics every five minutes and paid detailed monitoring
publishes them every minute. This five-versus-one-minute distinction is not a
universal CloudWatch rule.

### CloudWatch Agent

The unified CloudWatch agent collects supported operating-system metrics,
traces, and logs from EC2, on-premises servers, and other hosts.

- Default EC2 metrics are hypervisor-level and do not include guest metrics
  such as memory use or disk-space utilization.

**Logs Agent**
Legacy agent that sends logs only; use the unified agent for current
deployments.

**Unified Agent**
Collects additional system-level metrics such as memory, disk, and selected
process information.

- Collect logs to send to CloudWatch Logs
- Supports configurable metric dimensions and collection intervals.

### CloudWatch Metric Streams

Continuously sends metric updates with near-real-time delivery. Streams can use
Amazon Data Firehose, quick S3 setup, or supported partner integrations, and
support JSON or OpenTelemetry formats.

![[Attachments/Cloud/Amazon CloudWatch/Exported image 20260724102509-0.png|CloudWatch Metrics Stream nearrealtime Kinesis Dat...]]

## CloudWatch Alarms

Alarms evaluate a metric or metric-math expression over configured periods and
change state when conditions are met. Missing-data treatment and evaluation
periods are part of the alarm's behavior.

### Services

Amazon SNS: Send email or message to an admin
EC2 Auto Scaling: Trigger policy to add or remove servers
EC2 Actions: Automatically recover, reboot, or terminate an EC2 instance if it fails a system status check

### Composite Alarms

Monitoring states of multiple other alarms

- CloudWatch alarm on single metric
- AND and OR conditions

![[Attachments/Cloud/Amazon CloudWatch/Exported image 20260724102510-1.png|Composite Alarm monitor CPU ALARM 000 EC2 Instance...]]

## CloudWatch Logs

CloudWatch Logs stores log events sent by applications, agents, and supported
AWS service integrations. AWS services do not all log there automatically.

- Subscriptions can send a near-real-time feed to Kinesis Data Streams, Amazon
  Data Firehose, or Lambda, and can support delivery to OpenSearch.
- Export tasks copy historical data to S3. For continuous S3 archival, AWS
  recommends subscriptions rather than repeated export tasks.

### CloudWatch Log Sources

Examples include Lambda execution logs, VPC Flow Logs, and Route 53 query logs
when their respective logging features are enabled and configured for a
CloudWatch Logs destination.

### CloudWatch Logs Insights

Interactive analysis using Logs Insights QL. CloudWatch also supports OpenSearch
PPL and SQL in supported query experiences; syntax and features vary by log
class and language.

- Search and analyze log data

### CloudWatch Logs Subscriptions

Provide a near-real-time feed of matching log events for processing and
analysis.

- Destinations include Kinesis Data Streams, Amazon Data Firehose, and Lambda.
- A subscription filter selects events delivered to the destination.
- Delivery is at least once and duplicate events can occur; retryable failures
  are retried for a limited period.

![[Attachments/Cloud/Amazon CloudWatch/Exported image 20260724102512-2.png|realtime OpenSearch Service Lambda near logs realt...]]

### Metric filters

Scans incoming text logs for specific words and turns them into numerical metrics

## CloudWatch Synthetics (Canaries)

Runs configurable canaries using supported runtimes to test endpoints and user
journeys on a schedule.

- Canaries can exercise websites and APIs, publish metrics, capture artifacts,
  and integrate with alarms.
- Runtime support changes over time; keep canaries on supported runtime
  versions.

## CloudWatch Insights

Container Insights: metrics and logs for supported container platforms;
installation and agent requirements depend on ECS, EKS, Kubernetes, or
Fargate.

- Metrics and Logs

Lambda Insights: Detailed Metrics to troubleshoot serverless applications
Contributor Insights: identify top contributors from structured log data.
Application Insights: Automatic Dashboard to troubleshoot your application and related AWS services

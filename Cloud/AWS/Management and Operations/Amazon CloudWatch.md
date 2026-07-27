---
type: concept
domain: cloud
status: imported
aliases:
  - CloudWatch
---

# Amazon CloudWatch

Central System responsible for monitoring, logging and alerting across entrie AWS infrastructure

- Watches Performance
 
## CloudWatch Metrics

Numerical data points over time
 
**Standard Monitoring**: Metrics collected every 5 minutes  
**Detailed Monitoring:** Metrics are collected every 1 minute
 
### CloudWatch Agent

Agent installed in the instance to track memory

- AWS can only see outside of an EC2 instance by default (can't see the operating system)
 
**Logs Agent**  
Old version of the agent / only send CloudWatch Logs
 
**Unified Agent**  
Collect additional system-level metrics such as RAM, processess, etc

- Collect logs to send to CloudWatch Logs
- Memory utilizations
 
### CloudWatch Streams

Stream CloudWatch Metrics to destination of choice with near real-time delviery and low latency

![[Attachments/Cloud/Amazon CloudWatch/Exported image 20260724102509-0.png|CloudWatch Metrics Stream nearrealtime Kinesis Dat...]]

## CloudWatch Alarms

Alarms continuously watch a specific metric and trigger an automated action if the metric crosses a defined threshold
 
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

CloudWatch is the default storage destination for text-based log files across AWS

- Sends Logs to S3, Data Streams / Firehouse, Lambda, OpenSearch
 
### CloudWatch Log Sources

Natively stores VPC flow logs, AWS Lambda execution logs, Route 53 DNS query logs
 
### CloudWatch Logs Insights

A feature that lets you run interactive queries (like SQL) against log data

- Search and analyze log data
 
### CloudWatch Logs Subscriptions

Get a real-time log events from CloudWatch Logs for prcoessing and Analysis

- Send to Kinesis Data Streams/Firehous or Lambda
- Subscription filter: Filter which logs are event delivered to your destination

![[Attachments/Cloud/Amazon CloudWatch/Exported image 20260724102512-2.png|realtime OpenSearch Service Lambda near logs realt...]]

### Metric filters

Scans incoming text logs for specific words and turns them into numerical metrics
 
## CloudWatch Synthetics (Canaries)

Creates configurable Node.js or Python scripts that simulates user behavior

- Naviage web app, click buttons, load pages exactly like a real customer world
- Application Endpoints, Websites and APIs
 
## CloudWatch Insights

Container Insights: ECS, EKS, Kubernetes on EC2, Fargate needs agent for Kubernetes

- Metrics and Logs

Lambda Insights: Detailed Metrics to troubleshoot serverless applications  
Contributors Insights: Find Top-N Contributors through CloudWatch Logs  
Application Insights: Automatic Dashboard to troubleshoot your application and related AWS services

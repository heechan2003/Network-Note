---
type: concept
domain: cloud
status: imported
aliases:
  - VPC Observability
  - Observability (AWS VPC)
sources:
  - https://docs.aws.amazon.com/vpc/latest/userguide/flow-log-records.html
  - https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-limitations.html
  - https://docs.aws.amazon.com/vpc/latest/mirroring/traffic-mirroring-how-it-works.html
  - https://docs.aws.amazon.com/vpc/latest/mirroring/traffic-mirroring-targets.html
---

# Amazon VPC Observability

## Flow Logs

Records metadata about IP flows to and from supported network interfaces. Flow
logs aggregate data and publish it asynchronously; they are not packet captures
or a guaranteed real-time feed.

- Entire VPC: VPC Flow Logs
- Single Subnet: Subnet Flow Logs
- Single ENI: Elastic Network Interface (ENI) Flow Logs

### Storage

S3: Long term storage, Athena Analysis, Compliance
CloudWatch Logs: Operational monitoring
Amazon Data Firehose: Delivery to supported destinations

### Information

- Source IP, destination IP
- Source port, destination port
- Protocol
- Packet Count
- Bytes transferred
- ACCEPT / REJECT
- Custom formats expose many additional fields

Flow Logs do not capture every class of traffic, can contain skipped records,
and are delivered on a best-effort basis. Check the documented limitations
before using them as an audit or accounting source.

## Traffic Mirroring

Copies filtered inbound and outbound packets from a supported source network
interface and encapsulates them in VXLAN for analysis.

- Targets can be another network interface, a Network Load Balancer, or a
  Gateway Load Balancer endpoint
- Captures packet content for deeper visibility, subject to filters, packet
  size, source support, routing, and the fact that inbound traffic dropped
  before the mirror point is not mirrored
- Mirrored packets can arrive out of order and mirroring should be monitored
  for drops

---
type: concept
domain: cloud
status: imported
aliases:
  - Global Accelerator
sources:
  - https://docs.aws.amazon.com/global-accelerator/latest/dg/introduction-how-it-works.html
  - https://docs.aws.amazon.com/global-accelerator/latest/dg/about-endpoints.html
---

# AWS Global Accelerator

Improves the network path and availability for supported TCP and UDP
applications by giving clients static anycast entry points into the AWS global
network.

- TCP termination at the edge: For TCP listeners, Global Accelerator terminates
  the client connection at an edge location and establishes a connection to
  the endpoint
- Health checks and failover: A standard accelerator monitors supported
  endpoints and directs new connections away after it determines that an
  endpoint is unhealthy. Existing connections and health-detection intervals
  mean this is not literally instant
- Endpoint types: Standard accelerators support Application Load Balancers,
  Network Load Balancers, EC2 instances, and Elastic IP addresses
- Traffic dials limit the portion of traffic already directed to an endpoint
  group; endpoint weights distribute traffic within a group. They are not
  direct global percentage splits
- Common uses include gaming, non-HTTP protocols, static IP allow-listing, and
  multi-Region TCP or UDP applications

![[Attachments/Cloud/AWS Global Accelerator/Exported image 20260724102335-0.png|America Edge location Europe Private AWS Public AL...]]

## Operation

### Anycast IP addresses

An IPv4 accelerator receives two static IPv4 addresses. A dual-stack
accelerator receives two static IPv4 and two static IPv6 addresses.

- The addresses are advertised from the AWS edge network
- A user connects to a nearby available edge location through those addresses

### Fast Lane

The client-to-edge segment still uses the client's network and the internet.
After ingress, traffic spends more of its path on the AWS global network to
reach a healthy endpoint.

- This reduces public-internet hops; it does not remove the public internet
  from the complete client path

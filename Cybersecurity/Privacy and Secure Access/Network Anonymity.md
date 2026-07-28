---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Anonymity
---

# Network Anonymity

Network anonymity separates an observed action from a real-world or network
identity within a defined adversary model. It is not a single binary property.

- Sender anonymity, receiver anonymity, unlinkability, pseudonymity, and
  location hiding are different goals
- An observer can still infer identity through endpoint compromise,
  authentication, application data, browser fingerprinting, timing/volume
  correlation, or operational mistakes
 ![[Attachments/Cybersecurity/Network Anonymity/Exported image 20260724140928-0.png|Its trafficanalysis Human rights Its reachability!...]]

## Single Relay

A single relay learns both the client and destination and is a single point of
observation, compromise, policy failure, and availability failure. Encryption
to the destination can protect content from the relay, but not this connection
metadata.
 ![[Attachments/Cybersecurity/Network Anonymity/Exported image 20260724140930-1.png|Simplest design Single relay Commercial proxy prov...]]

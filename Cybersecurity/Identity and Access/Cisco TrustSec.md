---
type: concept
domain: cybersecurity
status: draft
aliases:
  - TrustSec
---

# Cisco TrustSec
Segmentation by group tags instead of VLANs, subnets, and IP-based ACLs

## TrustSec Frame
![[Cisco TrustSec-img-20261003-233837.png]]

**Security Group Tag (SGT)**
16-bit numeric tag representing a role (e.g employee, guest, server type)
- Policy follows the group / does not change when a device's IP address or location changes
- Endpoints never see their SGT / only network devices apply it
- Called scalable group tag in [[Networking/Layer 3/Software-Defined Access (SD-Access)#Scalable Group|SD-Access]]

## Ingress Classification
Assigns an SGT when traffic enters the TrustSec network
- Dynamic: [[Cybersecurity/Identity and Access/Authentication Servers#Cisco Identity Services Engine (ISE)|ISE]] returns the SGT as an authorization result after 802.1X, MAB, or web authentication
- Static: Mapped on the network device by IP address, subnet, VLAN, or port
	- used where endpoints do not authenticate

## Propagation
Carries the SGT from the classification point to the enforcement point
- Inline tagging: Switch inserts the SGT into the Ethernet frame
	- every hop needs hardware support / device without it drops tagged frames
- SGT Exchange Protocol (SXP): TCP-based protocol that sends IP-to-SGT bindings from speaker to listener for devices that cannot tag inline
- In SD-Access, the SGT travels inside the VXLAN-GPO header between fabric nodes

## Egress Enforcement
Applies policy where traffic leaves the TrustSec network based on source and destination SGTs
- Security Group ACL (SGACL): Enforced on switches and routers
	- Defined in ISE as a matrix of source SGT by destination SGT
- Security Group Firewall (SGFW): Tag-based rules enforced on a firewall

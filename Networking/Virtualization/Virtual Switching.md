---
type: concept
domain: networking
status: draft
aliases:
  - vSwitch
  - Virtual Switch
sources:
  - "https://www.openvswitch.org/"
  - "https://docs.docker.com/engine/network/drivers/bridge/"
  - "https://docs.openvswitch.org/en/latest/intro/install/dpdk/"
---

# Virtual Switching
![[Virtual Machine-img-20261002-222514.png]]
Virtual switch (vSwitch): Software Layer 2 switch inside a hypervisor that connects VMs to each other and to the physical network
- Each VM's virtual NIC (vNIC) connects to a vSwitch port
- Server's physical NICs (pNICs) act as the vSwitch's uplinks to physical switch
	- Uplinks are usually 802.1Q trunks / vSwitch tags each VM's traffic with the VLAN assigned to its port
- Traffic between VMs on the same vSwitch stays inside host and never reaches physical network
- Example: Open vSwitch (OVS)

**Multiple vSwitches**
Host can run several vSwitches
- No direct path between vSwitches on same host: traffic between them must pass through a VM connected to both (e.g. virtual firewall)
- Each pNIC belongs to one vSwitch only: vSwitch without pNIC uplink is isolated internal network for VMs on that host

## Distributed Virtual Switching
Combines the vSwitches of all hosts in a cluster into one logical switch
- Management plane centralized (e.g. vCenter for vSphere Distributed Switch)
	- each host keeps a data-plane switch
	- consistent across the cluster
- VM's network policy and statistics follow it during live migration to another host
![[Virtual Switching-img-20261002-234834.png]]

## Container Bridging
Containers connect through a virtual bridge (vSwitch on the container host)
- Docker creates the `docker0` bridge by default with subnet 172.17.0.0/16
- Each container gets a [[Foundations/Operating Systems/Linux Networking#Virtual Ethernet (veth)|veth pair]]: `eth0` inside the container, other end on the bridge
- Containers on the same host communicate through the bridge
- Containers on other hosts are unreachable by default
	- need routing or [[Networking/Virtualization/Overlay Networking|overlay network]]

## High-Performance I/O
Software vSwitch costs CPU: Every received packet interrupts the CPU and is copied through the hypervisor
- Becomes the bottleneck with high-speed NICs and small packets (e.g. VNFs forwarding traffic)
- Each technique below requires a pNIC that supports it

| Technique       | How It Works                                                                                         | Trade-off                                                               |
| --------------- | ---------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| OVS-DPDK        | OVS runs in user space and polls the pNIC with dedicated CPU cores instead of waiting for interrupts | Polling cores are reserved for packet processing                        |
| PCI passthrough | Entire pNIC is assigned directly to one VM / bypasses the hypervisor and vSwitch                     | pNIC cannot be shared / number of VMs limited by number of pNICs        |
| SR-IOV          | One pNIC is split into multiple virtual functions (VFs), each assigned directly to a VM              | Bypasses the vSwitch, so its switching and policy features do not apply |

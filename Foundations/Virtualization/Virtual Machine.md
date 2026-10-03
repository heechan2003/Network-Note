---
type: concept
domain: foundations
status: draft
aliases:
  - Virtual Machines
  - VM
  - Hypervisors and Virtual Machines
sources:
  - "https://www.linux-kvm.org/page/Main_Page"
---

# Virtual Machine
Software-defined computer with its own virtual hardware, guest OS, and applications
- Server virtualization runs several isolated VMs on one physical server, managed by a hypervisor
- Shared Failure Domain: hypervisor or physical host failure takes down every VM on that host

**Motivation**
- Multi-core CPUs and cheaper, larger memory left most servers under-utilized
- Virtualization consolidates many workloads onto fewer physical servers
- VM behaves like a physical server, so existing management, monitoring, and security tools and skills still apply

### Virtual Hardware
Each VM is allocated its virtual hardware when it is created
- vCPU, virtual memory, virtual disk, virtual NIC (vNIC)
- Virtual disk and configuration are files on the host
	- makes snapshots, clones, and templates possible

**Guest OS**
Runs on virtual hardware as if physical
- Storage: Minimal Linux server VM uses gigabytes of disk
- Memory and CPU: Each guest kernel and its services consume resources
- Startup: VM boots firmware, a kernel, and services taking seconds to minutes

### VM Networking
VMs reach the network through vNICs attached to a [[Networking/Virtualization/Virtual Switching|virtual switch]] inside the hypervisor

## Hypervisor
Virtualization software that runs on the physical server creating VMs and sharing the physical CPU, memory, storage, and network among them
![[Virtual Machine-img-20261002-210151.png]]

### Type 1 Hypervisor
Bare-metal: No general-purpose OS underneath
- less overhead and more resources available to VMs
- Type 1 still has a minimal kernel of its own
- KVM is a Linux kernel module that turns the Linux kernel itself into the hypervisor
- Used in Data center and production hosts
- Examples: VMware ESXi, Microsoft Hyper-V, KVM, Xen

### Type 2 Hypervisor
Hosted: Host OS mediates hardware access
- VMs compete with ordinary host applications
- Used in Desktops, laptops, and labs
- Examples: Oracle VirtualBox, VMware Workstation, Parallels

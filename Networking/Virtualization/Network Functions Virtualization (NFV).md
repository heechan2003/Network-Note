---
type: concept
domain: networking
status: draft
aliases:
  - NFV
  - ETSI NFV
sources:
  - "https://www.etsi.org/technologies/nfv"
  - "https://www.etsi.org/deliver/etsi_gs/NFV/001_099/002/01.02.01_60/gs_NFV002v010201p.pdf"
  - "https://www.etsi.org/deliver/etsi_gs/NFV-MAN/001_099/001/01.01.01_60/gs_NFV-MAN001v010101p.pdf"
---

# Network Functions Virtualization (NFV)
Runs network functions as software on servers instead of dedicated appliances
- Network function (NF): Function network appliances perform (e.g. routing, firewalling, load balancing, intrusion detection)
- Traditional appliances tightly couple vendor hardware and software: function cannot run without its hardware

## Virtual Network Function (VNF)
Software version of a network function running as VM or container
- Faster deployment: A new function launches as a VM without ordering and installing hardware / shorter time to market
- Elastic scaling
- Lower cost: Less rack space and power / reduced capital (CAPEX) and operational (OPEX) expenditure

## ETSI NFV Architectural Framework
ETSI standard for running VNFs from different vendors on one shared platform with common management
![[Network Functions Virtualization (NFV)-img-20261002-215056.png]]

### NFV Infrastructure (NFVI)
All hardware and software that forms the platform VNFs run on
- Physical resources: Compute (servers), storage, and network (switches)
- Virtualization layer: Hypervisor turns physical resources into virtual compute, storage, and network for VNFs
- Virtual network: [[Networking/Virtualization/Virtual Switching|Virtual switches]] connect VNFs to each other and to the physical network

### Element Manager (EM)
Performs the usual management of one or more VNFs: configuration, fault, and performance monitoring
- EM can itself be a VNF

### NFV Management and Orchestration (MANO)
Division of work: NFVO decides what service to build, VNFM manages each VNF in it, VIM provides the resources underneath

| Block                                    | Manages          | Role                                                                                                      |
| ---------------------------------------- | ---------------- | --------------------------------------------------------------------------------------------------------- |
| NFV Orchestrator (NFVO)                  | Network services | Builds network services from VNFs, launches, scales, and updates them / authorizes NFVI resource requests |
| VNF Manager (VNFM)                       | Individual VNFs  | Life-cycle management of each VNF instance: instantiate, scale, update, terminate                         |
| Virtualized Infrastructure Manager (VIM) | NFVI resources   | Allocates compute, storage, and network resources to VNFs / collects performance and fault data           |

### OSS/BSS
Operator's management systems that sit outside NFV and request services from MANO
- Operations Support Systems (OSS): Network operations such as inventory, configuration, fault management, and service provisioning
- Business Support Systems (BSS): Business operations such as customers, orders, and billing
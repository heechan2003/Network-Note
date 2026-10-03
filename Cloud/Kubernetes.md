---
type: concept
domain: cloud
status: draft
---

# Kubernetes
Open-source orchestration platform for [[Foundations/Virtualization/Container|containers]]
- Built from ground up with ideas from Borg
- Usable in both cloud or bare metal environments

## Kubernetes Cluster
Collection of Nodes
![[Kubernetes-img-20260929-154953.png]]
### Node
Physical server or a VM

### Pod
Collection of one or more containers
- Containers in the pod together make an application
- Smallest entity that Kubernetes can schedule
- Single IP address / Containers in pod communicate each other with localhost (127.0.0.1) IP address
- Can be started, stopped and replicated

### Components
![[Kubernetes-img-20260929-155540.png]]

**Master Components**
Master Node: Control plane of Kubernetes cluster

| Component               | Role                                                                                                                                                             |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| kube-apiserver          | Exposes the Kubernetes API / front end of the control plane                                                                                                      |
| etcd                    | Key-value store for all Kubernetes cluster data                                                                                                                  |
| kube-scheduler          | Watches newly created pods and selects a node for each to run on                                                                                                 |
| kube-controller-manager | Runs controllers that watch cluster state through the API and move the current state toward the desired state / e.g. node controller responds when nodes go down |

**Node Components**
Maintain running pods and provide Kubernetes runtime environment
- Run on all master and worker nodes

|Component|Role|
|---|---|
|kubelet|Agent that receives pod configuration through the API and keeps the pod's containers running and healthy|
|kube-proxy|Network proxy for TCP, UDP, and SCTP connections / handles connection forwarding and load balancing for Services|
|container runtime|Software that runs the containers (container engine) / connects through the Container Runtime Interface (CRI), commonly containerd or CRI-O / direct Docker Engine support (dockershim) was removed in Kubernetes 1.24|

**Addons**
Add features to Kubernetes cluster

|Addon|Purpose|
|---|---|
|DNS|Creates DNS records for pods and Services / containers use it for their DNS lookups|
|Web UI Dashboard|Web-based interface to monitor and manage the cluster|
|Container Resource Monitoring|Records container resource metrics in a central database / e.g. Prometheus or cloud-provider tools|
|Cluster-level Logging|Ships container and system logs to a central store, because nodes and pods and their local logs can disappear / Kubernetes has no built-in log storage, so it relies on integrated logging solutions|

## Kubernetes Services
Defines a set of pods and policy
- Pods are replaceable when crashed / Cluster creates new pods on other nods and return to desired cluster state
- Linked to set of pods
![[Kubernetes-img-20260929-155420.png]]

## Kubernetes Networking
Kubernetes requires every networking implementation to meet these rules
- All containers communicate with all other containers without NAT
- All nodes communicate with all containers, and vice versa, without NAT
- The IP address a container sees for itself is the same address others see for it

Pods are connected to virtual switch (e.g. cbr0) and virtual switches are connected to the physical interface
![[Kubernetes-img-20260929-160034.png]]

### Container Network Interface (CNI)
Specification and libraries for plugins that connect Kubernetes to a network provider that implements these rules
- Open-source plugins: Flannel, Calico, Cilium
- Cloud-provider plugins: Amazon VPC CNI, Google Compute Engine (GCE)
- Vendor plugins: Cisco ACI

### Container-to-Container
Solved by using the localhost address / can communicate each other direclty

### Pod-to-Pod
Plain Docker bridging cannot connect containers on different hosts
- Docker gives each host a docker0 bridge with an RFC 1918 address block / each container's veth interface appears as eth0 with an address from that block
- Containers on the same host can communicate, containers on different hosts cannot: bridges are isolated from each other and their address blocks can overlap
- iptables and NAT port forwarding can work around this but does not scale
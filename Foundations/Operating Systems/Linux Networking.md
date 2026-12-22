---
type: concept
domain: foundations
status: draft
aliases:
  - Linux Network Stack
  - Network Namespace
  - veth
sources:
  - "https://labs.iximiuz.com/tutorials/container-networking-from-scratch"
  - "https://man7.org/linux/man-pages/man7/network_namespaces.7.html"
  - "https://man7.org/linux/man-pages/man4/veth.4.html"
  - "https://www.netfilter.org/projects/nftables/index.html"
---

# Linux Networking
Kernel network stack that lets a Linux host act as an endpoint, switch, router, or firewall

## Network Stack
![[Linux Networking-img-20261222-163146.png]]
Kernel code and state that carry data between an application and the network
- Default: all processes on the host share one set of state (same interfaces, routes, and ports)

| Layer     | Kernel State                                                    |
| --------- | --------------------------------------------------------------- |
| Socket    | Ports that applications listen on or connect from               |
| Transport | TCP connections and UDP sockets                                 |
| Network   | IP addresses, routing tables, firewall and NAT rules            |
| Link      | Interfaces, MAC addresses, neighbor (ARP) table                 |

## Network Namespace
Gives a group of processes its own separate network stack state: interfaces, IP addresses, routing tables, firewall rules, and ports
- Physical device can be in only one namespace at a time

![[Linux Networking-img-20261222-163444.png]]
- Root namespace: host's original network environment
- [[Foundations/Virtualization/Container#Isolation|Container isolation]]: each container normally gets own namespace
- New namespace: only a loopback device (down and no routes)

## Virtual Ethernet (veth)
Pair of virtual interfaces that works like a cable: packet sent into one end comes out of the other
- Always created as a pair: deleting one end deletes the other
- Connects two namespaces when each end is placed in a different namespace
![[Linux Networking-img-20261222-164153.png]]

## Linux Bridge
Software Layer 2 switch inside the kernel
- IP address assigned to the bridge: Gives the host a connected route to the segment and serves as the default gateway
- Interfaces attached to the bridge share one Ethernet segment
- Docker's default network: [[Networking/Virtualization/Virtual Switching#Container Bridging|Container Bridging]]
![[Linux Networking-img-20261222-164650.png]]

## Routing
Kernel selects a route for each packet from its routing table
- Assigning an address with a prefix length to an active interface adds the connected route automatically / Any other destination needs a static, default, or dynamically learned route
- Dynamic routing needs user-space routing daemon e.g. [[Networking/Layer 3/FRRouting (FRR)|FRR]]

### IP Forwarding
Lets the host route packets between its interfaces instead of accepting only packets addressed to itself
- Disabled by default for IPv4
- Host accepts packet for any of its own addresses on any interface (reaching those does not need forwarding)
```bash
sysctl -w net.ipv4.ip_forward=1
```

## Packet Filtering / NAT
Netfilter is the kernel framework that filters and translates packets
- Configured on `iptables` and its successor `nftables`
![[Linux Networking-img-20261222-170118.png]]

### Hooks
| Hook        | When It Applies                             | Typical Use                                   |
| ----------- | ------------------------------------------- | --------------------------------------------- |
| PREROUTING  | Packet arrives, before the routing decision | Destination NAT (port publishing)             |
| INPUT       | Packet is addressed to the host             | Filter traffic to local services              |
| FORWARD     | Packet is routed through the host           | Filter traffic between networks               |
| OUTPUT      | Packet is created by the host               | Filter or translate locally generated traffic |
| POSTROUTING | Packet is about to leave, after routing     | Source NAT (masquerade)                       |

### Container
Containers use private addresses: depend on [[Networking/Layer 3/Network Address Translation (NAT)|NAT]] for external traffic
- Outbound: masquerade replaces container's source address with the address of host's outgoing interface
- Inbound: port publishing uses destination NAT to send host port to container's address and port
	- Traffic created on the host skips PREROUTING: needs matching OUTPUT rule

## Linux Container Network
Connects one namespace to the outside through a bridge / run as root on disposable Linux VM
- [[Networking/Tools/ip (Linux)|ip command]] configures everything except forwarding and NAT

Create the bridge and the namespace:
```bash
ip link add br0 type bridge
ip addr add 172.18.0.1/16 dev br0
ip link set br0 up
ip netns add netns0
```

Connect them with a veth pair:
```bash
ip link add veth0 type veth peer name ceth0
ip link set veth0 master br0
ip link set veth0 up
ip link set ceth0 netns netns0
```

Configure the inside of the namespace:
```bash
ip -n netns0 link set lo up
ip -n netns0 link set ceth0 up
ip -n netns0 addr add 172.18.0.10/16 dev ceth0
ip -n netns0 route add default via 172.18.0.1
```

Allow outbound traffic:
```bash
sysctl -w net.ipv4.ip_forward=1
iptables -t nat -A POSTROUTING -s 172.18.0.0/16 ! -o br0 -j MASQUERADE
```

Test:
```bash
ip netns exec netns0 ping -c 2 8.8.8.8
```
- If the FORWARD policy is DROP (common on hosts running Docker) forwarded traffic also needs explicit accept rules
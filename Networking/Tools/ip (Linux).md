---
type: command
domain: networking
status: draft
aliases:
  - ip
  - iproute2
sources:
  - "https://man7.org/linux/man-pages/man8/ip.8.html"
  - "https://man7.org/linux/man-pages/man8/ip-address.8.html"
  - "https://man7.org/linux/man-pages/man8/ip-link.8.html"
  - "https://man7.org/linux/man-pages/man8/ip-route.8.html"
  - "https://man7.org/linux/man-pages/man8/ip-neighbour.8.html"
  - "https://man7.org/linux/man-pages/man8/ip-netns.8.html"
---

# ip (Linux)
`ip` displays and configures interfaces, addresses, routes, neighbors, and network namespaces on Linux
- Persistent settings belong in the distribution's network configuration (Changes require root and are lost at reboot)

```text
ip [options] <object> <command>
```

| Option           | Purpose                                         |
| ---------------- | ----------------------------------------------- |
| `-br`            | Brief, one line per interface                   |
| `-c`             | Colored output                                  |
| `-4` / `-6`      | IPv4 only / IPv6 only                           |
| `-j`             | JSON output                                     |
| `-n <namespace>` | Run the command inside a named network namespace |

## Addresses
```text
ip [-br] addr
ip addr show dev <interface-name>
ip addr {add | del} <ip-address>/<prefix-length> dev <interface-name>
```
- Include the prefix length: default `/32` and no subnet route is created

## Interfaces
```text
ip [-br] link
ip link set <interface-name> {up | down}
ip link set <interface-name> mtu <mtu-bytes>
ip link add <bridge-name> type bridge
ip link add <veth-name> type veth peer name <peer-name>
ip link set <interface-name> master <bridge-name>
ip link set <interface-name> nomaster
ip link delete <interface-name>
```
- `master` attaches an interface to a bridge / `nomaster` detaches it

## Routes
```text
ip [-6] route
ip route add {<ip-prefix>/<prefix-length> | default} via <next-hop-address> [dev <interface-name>] [metric <metric>]
ip route del {<ip-prefix>/<prefix-length> | default}
ip route get <destination-address>
```
- `ip route get` shows the route the kernel would actually

## Neighbors
Shows the IPv4 ARP cache and IPv6 neighbor cache
```text
ip neigh [show dev <interface-name>]
ip neigh flush dev <interface-name>
```

## Network Namespaces
```text
ip netns list
ip netns {add | delete} <namespace>
ip link set <interface-name> netns <namespace>
ip netns exec <namespace> <command>
ip -n <namespace> <object> <command>
```
- `ip netns exec` runs any program inside the namespace
- `ip -n` runs only another `ip` command there
- `ip netns list` shows only named namespaces (Docker containers normally do not appear)

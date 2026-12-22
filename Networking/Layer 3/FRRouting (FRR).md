---
type: concept
domain: networking
status: draft
aliases:
  - FRR
  - FRRouting
  - vtysh
sources:
  - "https://docs.frrouting.org/en/stable-10.7/about.html"
  - "https://docs.frrouting.org/en/stable-10.7/setup.html"
  - "https://docs.frrouting.org/en/stable-10.7/basic.html"
  - "https://docs.frrouting.org/en/stable-10.7/vtysh.html"
  - "https://docs.frrouting.org/en/stable-10.7/zebra.html"
  - "https://docs.frrouting.org/en/stable-10.7/bgp.html"
---

# FRRouting (FRR)
Free Range Routing: Open source routing suite that turns a Linux or BSD host into a router
- Control plane only: exchanges routes with peers / the kernel forwards the packets
- Supports BGP, OSPF, IS-IS, RIP, EIGRP, PIM, LDP, BFD, and static routes

## Architecture
Each protocol runs as its own daemon
- Crash in one protocol daemon generally does not affect the others

| Component                | Role                                                                       |
| ------------------------ | -------------------------------------------------------------------------- |
| `bgpd`, `ospfd`, `isisd` | Run one protocol each and send their routes to zebra                       |
| `staticd`                | Handles static routes                                                      |
| `zebra`                  | Selects the best route among all protocols and installs it into the kernel |
| `watchfrr`               | Monitors the daemons                                                       |
| `vtysh`                  | Single CLI for all daemons                                                 |

Route path: protocol daemon > zebra (RIB) > kernel routing table (FIB)
- Forwarding also requires [[Foundations/Operating Systems/Linux Networking#IP Forwarding|IP forwarding]] to be enabled in the kernel

## Setup
Fresh install does nothing until daemons are enabled in `/etc/frr/daemons`:
```text
bgpd=yes
ospfd=yes
```

Apply the change and open the CLI:
```bash
sudo systemctl reload frr
sudo vtysh
```
- Reload applies only the differences between the saved and running configuration / starts newly enabled daemons
- Restart stops every daemon and loses unsaved configuration
- Non-root users need membership in the `frrvty` group to use `vtysh`

| File                  | Purpose                                   |
| --------------------- | ----------------------------------------- |
| `/etc/frr/daemons`    | Which daemons start and with what options |
| `/etc/frr/frr.conf`   | Integrated configuration for all daemons  |
| `/etc/frr/vtysh.conf` | Settings for `vtysh` itself               |

## vtysh
IOS-like shell
- Run one command from the Linux shell: `vtysh -c "show ip route"`

```text
# show running-config
# show ip route
# show bgp summary
# show ip ospf neighbor
# write memory
```

In `show ip route`, zebra marks each route's state:
- `>`: selected as the best route
- `*`: installed in the FIB
- `K`: route learned from the kernel, not from an FRR daemon

## Default Profiles
`frr defaults` changes default settings to suit the environment
- `traditional`: follows IETF standards and common WAN practice
- `datacenter`: single administrative domain with aggressive timers
- All daemons must use the same profile

## BGP

| Behavior              | FRR Default                                            | Cisco IOS Default    |
| --------------------- | ------------------------------------------------------ | -------------------- |
| eBGP without a policy | Routes neither accepted nor advertised (`traditional`) | All routes exchanged |
| Sending communities   | Enabled                                                | Disabled             |
### eBGP Policy Requirement
eBGP session needs both an inbound and an outbound filter before routes are exchanged (RFC 8212)
- Symptom: session is Established but `show bgp summary` displays `(Policy)` instead of a prefix count
- Off by default in the `datacenter` profile

Apply policy in each direction:
```text
(config)# route-map <route-map-name> permit <sequence-number>
(config)# router bgp <local-asn>
(config-router)# neighbor <neighbor-ip> remote-as <remote-asn>
(config-router)# address-family ipv4 unicast
(config-router-af)# neighbor <neighbor-ip> route-map <route-map-name> in
(config-router-af)# neighbor <neighbor-ip> route-map <route-map-name> out
```

Disable the requirement (labs only):
```text
(config-router)# no bgp ebgp-requires-policy
```
- Clear the session after changing this setting

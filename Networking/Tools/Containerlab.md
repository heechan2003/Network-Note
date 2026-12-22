---
type: reference
domain: networking
status: draft
aliases:
  - clab
sources:
  - "https://containerlab.dev/quickstart/"
  - "https://containerlab.dev/install/"
  - "https://containerlab.dev/macos/"
  - "https://containerlab.dev/manual/kinds/frr/"
  - "https://containerlab.dev/cmd/destroy/"
---

# Containerlab
Tool that builds network labs from containers using a YAML topology file
- Each node is a container running a network OS (e.g. FRR, Nokia SR Linux, Arista cEOS) or an ordinary Linux host
- Links between nodes are [[Foundations/Operating Systems/Linux Networking#Virtual Ethernet (veth)|veth pairs]]
- Lab is a text file: can be versioned, shared, and rebuilt identically

## Topology File
Named `<lab-name>.clab.yml`

| Key         | Purpose                                                |
| ----------- | ------------------------------------------------------ |
| `name`      | Lab name, used in container names                      |
| `nodes`     | Devices in the lab                                     |
| `kind`      | Type of node, which decides how it is set up           |
| `image`     | Container image to run                                 |
| `links`     | Connections, each a pair of `node:interface` endpoints |

Two [[Networking/Layer 3/FRRouting (FRR)|FRR]] routers connected back to back:
```yaml
name: frr-bgp
topology:
  kinds:
    frr:
      image: quay.io/frrouting/frr:containerlab-10.7.1
      daemons:
        - bgpd
  nodes:
    r1:
      kind: frr
    r2:
      kind: frr
  links:
    - endpoints: ["r1:eth1", "r2:eth1"]
```
- `eth0` is reserved for management
- `daemons`: limits which routing daemons run / all supported daemons run when it is omitted
- `startup-config: <file>` on a node loads an existing `frr.conf`

## Lab Lifecycle
```bash
sudo containerlab deploy -t frr-bgp.clab.yml
sudo containerlab inspect -t frr-bgp.clab.yml
sudo containerlab save -t frr-bgp.clab.yml
sudo containerlab destroy -t frr-bgp.clab.yml
```
- `save` writes each node's running configuration to the lab directory (next deploy reuses)
- `destroy --cleanup` also deletes the lab directory including saved configurations

## Node Access
Containers are named `clab-<lab-name>-<node-name>`:
```bash
docker exec -it clab-frr-bgp-r1 vtysh
docker exec -it clab-frr-bgp-r1 bash
```

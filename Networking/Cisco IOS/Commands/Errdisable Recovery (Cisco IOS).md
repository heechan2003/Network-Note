---
type: command
domain: networking
status: reviewed
---

# Errdisable Recovery (Cisco IOS)
## Verification
```text
# show errdisable recovery
```

## Recovery
```text
(config)# errdisable recovery cause <errdisable-cause>
```
enable errdisable recovery for  a specific cause

After the interval, IOS attempts to recover the interface. If the triggering
condition persists, the port can immediately become err-disabled again.

Common causes include:
- `psecure-violation`: [[Cybersecurity/Defensive Controls/Switch Port Security|port-security]] disabled interface
- `bpduguard`: [[Networking/Layer 2/STP Toolkit#BPDU Guard|BPDU Guard]] disabled interface
- `dhcp-rate-limit`: [[Cybersecurity/Defensive Controls/DHCP Snooping|DHCP snooping]] messages cross rate-limit
- `arp-inspection`: [[Cybersecurity/Defensive Controls/Dynamic ARP Inspection (DAI)|ARP inspection]] disabled interfaces
- `(config)# errdisable recovery interval <seconds>`: set the errdisable recovery interval

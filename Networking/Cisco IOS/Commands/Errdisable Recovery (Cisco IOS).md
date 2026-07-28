---
type: command
domain: networking
status: reviewed
---

# Errdisable Recovery (Cisco IOS)

```text
show errdisable recovery
```
 
// Global Configuration Mode
 
```text
errdisable recovery cause errdisable-cause: enable errdisable recovery for specific error
```

```text
After the interval, IOS attempts to recover the interface. If the triggering
condition persists, the port can immediately become err-disabled again.
```

```text
psecure-violation: port-security disabled interface
```

```text
bpduguard
```

```text
dhcp-rate-limit: DHCP snooping messages cross rate-limit
```

```text
arp-inspection: ARP inspection disabled interfaces
```
 
```text
errdisable recovery interval seconds: set errdisable recovery interval
```

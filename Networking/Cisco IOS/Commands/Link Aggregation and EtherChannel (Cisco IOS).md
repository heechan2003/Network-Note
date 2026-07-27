---
type: command
domain: networking
status: imported
---

# Link Aggregation and EtherChannel (Cisco IOS)

```text
sh etherchannel load-balance: Display etherchannel load-balancing details
```

```text
Load-Balancing Configuration: inputs used to calculate
```
 
```text
sh etherchannel summary
```

```text
P: bundled in port-channel
```

```text
R: Layer-3
```

```text
S: Layer-2
```

```text
U: in use
```

```text
D: down
```

```text
s: suspended
```
 
```text
sh etherchannel port-channel
```

```text
EC state: port activity
```
 
// Global Configuration Mode
 
```text
port-channel load-balance [options]: Change load-balancing configuration
```

```text
dst-ip
```

```text
dst-mac
```

```text
src-dst-ip
```

```text
src-dst-mac
```

```text
src-ip
```

```text
src-mac
```
 
```text
int po [int-num]: create port channel for static LAG
```
 
// Interface Range Configuration Mode
 
```text
channel-group [group-id] mode [options]: Configure interfaces to a channel group
```
 
// PAgP

![[Attachments/Networking/Link Aggregation and EtherChannel (Cisco IOS)/Exported image 20260724103144-0.png|auto auto no EtherChannel desirable auto EtherChan...]]

```text
auto
```

```text
desirable
```
 
// LACP

![[Attachments/Networking/Link Aggregation and EtherChannel (Cisco IOS)/Exported image 20260724103145-1.png|passive passive no EtherChannel active passive Eth...]]

```text
passive
```

```text
active
```
 
// Static

```text
on
```
 
```text
channel-protocol [options]: LACP or PAgP configured on interfaces
```

```text
LACP
```

```text
PAgP
```

```
sh etherchannel load-balance: Display etherchannel load-balancing details
```

```
Load-Balancing Configuration: inputs used to calculate
```
 
```
sh etherchannel summary
```

```
P: bundled in port-channel
```

```
R: Layer-3
```

```
S: Layer-2
```

```
U: in use
```

```
D: down
```

```
s: suspended
```
 
```
sh etherchannel port-channel
```

```
EC state: port activity
```
 
// Global Configuration Mode
 
```
port-channel load-balance [options]: Change load-balancing configuration
```

```
dst-ip
```

```
dst-mac
```

```
src-dst-ip
```

```
src-dst-mac
```

```
src-ip
```

```
src-mac
```
 
```
int po [int-num]: create port channel for static LAG
```
 
// Interface Range Configuration Mode
 
```
channel-group [group-id] mode [options]: Configure interfaces to a channel group
```
 
// PAgP

![auto auto no EtherChannel desirable auto EtherChan...](Exported%20image%2020260724103144-0.png)

```
auto
```

```
desirable
```
 
// LACP

![passive passive no EtherChannel active passive Eth...](Exported%20image%2020260724103145-1.png)

```
passive
```

```
active
```
 
// Static

```
on
```
 
```
channel-protocol [options]: LACP or PAgP configured on interfaces
```

```
LACP
```

```
PAgP
```
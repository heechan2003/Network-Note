---
type: command
domain: networking
status: reviewed
---

# CDP and LLDP (Cisco IOS)
Cisco IOS commands for [[Networking/Layer 2/Layer 2 Discovery Protocols|CDP and LLDP]].

## Status
- `# sh cdp`: display device CDP information
- `# sh cdp traffic`: display CDP packet counters
- `# sh cdp interface`
- `# sh cdp neighbors [detail]`; the `detail` option also displays IP addresses
- `# sh lldp`
- `# sh lldp traffic`
- `# sh lldp interface`
- `# sh lldp neighbors`

## Protocol Settings
- `(config)# cdp run`: enable CDP globally; it is enabled by default on many platforms
- `(config)# cdp timer <seconds>`: configure the CDP advertisement timer
- `(config)# cdp holdtime <seconds>`: configure the CDP hold time
- `(config)# lldp run`: enable LLDP globally; it is disabled by default on many platforms
- `(config)# lldp timer <seconds>`
- `(config)# lldp holdtime <seconds>`: set how long a receiving neighbor retains the information
- `(config)# lldp reinit <seconds>`: set the delay before LLDP initializes
- `(config)# no lldp tlv-select management-address`: suppress the management-address TLV

The positive `lldp tlv-select management-address` command enables that TLV;
the `no` form suppresses it on platforms supporting this syntax

## Interface Participation
- `(config-if)# cdp enable`: enable CDP on the interface
- `(config-if)# lldp transmit`: enable LLDP transmission on the interface
- `(config-if)# lldp receive`: enable LLDP reception on the interface

Enable both to send and receive lldp messages, lldp must be enabled globally too

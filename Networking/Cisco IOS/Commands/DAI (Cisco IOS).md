---
type: command
domain: networking
status: reviewed
---

# DAI (Cisco IOS)
Cisco IOS commands for [[Cybersecurity/Defensive Controls/Dynamic ARP Inspection (DAI)|Dynamic ARP Inspection]].

## Verification
```text
# sh ip arp inspection
# sh ip arp inspection interfaces
```

## Validation
- `(config)# ip arp inspection vlan <vlan-id>`: enable ARP inspection
- `(config)# ip arp inspection validate {[src-mac] [dst-mac] [ip]}`

Must configure them together for multiple checks (ie. validate dst-mac ip src-mac)

Configure the options together when multiple checks are required, for example
`validate dst-mac ip src-mac`.

|Option|Validation|
|---|---|
|`dst-mac`|Compares the destination MAC address in the Ethernet header with the target MAC address in the ARP body; drops invalid packets|
|`ip`|Validates permitted sender and target IP fields in ARP requests and responses|
|`src-mac`|Compares the source MAC address in the Ethernet header with the sender MAC address in the ARP body; drops invalid packets|
## Interface Controls
- `(config-if)# ip arp inspection trust`: configure the port as trusted
- `(config-if)# ip arp inspection limit rate <packets-per-second> [burst interval <seconds>]`

limit crossed: interface is err-disabled

On many Catalyst platforms, the default limit on untrusted interfaces is 15
ARP packets per second; confirm the exact platform and release.

`rate` is the number of packets allowed per second. `burst interval` sets the
measurement interval in seconds.

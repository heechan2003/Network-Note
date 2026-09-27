---
type: command
domain: networking
status: draft
---

# Zone-Based Policy Firewall (Cisco IOS)
Cisco IOS commands for the [[Cybersecurity/Defensive Controls/Firewalls#Zone-Based Policy Firewall (ZBFW)|Zone-Based Policy Firewall]].

## Verification
```text
# show zone security
# show zone-pair security
# show policy-map type inspect zone-pair <zone-pair-name>
# show class-map type inspect
```

## Zone Configuration
```text
(config)# zone security <zone-name>
(config-sec-zone)# description <text>
(config-if)# zone-member security <zone-name>
```
`zone security`: defines a security zone
`zone-member security`: assigns an interface to a zone

## Security Policy
**Class Map**
```
(config)# class-map type inspect [match-any | match-all] <class-map-name>
```

**Policy Map**
```text
(config)# policy-map type inspect <policy-map-name>
(config-pmap)# class type inspect <class-map-name>
(config-pmap-c)# {inspect | pass | drop} [log]
(config-pmap-c)# class class-default
(config-pmap-c)# drop
```
`inspect`: stateful inspection, allows return traffic automatically
`pass`: allows traffic without tracking state, return traffic needs its own explicit policy
`drop`: discards matching traffic
`class-default`: implicit final class, matches traffic not matched above; default action for a zone-pair without an explicit class-default is drop

## Zone Pairs
```text
(config)# zone-pair security <zone-pair-name> source <source-zone> destination <destination-zone>
(config-sec-zone-pair)# service-policy type inspect <policy-map-name>
```
`zone-pair security` binds a policy map to one direction between two zones
- `inspect` already permits return traffic automatically; a reverse zone pair is only needed for the other zone to initiate its own new sessions

## Self Zone
```text
(config)# zone-pair security <zone-pair-name> source self destination <zone-name>
(config)# zone-pair security <zone-pair-name> source <zone-name> destination self
```
`self`: the router itself, used for traffic the router originates or terminates (SSH, routing protocols, NTP)

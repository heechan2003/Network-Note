---
type: command
domain: networking
status: draft
concepts:
  - "[[Cybersecurity/Defensive Controls/Unicast Reverse Path Forwarding (uRPF)|uRPF]]"
---

# uRPF (Cisco IOS)

## Verification
```text
# show cef interface <interface-name>
# show ip interface <interface-name>
# show ip traffic
```
- `show cef interface`: confirms CEF ("IP CEF switching enabled") and uRPF ("IP unicast RPF check is enabled") on the interface
- `show ip interface`: shows the configured uRPF mode and options, plus the interface's uRPF drop count
- `show ip traffic`: the global `unicast RPF` counter in the drop statistics

## Configuration
```text
(config)# ip cef
(config-if)# ip verify unicast source reachable-via {rx | any} [allow-default] [allow-self-ping] [<acl-number>]
```
- `ip cef`: enabled by default on most platforms; uRPF does not work without it
- `rx`: strict mode / `any`: loose mode
- `allow-default`: accepts sources whose only matching route is the default route
- `allow-self-ping`: lets the router ping its own interface addresses, which uRPF drops by default; leave it off unless needed because it opens a DoS vector
- `<acl-number>`: evaluated only for packets that fail the check: `permit` forwards them anyway, `deny` drops them

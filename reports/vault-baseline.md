# Vault Import Baseline

This deterministic report describes the imported knowledge content before vault organization. Governance files, Git data, Obsidian configuration, tools, and reports are outside the content inventory.

## Inventory

| Measure | Value |
|---|---:|
| Markdown notes | 246 |
| Local assets | 607 |
| Canvas files | 1 |
| Content files | 854 |
| Content size | 108.18 MiB |
| Total image embeds | 612 |
| Local asset embeds | 607 |
| External OneNote embeds | 5 |
| Internal note links | 0 |

### Notes by imported area

| Area | Notes |
|---|---:|
| `OneNote/IT` | 129 |
| `OneNote/Network` | 117 |

## High-signal findings

- 246 notes have no frontmatter.
- 19 duplicate basename groups affect 50 notes.
- 96 notes have no H1; 33 have no headings at all.
- 490 fenced code blocks are untyped.
- 606 imported Markdown asset targets do not resolve relative to their notes.
- 607 local assets remain outside the approved `Attachments` area.
- 0 local assets are orphaned; 0 exact duplicate asset groups were detected.
- 46 U+FFFC import characters occur in the notes.
- 1 note(s) and 1 canvas file(s) are empty or invalid.

## Issue summary

| Category | Count |
|---|---:|
| `asset_outside_managed_area` | 607 |
| `duplicate_note_basename` | 19 |
| `email_like_text` | 1 |
| `empty_note` | 1 |
| `external_onenote_embed` | 5 |
| `first_heading_not_h1` | 64 |
| `heading_jump` | 57 |
| `invalid_canvas` | 1 |
| `missing_frontmatter` | 246 |
| `missing_h1` | 96 |
| `multiple_h1` | 5 |
| `no_heading` | 33 |
| `nonbreaking_space` | 1 |
| `noncanonical_asset_link` | 607 |
| `object_replacement_character` | 18 |
| `untyped_code_fence` | 54 |

## Duplicate note basenames

- `OneNote/IT/AI/AI Agent/Overview.md` — 'overview' also appears at: OneNote/IT/AWS/Analytics/Overview.md, OneNote/IT/AWS/DR/Overview.md, OneNote/IT/AWS/Database/Overview.md, OneNote/IT/AWS/Decoupling/Overview.md, OneNote/IT/AWS/VPC/Overview.md, OneNote/IT/Cloud/Overview.md, OneNote/IT/IT/Hardware/Overview.md, OneNote/IT/IT/Linux/Overview.md, OneNote/Network/Network/SDN/Overview.md, OneNote/Network/Security/Anonymity/Overview.md, OneNote/Network/Security/Authentication/Overview.md, OneNote/Network/Security/Cryptography/Overview.md
- `OneNote/IT/AWS/VPC/Routing.md` — 'routing' also appears at: OneNote/Network/Network/Cisco IOS CLI/routing.md, OneNote/Network/Network/Layer 3/Routing.md
- `OneNote/IT/Shell/Network/arp.md` — 'arp' also appears at: OneNote/Network/Network/Layer 7/ARP.md
- `OneNote/IT/Shell/Network/ssh.md` — 'ssh' also appears at: OneNote/Network/Network/Cisco IOS CLI/ssh.md
- `OneNote/Network/Network/Cisco IOS CLI/QoS.md` — 'qos' also appears at: OneNote/Network/Network/Overview/QoS.md
- `OneNote/Network/Network/Cisco IOS CLI/acl.md` — 'acl' also appears at: OneNote/Network/Security/Operational/ACL.md
- `OneNote/Network/Network/Cisco IOS CLI/configuration.md` — 'configuration' also appears at: OneNote/Network/Network/SDN/Configuration.md
- `OneNote/Network/Network/Cisco IOS CLI/dai.md` — 'dai' also appears at: OneNote/Network/Security/Cisco Controls/DAI.md
- `OneNote/Network/Network/Cisco IOS CLI/dhcp snooping.md` — 'dhcp snooping' also appears at: OneNote/Network/Security/Cisco Controls/DHCP Snooping.md
- `OneNote/Network/Network/Cisco IOS CLI/dhcp.md` — 'dhcp' also appears at: OneNote/Network/Network/Layer 3/DHCP.md
- `OneNote/Network/Network/Cisco IOS CLI/dns.md` — 'dns' also appears at: OneNote/Network/Network/Layer 7/DNS.md
- `OneNote/Network/Network/Cisco IOS CLI/ipv6.md` — 'ipv6' also appears at: OneNote/Network/Network/Layer 3/IPv6.md
- `OneNote/Network/Network/Cisco IOS CLI/nat.md` — 'nat' also appears at: OneNote/Network/Network/Layer 3/NAT.md
- `OneNote/Network/Network/Cisco IOS CLI/ntp.md` — 'ntp' also appears at: OneNote/Network/Network/Layer 7/NTP.md
- `OneNote/Network/Network/Cisco IOS CLI/snmp.md` — 'snmp' also appears at: OneNote/Network/Network/Layer 7/SNMP.md
- `OneNote/Network/Network/Cisco IOS CLI/stp.md` — 'stp' also appears at: OneNote/Network/Network/Layer 2/STP.md
- `OneNote/Network/Network/Cisco IOS CLI/vlan.md` — 'vlan' also appears at: OneNote/Network/Network/Layer 2/VLAN.md
- `OneNote/Network/Network/Cisco IOS CLI/vrf.md` — 'vrf' also appears at: OneNote/Network/Network/Layer 3/VRF.md
- `OneNote/Network/Network/Cisco IOS CLI/wireless.md` — 'wireless' also appears at: OneNote/Network/Network/Layer 2/Wireless.md

## Recovery items

- `OneNote/IT/IT/Window/Control Panel.md` (`empty_note`): note contains no content
- `OneNote/Network/Network/Layer 7/HTTP.md` (`external_onenote_embed`): line 81: external OneNote resource embed #1 is not local
- `OneNote/Network/Network/Layer 7/HTTP.md` (`external_onenote_embed`): line 101: external OneNote resource embed #2 is not local
- `OneNote/Network/Network/Layer 7/HTTP.md` (`external_onenote_embed`): line 120: external OneNote resource embed #3 is not local
- `OneNote/Network/Network/Layer 7/HTTP.md` (`external_onenote_embed`): line 140: external OneNote resource embed #4 is not local
- `OneNote/Network/Network/Layer 7/HTTP.md` (`external_onenote_embed`): line 179: external OneNote resource embed #5 is not local
- `Untitled.canvas` (`invalid_canvas`): canvas is empty

## Interpretation

The baseline records known import debt rather than declaring the vault clean. Baseline checks allow existing debt to remain or decrease but reject new regressions. Strict checks require all reported issues to be resolved.

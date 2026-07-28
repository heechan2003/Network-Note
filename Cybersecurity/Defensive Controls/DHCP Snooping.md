---
type: concept
domain: cybersecurity
status: imported
---

# DHCP Snooping

DHCP snooping validates and filters DHCP messages at a Layer 2 switch and can
build a binding table for other controls. Behavior and defaults are
platform-specific.

- On common switches, interfaces are untrusted by default
- Keep ordinary client-facing ports untrusted
- Trust only controlled paths on which legitimate server replies must arrive,
  such as an uplink toward the authorized DHCP server or relay; “uplink” alone
  is not sufficient reason to trust a port

![[Attachments/Cybersecurity/DHCP Snooping/Exported image 20260724141310-0.png|Check OK, Check OK, DHCP message forward as normal...]]

## Attacks

### DHCP Starvation

An attacker uses changing client identifiers or spoofed MAC addresses to flood
DHCP discovery/request messages.
The available address pool or server processing capacity can be exhausted,
denying leases to legitimate clients.

### DHCP Poisoning (Man-in-the-Middle)

Similar to ARP poisoning.
A rogue DHCP server replies to clients and can supply malicious addresses,
default-gateway or DNS settings. The rogue server does not have to be the
gateway itself.

## DHCP Messages

### DHCP Server Messages

- OFFER
- ACK
- NAK: Server indicates that a requested address or network parameters are not
  valid for the client

### DHCP Client Messages

- DISCOVER
- REQUEST
- RELEASE: Tell server that the client no longer needs its IP address
- DECLINE: Decline the IP address offered by a DHCP server

## Operation

Trusted port received DHCP message: Forward it as normal.
Untrusted port:

- DHCP server message: discard
- DHCP client message: perform checks
  - Platforms can verify consistency among the frame source, DHCP client
    hardware address, source IP address, VLAN, interface, and existing binding
  - Exact checks vary for relayed DHCP, non-Ethernet client identifiers,
    virtualization, and platform configuration

### DHCP Option 82

DHCP Relay agent information option.

- Provides circuit/remote identifiers about where a relay or snooping switch
  received a client message
- DHCP relay agents or snooping switches can add Option 82 before forwarding a
  message to a server
- A snooping switch can insert Option 82 and can reject untrusted client
  messages that already contain it
- Insertion and drop defaults vary by platform and release; verify them before
  enabling snooping in a production relay path

![[Attachments/Cybersecurity/DHCP Snooping/Exported image 20260724141315-1.png|DISCOVER 82 DISCOVER X G01 PC1 R1 .1 GO2 G00 G00 G...]]

## Related Notes

- [[Cybersecurity/Defensive Controls/Dynamic ARP Inspection (DAI)|Dynamic ARP Inspection (DAI)]]
- [[Networking/Layer 3/Dynamic Host Configuration Protocol (DHCP)|Dynamic Host Configuration Protocol (DHCP)]]
- [[Networking/Cisco IOS/Commands/DHCP Snooping (Cisco IOS)|DHCP snooping commands for Cisco IOS]]

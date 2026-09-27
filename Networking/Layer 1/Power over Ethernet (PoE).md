---
type: concept
domain: networking
status: reviewed
aliases:
  - PoE
sources:
  - https://www.cisco.com/c/en/us/solutions/collateral/enterprise-networks/nb-06-upoe-plus-it-ot-wp-cte-en.html
---

# Power over Ethernet (PoE)
Allow Power Sourcing Equipment (PSE) to provide power to Powered Devices (PD) over an Ethernet Cable

The maximum power sourced by the PSE differs from the guaranteed maximum
available at the PD because cable loss is allowed.

|Type|IEEE amendment|Pairs|Maximum PSE output|Maximum at PD|
|---|---|---:|---:|---:|
|Type 1 (PoE)|802.3af|2|15.4 W|12.95 W|
|Type 2 (PoE+)|802.3at|2|30 W|25.5 W|
|Type 3 (four-pair PoE)|802.3bt|4|60 W|51 W|
|Type 4 (four-pair PoE)|802.3bt|4|90 W|71.3 W|
Cisco UPOE is a vendor-specific 60 W technology that preceded IEEE Type 3;
UPOE+ is Cisco's branding for 90 W, IEEE 802.3bt-compatible power.

![[Attachments/Networking/Power over Ethernet (PoE)/Exported image 20260724103340-0.png|PD Power cable AC PD PSE PD Free CCNA QoS Part 2 D...]]

PDs receive DC power from the PSE. A switch or injector may receive AC or DC
input; the PSE function does not imply that the same unit always converts AC.
- A device connects to a PoE-capable port
- The PSE performs detection before applying normal operating power
- Classification and optional data-link negotiation determine the allocated power, subject to the PSE's power budget

Cisco IOS commands: [[Networking/Cisco IOS/Commands/Inline Power (Cisco IOS)|Inline Power (Cisco IOS)]]

## PoE Power Classification Override
Power Policing configured to prevent a PD from taking too much power
- Ignore the device's class and use a manually configured limit
- Depending on platform and policy, shut down or err-disable the port and generate a syslog message when the device exceeds the limit
 
## Cisco IOS PoE Modes
Exact keywords and behavior vary by switch family and software release.

|Mode|Typical Cisco IOS behavior|
|---|---|
|auto|enables PD detection, auto allocates power to PoE port after PD detection (default)|
|max|maximum watts allowed if no value specified / max wattage for value specified|
|static|enable PD detection, pre-allocate power for port before the switch discovers PD|

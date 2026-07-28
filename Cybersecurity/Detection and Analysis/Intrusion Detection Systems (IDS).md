---
type: concept
domain: cybersecurity
status: imported
aliases:
  - IDS
---

# Intrusion Detection Systems (IDS)

Security tool designed to monitor network traffic or system activity for malicious activity or policy violations.

## Deep Packet Inspection

Looks at packet content beyond packet header, examines data payload.

- Monitoring: Observing traiffic patterns and system calls
- Alerting: Notifying Admins when a potential threat is detected
- Logging: Record evidence of attacks for later forensic analysis

![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141340-0.png|TerminalSensor Central IDS SIEM SOAR Events Monito...]]
![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141342-1.png|suspicious False alert Detected False positive att...]]

## Detection Methodologies

### Signature-Based IDS

Compares traffic against a database of known attack fingerprints (signatures).

- Effective against known threats but can't detect new zero-day attacks
- Programmed to interpret a certain series of packets
- False negatives on outdated database of signatures

![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141343-2.png|pattern matching Intrusion Patterns intrusion Sequ...]]

### Anomaly-Based IDS

Establishes a baseline of normal network behavior, triggers alert on anomaly that deviates significantly from this baseline.

- Relatively high false positive, false negative if normal pattern matches attack pattern
- Privacy of users (Collecting user patterns, habits)

![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141345-3.png|90. Process size probable 67.5 normal profile intr...]]

## IDS Deployment

![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141347-4.png|4. Special IDS to 3. protect provide major 2. moni...]]

### Network-Based IDS (NIDS)

Placed at strategic points within a network (Often right behind a firewall) to monitor traffic going to all devices on that segment.

- Analyzes network protocols and packet headers
- **Inline NIDS:** All traffic passing through the NIDS
- **Passive NIDS:** Receives a copy of the traffic (More efficient that Inline)

### Host-Based IDS (HIDS)

Installed on specific devices.

- Monitors internal system activities (file integrity, system logs, application behavior)
- Detect threats that already bypassed network defenses

## Snort IDS

Open-source light weight IDS.

- Signature based
- Inline or Passive
- HIDS or NIDS

### Components

![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141348-5.png|Log Packet Decoder Detection Engine Alert]]

Decoder, Detector, Logger, Alerter.

### Rules

Each rule consists of fixed header and zero or more options.

![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141350-6.png|action protocol SIP Sport dir DIP Dport options Ac...]]

- Last three actions only in inline
- Protocols (TCP, UDP, IP & ICMP) supported
- Direction `->` and `<>`

## Wireless IDS

Perimeter monitor for wireless traffic.

- **Channel Scanning:** Sensors usually monitor one frequency at a time (2.4, 5GHz)
- **Burst Attacks:** Attackets launch hosrt bursts of activity on un-scanned channesl to evade detection
- **Incomplete Data:** Sensors only see a fraction of the activity on each channel, forensic data can be fragmented

## Related Notes

- [[Cybersecurity/Defensive Controls/Firewalls|Firewalls]]
- [[Cybersecurity/Detection and Analysis/JA4+ Network Fingerprinting|JA4+ Network Fingerprinting]]

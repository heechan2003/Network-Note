---
type: concept
domain: cybersecurity
status: reviewed
aliases:
  - IDS
sources:
  - https://docs.snort.org/start/rules
---

# Intrusion Detection Systems (IDS)

An intrusion detection system monitors network or host activity and generates
evidence or alerts for suspected malicious activity or policy violations. An
IDS does not guarantee prevention; an inline intrusion prevention system (IPS)
can take blocking actions.

## Deep Packet Inspection

Examines protocol fields or payload beyond basic packet headers. Encryption,
fragmentation, traffic volume, asymmetric routing, and incomplete capture can
limit visibility.

- Monitoring: Observing traffic patterns, protocol behavior, logs, files, or
  system calls
- Alerting: Notifying Admins when a potential threat is detected
- Logging: Record evidence of attacks for later forensic analysis

![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141340-0.png|TerminalSensor Central IDS SIEM SOAR Events Monito...]]
![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141342-1.png|suspicious False alert Detected False positive att...]]

## Detection Methodologies

### Signature-Based IDS

Compares traffic against a database of known attack fingerprints (signatures).

- Effective against behavior represented by its signatures; it can sometimes
  detect a new exploit that reuses known techniques, but not an unseen pattern
- Programmed to interpret a certain series of packets
- False negatives on outdated database of signatures

![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141343-2.png|pattern matching Intrusion Patterns intrusion Sequ...]]

### Anomaly-Based IDS

Establishes a baseline of normal network behavior, triggers alert on anomaly that deviates significantly from this baseline.

- Can produce false positives when benign behavior deviates from the baseline
  and false negatives when malicious behavior resembles normal activity
- Privacy of users (Collecting user patterns, habits)

![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141345-3.png|90. Process size probable 67.5 normal profile intr...]]

## IDS Deployment

![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141347-4.png|4. Special IDS to 3. protect provide major 2. moni...]]

### Network-Based IDS (NIDS)

Placed at strategic points within a network (Often right behind a firewall) to monitor traffic going to all devices on that segment.

- Analyzes network protocols and packet headers
- **Inline sensor/IPS:** Traffic traverses the sensor, enabling blocking but
  adding availability, capacity, and latency considerations
- **Passive NIDS:** Receives a copy from a TAP, packet broker, or mirror port;
  capture loss and asymmetric visibility are possible

### Host-Based IDS (HIDS)

Installed on specific devices.

- Monitors internal system activities (file integrity, system logs, application behavior)
- Detect threats that already bypassed network defenses

## Snort IDS

Open-source network IDS and IPS.

- Primarily rule/signature driven, with protocol inspection and other detection
  features
- Can run inline or passively
- It is a network inspection engine, not a general host-based IDS

### Components

![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141348-5.png|Log Packet Decoder Detection Engine Alert]]

Packet acquisition and decoding, protocol inspection, detection, logging, and
alerting are configured components; Snort 3's internal architecture should not
be inferred solely from the accompanying diagram.

### Rules

Traditional Snort 3 rules have a header and a body containing rule options.
Service and file rules also have specialized header forms.

![[Attachments/Cybersecurity/Intrusion Detection Systems (IDS)/Exported image 20260724141350-6.png|action protocol SIP Sport dir DIP Dport options Ac...]]

- Basic actions include `alert`, `block`, `drop`, `log`, and `pass`; blocking
  actions require an appropriate inline/active configuration
- Traditional protocol headers include TCP, UDP, IP, and ICMP, and Snort 3 can
  also use detected application services
- Direction `->` and `<>`

## Wireless IDS

Perimeter monitor for wireless traffic.

- **Channel scanning:** A single radio normally listens on one channel at a
  time; multi-radio and dedicated-sensor designs improve coverage
- **Burst attacks:** Short activity on an unmonitored channel can be missed
- **Incomplete data:** Channel hopping, interference, range, and packet loss
  can fragment forensic evidence

## Related Notes

- [[Cybersecurity/Defensive Controls/Firewalls|Firewalls]]
- [[Cybersecurity/Detection and Analysis/JA4+ Network Fingerprinting|JA4+ Network Fingerprinting]]

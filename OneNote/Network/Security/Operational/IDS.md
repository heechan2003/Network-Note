# Intrusion Detection Systems (IDS)

Security tool designed to monitor network traffic or system activity for malicious activity or policy violations
 
### Deep Packet Inspection

Looks at packet content beyond packet header, examines data payload

- Monitoring: Observing traiffic patterns and system calls
- Alerting: Notifying Admins when a potential threat is detected
- Logging: Record evidence of attacks for later forensic analysis
 ![TerminalSensor Central IDS SIEM SOAR Events Monito...](Exported%20image%2020260724141340-0.png) ![suspicious False alert Detected False positive att...](Exported%20image%2020260724141342-1.png)  

## Detection Methodologies

### Signature-Based IDS

Compares traffic against a database of known attack fingerprints (signatures)

- Effective against known threats but can't detect new zero-day attacks
- Programmed to interpret a certain series of packets
- False negatives on outdated database of signatures

![pattern matching Intrusion Patterns intrusion Sequ...](Exported%20image%2020260724141343-2.png)  

### Anomaly-based IDS

Establishes a baseline of normal network behavior, triggers alert on anomaly that deviates significantly from this baseline

- Relatively high false positive, false negative if normal pattern matches attack pattern
- Privacy of users (Collecting user patterns, habits)

![90. Process size probable 67.5 normal profile intr...](Exported%20image%2020260724141345-3.png)  

## IDS Deployment

![4. Special IDS to 3. protect provide major 2. moni...](Exported%20image%2020260724141347-4.png)  

### Network-based IDS (NIDS)

Placed at strategic points within a network (Often right behind a firewall) to monitor traffic going to all devices on that segment

- Analyzes network protocols and packet headers
 
**Inline NIDS:** All traffic passing through the NIDS￼**Passive NIDS:** Receives a copy of the traffic (More efficient that Inline)
 
### Host-based IDS (HIDS)

Installed on specific devices

- Monitors internal system activities (file integrity, system logs, application behavior)
- Detect threats that already bypassed network defenses
 
## Snort IDS

Open-source light weight IDS

- Signature based
- Inline or Passive
- HIDS or NIDS
 
### Components

![Log Packet Decoder Detection Engine Alert](Exported%20image%2020260724141348-5.png)

Decoder, Detector, Logger, Alerter
 
### Rules

Each rule consists of fixed header and zero or more options

![action protocol SIP Sport dir DIP Dport options Ac...](Exported%20image%2020260724141350-6.png)

- Last three actions only in inline
- Protocols (TCP, UDP, IP & ICMP) supported
- Direction -\> & \< \>
 
## Wireless IDS

Perimeter monitor for wireless traffic

- **Channel Scanning:** Sensors usually monitor one frequency at a time (2.4, 5GHz)
- **Burst Attacks:** Attackets launch hosrt bursts of activity on un-scanned channesl to evade detection
- **Incomplete Data:** Sensors only see a fraction of the activity on each channel, forensic data can be fragmented
---
type: reference
domain: networking
status: reviewed
aliases:
  - Ports
sources:
  - https://www.iana.org/assignments/service-names-port-numbers/
---

# Transport-Layer Port Numbers
## Ranges
Designated by IANA (Internet Assigned Numbers Authority)

|Port Category|Range|
|---|---|
|Well-known|0 - 1023|
|Registered|1024 - 49151|
|Ephemeral / private / dynamic|49152 - 65535|
 
## Session Multiplexing
Transport-layer ports let an endpoint direct traffic to the appropriate local application
- Network flows: commonly distinguished by protocol plus source and destination IP addresses and ports / different from application protocols such as HTTP/2 or QUIC multiplexing several streams within one transport connection

![[Attachments/Networking/Transport-Layer Port Numbers/Exported image 20260724103811-0.png|TCPSrc 50000 Dst 80 TCPSrc 55000 Dst 80 SRV1 PC1 T...]]  

## Common Ports
| Service                                | Transport and Port                                                                |
| -------------------------------------- | --------------------------------------------------------------------------------- |
| FTP (File Transfer) Data / FTP Control | tcp/20, tcp/21                                                                    |
| SSH (Secure shell)                     | tcp/22                                                                            |
| Telnet                                 | tcp/23                                                                            |
| SMTP(Simple Mail Transfer)             | tcp/25                                                                            |
| DNS                                    | tcp,udp/53                                                                        |
| DHCP Server                            | udp/67                                                                            |
| DHCP Client                            | udp/68                                                                            |
| TFTP                                   | udp/69                                                                            |
| HTTP                                   | tcp/80                                                                            |
| HTTPS, including HTTP/3                | tcp/443, udp/443                                                                  |
| POP3                                   | tcp/110                                                                           |
| SNMP requests/responses; notifications | udp/161; udp/162                                                                  |
| IMAP4(Internet Message Access)         | tcp/143                                                                           |
| NetBIOS Name Service (nbname)          | tcp,udp/137                                                                       |
| NetBIOS Datagram Service               | udp/138                                                                           |
| NetBIOS Session Services (nbsession)   | tcp/139                                                                           |
| BGP Adjacency                          | tcp/179                                                                           |
| SMB directly over TCP                  | tcp/445                                                                           |
| LDAP(Lightweight Directory Access)     | tcp/389                                                                           |
| RDP (Remote Desktop Protocol)          | tcp/3389                                                                          |
| RTP (Real-time Transport Protocol)     | Usually uses dynamically negotiated UDP ports; RTP has no single fixed port range |

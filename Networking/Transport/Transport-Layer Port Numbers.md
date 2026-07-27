---
type: reference
domain: networking
status: imported
aliases:
  - Ports
---

# Transport-Layer Port Numbers

## Ranges

Designated by IANA (Internet Assigned Numbers Authority)

|   |   |
|---|---|
|Well-known|0 - 1023|
|Registered|1024 - 49151|
|Ephemeral / private / dynamic|49152 - 65535|
 
## Session Multiplexing

Process where a single physical or logical connection is used to carry multiple independent data streams simultaeneously

![[Attachments/Networking/Transport-Layer Port Numbers/Exported image 20260724103811-0.png|TCPSrc 50000 Dst 80 TCPSrc 55000 Dst 80 SRV1 PC1 T...]]  

## Common Ports

|   |   |
|---|---|
|FTP (File Transfer) Data / FTP Control|tcp/20, tcp/21|
|SSH (Secure shell)|tcp/22|
|Telnet|tcp/23|
|SMTP(Simple Mail Transfer)|tcp/25|
|DNS|tcp,udp/53|
|DHCP Server|udp/67|
|DHCP Client|udp/68|
|TFTP|udp/69|
|HTTP|tcp/80|
|HTTPS|tcp/443|
|POP3|tcp/110|
|SNMP (Agent, Manager)|udp/161, udp/162|
|IMAP4(Internet Message Access)|tcp/143|
|NetBIOS Name Services (nbname)|tcp/137|
|NetBIOS Session Services (nbsession)|tcp/139|
|NetBIOS-less|tcp/445|
|LDAP(Lightweight Directory Access)|tcp/389|
|RDP (Remote Desktop Protocol)|tcp/3389|
|RTP (Real-time transport protocol)|udp/1024-65335|

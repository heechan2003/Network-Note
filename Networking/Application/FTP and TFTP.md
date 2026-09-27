---
type: concept
domain: networking
status: reviewed
aliases:
  - FTP-TFTP
  - FTP
  - TFTP
  - File Transfer Protocol
  - Trivial File Transfer Protocol
---

# File Transfer Protocol (FTP) and Trivial File Transfer Protocol (TFTP)
FTP and TFTP are distinct protocols for transferring files over a network.
- client-server model
- Username / password for authentication, no encryption

![[Attachments/Networking/FTP and TFTP/Exported image 20260724140552-0.png|1. Get the IOS image from Cisco. 2. Put the IOS im...]]  

Cisco IOS commands: [[Networking/Cisco IOS/Commands/FTP (Cisco IOS)|FTP (Cisco IOS)]]

## Secure Alternatives
- FTPS: FTP protected by TLS
- SFTP: SSH File Transfer Protocol; despite the name, it is not FTP
 
## Connection
**FTP control connection (TCP 21)**: send FTP commands and replies

![[Attachments/Networking/FTP and TFTP/Exported image 20260724140554-1.png|TCP Connection FTP Control Connection FTP Commands...]]  

**FTP data connection:** Transfers file and directory data. In active mode the
server traditionally uses TCP source port 20; in passive mode the client
connects to a server-selected port advertised over the control connection.

![[Attachments/Networking/FTP and TFTP/Exported image 20260724140555-2.png|FTP Control Connection Commands Replies TCP Connec...]]  

**Passive FTP Data Connection:** Client initiates the data connection / client behind firewall which blocks incoming request from server
 
## Trivial File Transfer Protocol
Allows a client to read or write a file using a small, lock-step protocol.
The initial request is sent to UDP port 69.
- lightweight, simple
- No authentication / No encryption
- controlled environment to transfer small files
 
### Reliability
- lock-step communication: Every TFTP data message is acknowledged / both server and client
- Timers used

![[Attachments/Networking/FTP and TFTP/Exported image 20260724140557-3.png|Read Request Data X Ack Ack Data Ack TFTP uses loc...]]  

### Phases
![[Attachments/Networking/FTP and TFTP/Exported image 20260724140559-4.png|Read Request Data Ack Ack II .]]

|Transfer Phase|Description|
|---|---|
|Request|The client sends a read or write request to UDP port 69; TFTP does not establish a transport connection|
|Data Transfer|Client and server exchange TFTP messages / exchange data and acknowledgements|
|Connection Termination|Last data message sent, final acknowledgement received / connection terminated|
 
### TID (Transfer ID)
The client selects a local transfer identifier (UDP port). The server replies
from its own newly selected TID, and the rest of the exchange uses that port
pair rather than server port 69.

![[Attachments/Networking/FTP and TFTP/Exported image 20260724140600-5.png|Src 50000 Dst 69 Src 60000 Dst 50000 Src 50000 Dst...]]

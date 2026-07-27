# File Transfer Protocol

Transfer files over a network

- client-server model
- Username / password for authentication, no encryption

![1. Get the IOS image from Cisco. 2. Put the IOS im...](Exported%20image%2020260724140552-0.png)  

### Secure Alternatives

FSTP: FTP over SSL/TLS￼SFTP: SSH File Transfer Protocol
 
### Connection

**FTP control connection (TCP 21)**: send FTP commands and replies

![TCP Connection FTP Control Connection FTP Commands...](Exported%20image%2020260724140554-1.png)  

**FTP data connection (TCP 20)**: files, data transferred

![FTP Control Connection Commands Replies TCP Connec...](Exported%20image%2020260724140555-2.png)  

**Passive FTP Data Connection:** Client initiates the data connection / client behind firewall which blocks incoming request from server
 
## Trivial File Transfer Protocol

Only allow client to copy a file to or from a server / UDP 69

- lightweight, simple
- No authentication / No encryption
- controlled environment to transfer small files
 
### Reliability

- lock-step communication: Every TFTP data message is acknowledged / both server and client
- Timers used

![Read Request Data X Ack Ack Data Ack TFTP uses loc...](Exported%20image%2020260724140557-3.png)  

### Phases

![Read Request Data Ack Ack II .](Exported%20image%2020260724140559-4.png)

|   |   |
|---|---|
|Connection|TFTP client sends a request to server, server responds / connection established|
|Data Transfer|Client and server exchange TFTP messages / exchange data and acknowledgements|
|Connection Termination|Last data message sent, final acknowledgement received / connection terminated|
 
### TID (Transfer ID)

random ports selected for source and destination of data transfer

![Src 50000 Dst 69 Src 60000 Dst 50000 Src 50000 Dst...](Exported%20image%2020260724140600-5.png)
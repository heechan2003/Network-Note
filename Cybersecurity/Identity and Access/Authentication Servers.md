---
type: concept
domain: cybersecurity
status: imported
aliases:
  - Authentication Server
---

# Authentication Servers

- User negotiate with AS to idenfiy self
- AS provides a non-corruptible authentication credential
    - TGT (Ticket Granting Ticket)
 
Ticket Granting Server (TGS)

- User subsequently request access to other servcies from TGS on basis of users TGT
 
## Kerberos

Key distribution, Centralized Authentication Server to authenticate users \<-\> servers

- Rely exclusively on Symmetric encryption, No Public-key encryption
- Kerberos 4 (phased out), 5 in use
 
### Kerberos Realms

Set of Managed nodes that share the same Kerberos Database

- Resides on Kerberos master computer system (secured in physical room), All changes made here, requires master password
- Read-Only copy of the Kerberos database reside on other Kerberos computer system

![[Attachments/Cybersecurity/Authentication Servers/Exported image 20260724141241-0.png|A Kerberos environment consists of A Kerberos serv...]]

### Kerberos 4

Basic third-party authentication scheme

![[Attachments/Cybersecurity/Authentication Servers/Exported image 20260724141242-1.png|Client C Authentication Server AS TGS Server B Cli...]]

## AAA Server

Enterprises use AAA servers to provide AAA services  
Usually supports two AAA protocols
 
### AAA Service

Framework for controlling and monitoring user of a computer system

- **Authentication:** Process of verifying a user's identity
- **Authorization**: Process of granting the user the appropriate access and permission
- **Accounting:** Process of recording the user's activities on the system
 
### RADIUS

Centralized Authentication, authorization and accounting management for user/host to access a network service/resource

An open standard protocol: UDP 1812 and 1813

- An open standard protocol: UDP 1812 and 1813
    
- Combines Authentication and Authorization / hard to decouple
- Uses UDP
- Encrypts only the password when it sends an access request
 
Authenticator sends RADIUS access request message (Grant access to supplicant via RADIUS protocol) to RADIUS server

- Includes access credentials checked by AS
 
### TACACS+

A Cisco Propriety Protocol: TCP 49

- Separates AAA, separate Authentication solutions can be used with TACACS+ for authorization and accounting
- uses TCP
- encrypts the entire body of the access-request packet

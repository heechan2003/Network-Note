---
type: command
domain: networking
status: imported
aliases:
  - openssl
---

# OpenSSL

openssl - Test SSL/TLS connections, generate keys/certs, convert formats, inspect certificates, and more
 
## Syntax:

```text
openssl \<command\> [options]
```
 
## Commands:

```text
s_client: Connect to TLS service and show certificate + handshake info  
x509: View, convert, or verify certificates  
genrsa: Generate RSA private key  
genpkey: Genral key generation
```
 
## Options:

```text
-connect  
-servername \<host\>  
-quiet: Suppresses most OpenSSL output  
s
```

## Examples:

```text
openssl s_client -connect example.com:443
```

```text
openssl s_client -connect example.com:443 -servername example.com
```

```text
openssl x509 -in cert.pem -text -noout
```

```text
openssl genrsa -out key.pem 2048
```
 
## Notes:

- RSA is common but EC keys (elliptic curve) are preferred
- -servername \<host\> when testing SNI-based servers

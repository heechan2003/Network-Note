---
type: command
domain: networking
status: reviewed
aliases:
  - openssl
---

# OpenSSL

`openssl` tests TLS connections, generates keys and certificates, converts
formats, and inspects cryptographic material.
 
## Syntax:

```text
openssl \<command\> [options]
```
 
## Commands:

```text
s_client: Connect to TLS service and show certificate + handshake info  
x509: View, convert, or verify certificates  
genrsa: Generate RSA private key  
genpkey: General-purpose private-key generation
```
 
## Options:

```text
-connect  
-servername \<host\>  
-quiet: Suppresses some `s_client` output
```

## Examples:

```text
openssl s_client -connect example.com:443 -servername example.com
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

- Algorithm choice depends on compatibility, security policy, and application
  requirements; do not assume that every elliptic-curve key is preferable to
  every RSA key
- Use `-servername <host>` when testing a name-based TLS virtual host
- `s_client` can complete a handshake even when certificate verification
  reports an error; inspect the verification result or use
  `-verify_return_error` when failure should stop the command

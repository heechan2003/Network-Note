openssl - Test SSL/TLS connections, generate keys/certs, convert formats, inspect certificates, and more
 
### Syntax:

```
openssl \<command\> [options]
```
 
### Commands:

```
s_client: Connect to TLS service and show certificate + handshake info  
x509: View, convert, or verify certificates  
genrsa: Generate RSA private key  
genpkey: Genral key generation
```
 
### Options:

```
-connect  
-servername \<host\>  
-quiet: Suppresses most OpenSSL output  
s
```

### Examples:

```
openssl s_client -connect example.com:443
```

```
openssl s_client -connect example.com:443 -servername example.com
```

```
openssl x509 -in cert.pem -text -noout
```

```
openssl genrsa -out key.pem 2048
```
 
### Notes:

- RSA is common but EC keys (elliptic curve) are preferred
- -servername \<host\> when testing SNI-based servers
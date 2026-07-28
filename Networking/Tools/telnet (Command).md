---
type: command
domain: networking
status: reviewed
aliases:
  - telnet
---

# telnet (Command)

telnet - Connects to remote host over TCP, typically for testing services or legacy protocols
 
## Syntax:

```text
telnet [options] host [port]
```
 
## Options:

```text
-8: Force 8-bit transfer
```
 
## Examples:

```text
telnet example.com 80
```
 
## Notes:

- Telnet sends session data, including credentials, without transport
  encryption. Use SSH for remote administration; use Telnet only for controlled
  legacy access or basic plaintext TCP testing.

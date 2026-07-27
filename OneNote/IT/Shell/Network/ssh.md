SSH - Secure shell, remote login and command execution
 
### Syntax:

```
ssh [options] username@host [command]
```
 
### Options:

```
-p PORT  
-i FILE  
-v :verbose mode
```
 
### Examples:

```
ssh -p 2220 kangheechan@remote.example.com
```

```
ssh -i ~/.ssh/id_rsa kangheechan@remote.example.com
```

```
ssh kangheechan@remote.example.com "ls -la ~/Projects"
```
  
### Notes:

- Default port is 22
- Store aliases in ~/.ssh/config for convenience
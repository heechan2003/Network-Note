---
type: command
domain: foundations
status: reviewed
---

# APT Package Management
High-level package-management command used by Debian and Debian-based distributions.
 
## Commands
| Command | Purpose |
|---|---|
|`apt update`|Refresh package metadata from configured repositories|
|`apt upgrade`|Upgrade installed packages without removing other packages|
|`apt full-upgrade`|Upgrade installed packages and allow removals when required to resolve dependencies|
|`apt install PACKAGE`|Install a package and its required dependencies|
|`apt remove PACKAGE`|Remove a package while normally retaining its configuration files|
|`apt purge PACKAGE`|Remove a package and its packaged configuration files|
The `-y` or `--yes` option automatically answers yes to prompts. Review the proposed changes before using it.

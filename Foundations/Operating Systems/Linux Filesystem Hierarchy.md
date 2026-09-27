---
type: reference
domain: foundations
status: reviewed
---

# Linux Filesystem Hierarchy
## Directories
| Directory | Purpose |
|---|---|
|`/bin`|Essential command binaries used by all users; on many current distributions this is a symbolic link into `/usr`|
|`/sbin`|Essential system-administration binaries; on many current distributions this is a symbolic link into `/usr`|
|`/lib`|Essential shared libraries and kernel modules; the exact layout is architecture-dependent|
|`/usr`|Shareable, mostly read-only operating-system and application data, including most commands and libraries|
|`/etc`|Host-specific system configuration|
|`/dev`|Device nodes and special files|
|`/tmp`|Temporary files; cleanup policy varies by distribution and configuration, so deletion at reboot is not guaranteed|
|`/run`|Volatile runtime data for the current boot|
|`/var`|Variable data such as logs, caches, queues, and state|
|`/proc`|Virtual filesystem exposing process and kernel information|
|`/boot`|Static files used during boot, such as boot-loader and kernel files|
|`/home`|User home directories on systems that use this conventional location|

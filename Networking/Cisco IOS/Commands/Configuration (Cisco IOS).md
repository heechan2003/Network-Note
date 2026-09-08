---
type: command
domain: networking
status: reviewed
---

# Configuration (Cisco IOS)
## Access
- `# conf t`: enter global configuration mode

## Inspection
- `# sh running-config`: display the current active configuration
- `# sh startup-config`: display the configuration that will load at startup

## Persistence
- `# write memory`: legacy command to save the running configuration
- `# copy running-config startup-config`

Prefer the explicit `copy running-config startup-config` form in procedures.

---
type: concept
domain: foundations
status: draft
aliases:
  - Computer
---

# Computer Hardware Overview
![[Attachments/Foundations/Operating System Fundamentals/Operating System Fundamentals-img-20260816-143744.png]]

## Devices and Controllers

| Component         | Role                                                                                   |
| ----------------- | -------------------------------------------------------------------------------------- |
| Device            | Performs input, output, storage, communication, or timing work                         |
| Device controller | Hardware that operates a device and exposes control, status, and data interfaces       |
| Device driver     | Operating-system software that translates requests into controller-specific operations |

Typical interaction:
1. The operating system uses a driver to issue a request to the controller.
2. The controller operates the device and tracks its status.
3. The controller reports completion through status information or an interrupt.

## Memory Hierarchy
Computer storage is arranged in layers because no single technology is simultaneously the fastest, largest, cheapest, and persistent.

| Layer                                                                  | Location    | Primary role                                           | Relative speed | Relative capacity | Volatile |
| ---------------------------------------------------------------------- | ----------- | ------------------------------------------------------ | -------------- | ----------------- | -------- |
| [[Foundations/Computer Hardware/CPU#Registers\|Registers]]             | CPU core    | Immediate execution state and operands                 | Fastest        | Smallest          | Yes      |
| [[Foundations/Computer Hardware/CPU#Cache\|CPU cache]]                 | CPU package | Copies of frequently or recently accessed RAM contents | Very fast      | Small             | Yes      |
| [[Foundations/Computer Hardware/RAM\|RAM]]                             | Main memory | Active program instructions and data                   | Slower         | Larger            | Yes      |
| [[Foundations/Computer Hardware/Computer Storage\|Persistent storage]] | SSD or HDD  | Long-term programs and files                           | Slowest        | Largest           | No       |

Moving down the hierarchy generally increases capacity and access time. Programs are loaded from persistent storage into RAM, while caches and registers keep currently useful information closer to the CPU.

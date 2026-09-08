---
type: concept
domain: foundations
status: reviewed
aliases:
  - Central Processing Unit
---

# Central Processing Unit (CPU)
A processor that executes machine instructions and performs the calculations required by software and the operating system.

## Processor Architectures
32-bit, 64-bit
- Operating systems, applications, and drivers must support the processor architecture. Common desktop examples include 32-bit x86 and 64-bit x86-64.

## Processor Cores
Execution engine capable of following an instruction stream
- **Interleaving**: one core alternates between instruction stream
- **Parallelism**: Multiple cores execute instruction streams at the same time

### Registers
Small, fast storage location inside CPU core holding values that core needs immediately
- **Program Counter (PC)**: Stores the address of the next instruction the CPU will execute
- **Stack Pointer (SP)**: identifies the active boundary of the call stack. Doesn't contain the whole stack

### Cache
Smaller, faster layer that keeps copies of data from a larger, slower layer

![[Attachments/Foundations/CPU/Exported image 20260724102924-0.png|Processor Core 1 Core 2 Core 3 Core 4 CPU CPU CPU ...]]
Cache organization varies by processor. A core commonly has private L1 caches and may have a private L2 cache, while a larger last-level cache may be shared by several cores.

**Operation**
1. Check the cache
2. If desired item is present, cache hit / otherwise, cache miss
3. Obtain the item from slower layer, retain copy for possible reuse



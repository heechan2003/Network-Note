---
type: concept
domain: foundations
status: draft
---

# Thread
One sequence of instructions executing within a process
- Every thread belongs to a process and process can contain one or more threads
- Lets one process contain several execution streams so another task can progress
![[Thread-img-20260817-212515.png]]

**Benefits**
* Responsiveness: one task can continue while another waits
* I/O Overlap: One thread can compute while another waits for input
* Parallelism: Kernel-visible threads can run simultaneously on several CPU cores
* Lower resource cost: threads share a process environment, creating or switching them is generally cheaper than creating or switching processes
* Convenient Communication: Shared memory avoids copying between separate address spaces

## State
| Per-process                               | Per-thread                           |
| ----------------------------------------- | ------------------------------------ |
| Address space, code, global data, heap    | Program counter                      |
| Open files and other process resources    | General registers and stack pointer  |
| Process identity, permissions, accounting | User stack and kernel stack/state    |
| Process-wide handlers and related state   | Scheduling state and thread identity |
Per-process: shared environment
- Process shared resource information remains associated with PCB
Per-thread: individual execution state inside the environment
- Kernel/User runtime records per-thread information in thread control block (TCB)

**Thread Stack**
Each thread has own stack placed inside shared process address space

### Thread Switch
Thread switch within one process can retain the same address space and process resource, cheaper than process switches

## User-level Thread
![[Thread-img-20260817-220437.png]]
The runtime keeps user-level TCBs, queues, and a dispatcher
- No kernel entry is required for state switch
- Support many threads using application virtual memory
- thread priorities not visible to kernel scheduler

### Cooperative Scheduling
Running user thread continues until it voluntarily yields or calls a runtime operation letting library scheduler regain control
- Switches are cheap, occur at runtime-controlled points
- A thread that loops forever without yielding can monopolise the process's available CPU time
- Kernel can preempt the process but it does not know which internal user thread is running and can't directly select another one

### Blocking
**Runtime-managed wait**
Thread A waits for user-level response from Thread B Library knows that A can't proceed, blocks A in its own queue and run B

**Blocking System Call or Page Fault**
Thread A makes blocking system call in basic many-to-one model, kernel sees only its single process blocking kernel-visible entity

## Kernel-level Thread
Kernel stores TCBs and treats each thread as schedulable entity associated with a process
- Application thread code needs kernel entry to create, wait and exit thread operations
- Kernel thread switch involve kernel scheduling costing more than basic user-level operation
- Kernel can preempt one thread and select another, block thread performing blocking system call, run ready peer thread from same process, schedule threads from one process simultaneously on several CPUs
![[Thread-img-20260817-222501.png]]



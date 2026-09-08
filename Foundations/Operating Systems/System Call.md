---
type: concept
domain: foundations
status: draft
---

# System Call
Used by application to ask the kernel to perform protected work

### Library Calls
| Kind                    | Example              | Crosses into Kernel? |
| ----------------------- | -------------------- | -------------------- |
| Pure library work       | `strcmp, memcpy`     | No                   |
| System-call wrapper     | `read, write, close` | Yes                  |
| Hybrid library function | `fprintf, malloc`    | Only when necessary  |
Not all library calls are system calls

## Layers
![[System Call-img-20260817-201643.png]]
### Application Call
Calls an API (programmer call) such as `read(fd, buf, n)`
- User Mode

### Library Wrapper
Places number/arguments according to the ABI (low-level agreement about call numbers, argument locations, and result locations)
- User Mode

**Packaging**
Wrapper follows convention shared with the kernel
- request identity: system-call number
- inputs: argument registers and/or user stack/memory
- output: result register(s) plus a success/error indication

### Trap Instruction
Requests controlled kernel entry
- CPU instruction

CPU hardware then performs a hardware-controlled entry
1. Restart/Control state preserved
2. Execution changes to Kernel Mode
3. Control reaches a designated kernel entry point
4. Protected kernel stack is used before general kernel code proceeds

### Entry / Dispatch Path
Saves state, identifies the call, selects service code
- Kernel Mode
- Entry path switches to process's kernel stack if necessary and saves remaining user registers in a trapframe
- Dispatcher checks system-call number and selects corresponding kernel service

**Trapframe**
kernel data structure containing saved user execution state, lets higher-level kernel code inspect arguments and later arrange return without trusting user stack
- PC, SP, status, register

**Input**
Kernel treats every input as hostile

| Input                  | Kernel Checks                                                                      |
| ---------------------- | ---------------------------------------------------------------------------------- |
| System-call number     | Does number exist                                                                  |
| File descriptor/handle | Does it name an open object for this process? Is reading permitted?                |
| Pointer                | Is it a user address rather than a kernel address                                  |
| Range                  | Is the whole destination range valid and writable? Does address + length overflow? |
| Size/Count             | Is it within allowed and representable limits?                                     |
| Other values           | Are flags, identifiers, and object states valid for this operation?                |

**Guarded Operations**
Safe-copy paths validate access
- `copyin`: user memory -> kernel memory
- `copuout`: kernel memory -> user memory

### Kernel Service
Validates, performs work, returns result/error
- Kernel Mode